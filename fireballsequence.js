import * as THREE from 'three';
import gsap from 'gsap';

/**
 * 8-Beat Fireball Cutscene Controller (0.0s - 14.0s, 1 unit = 1 meter)
 * Matches the 8-beat timeline across city/landmark space, water/bay skim,
 * skyward plasma launch, lightning overcharge, and implosion.
 */
export function playFireballCutscene(scene, camera, options = {}) {
  const {
    onBeatChange = null,
    onComplete = null,
    onFlash = null,
    onInvert = null,
    useGsap = true
  } = options;

  const root = new THREE.Group();
  root.name = 'FireballCutsceneRoot';
  scene.add(root);

  // 1. Fireball Core & Outer Flame Shell
  const coreGeo = new THREE.SphereGeometry(2.5, 32, 32);
  const coreMat = new THREE.MeshStandardMaterial({
    color: 0xff4500,
    emissive: 0xff5500,
    emissiveIntensity: 1.4,
    roughness: 0.2,
    metalness: 0.1
  });
  const coreMesh = new THREE.Mesh(coreGeo, coreMat);
  coreMesh.position.set(-140, 55, -80);
  root.add(coreMesh);

  const auraGeo = new THREE.SphereGeometry(4.0, 28, 28);
  const auraMat = new THREE.MeshBasicMaterial({
    color: 0xff6a00,
    transparent: true,
    opacity: 0.35,
    blending: THREE.AdditiveBlending,
    depthWrite: false
  });
  const auraMesh = new THREE.Mesh(auraGeo, auraMat);
  coreMesh.add(auraMesh);

  // 2. Shockwave Torus Ring (Beat 4: Bottom Pause & Impact)
  const shockGeo = new THREE.TorusGeometry(1.5, 0.28, 16, 48);
  shockGeo.rotateX(Math.PI / 2);
  const shockMat = new THREE.MeshBasicMaterial({
    color: 0xffffff,
    transparent: true,
    opacity: 0.0,
    side: THREE.DoubleSide
  });
  const shockMesh = new THREE.Mesh(shockGeo, shockMat);
  root.add(shockMesh);

  // 3. Particle Streak Pool (Weave Trail, Inward Pull, Water Spray, Lightning Arcs)
  const particleCount = 180;
  const pPositions = new Float32Array(particleCount * 3);
  const pSeeds = new Float32Array(particleCount * 3);
  for (let i = 0; i < particleCount; i++) {
    pSeeds[i * 3] = (Math.random() - 0.5) * 8.0;
    pSeeds[i * 3 + 1] = (Math.random() - 0.5) * 8.0;
    pSeeds[i * 3 + 2] = (Math.random() - 0.5) * 8.0;
  }
  const pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute('position', new THREE.BufferAttribute(pPositions, 3));
  const pMat = new THREE.PointsMaterial({
    color: 0xff8c24,
    size: 0.75,
    transparent: true,
    opacity: 0.85,
    blending: THREE.AdditiveBlending,
    depthWrite: false
  });
  const pPoints = new THREE.Points(pGeo, pMat);
  root.add(pPoints);

  // 4. Jagged Procedural Lightning Bolts (Beats 6 - 8)
  const boltGroup = new THREE.Group();
  root.add(boltGroup);
  const boltMat = new THREE.LineBasicMaterial({
    color: 0xe9d5ff,
    transparent: true,
    opacity: 0.95,
    blending: THREE.AdditiveBlending
  });

  function rebuildLightningBolts(snapInward = false) {
    while (boltGroup.children.length > 0) {
      const ch = boltGroup.children[0];
      ch.geometry.dispose();
      boltGroup.remove(ch);
    }
    const boltCount = 8;
    for (let b = 0; b < boltCount; b++) {
      const theta = (b / boltCount) * Math.PI * 2 + Math.random() * 0.4;
      const phi = (Math.random() - 0.35) * Math.PI * 0.7;
      const len = snapInward ? 2.5 : 18 + Math.random() * 16;
      const pts = [];
      const segs = 7;
      for (let s = 0; s <= segs; s++) {
        const f = s / segs;
        const r = len * f;
        const jitter = s === 0 || s === segs ? 0 : (1 - f * 0.4) * 2.2;
        pts.push(new THREE.Vector3(
          Math.cos(theta) * Math.cos(phi) * r + (Math.random() - 0.5) * jitter,
          Math.sin(phi) * r + (Math.random() - 0.5) * jitter,
          Math.sin(theta) * Math.cos(phi) * r + (Math.random() - 0.5) * jitter
        ));
      }
      const geo = new THREE.BufferGeometry().setFromPoints(pts);
      const line = new THREE.Line(geo, boltMat);
      line.position.copy(coreMesh.position);
      boltGroup.add(line);
    }
  }

  // City Weave Spline (Beat 1: y = 40m - 90m) & Tower Dip Anchor (Beat 3: 180m tower)
  const weaveCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-180, 48, -140),
    new THREE.Vector3(-90,  82, -90),
    new THREE.Vector3(10,   44, -65),
    new THREE.Vector3(95,   88, -30),
    new THREE.Vector3(145,  62,  10)
  ]);

  const simState = {
    t: 0,
    duration: 14.0,
    beat: 0,
    pullInward: 0,
    sprayBoost: 0,
    shake: 0,
    invertFrames: 0,
    flashAlpha: 0,
    camRollDeg: 0,
    lightningTimer: 0,
    imploded: false,
    done: false
  };

  const cStart = new THREE.Color(0xff4500);
  const cBlue = new THREE.Color(0x00bfff);
  const cGreen = new THREE.Color(0x00ff88);
  const cPurple = new THREE.Color(0xaa00ff);
  const cPlasma = new THREE.Color(0xf3e8ff);

  function setBeat(newBeat, label) {
    if (simState.beat !== newBeat) {
      simState.beat = newBeat;
      if (typeof onBeatChange === 'function') {
        onBeatChange(newBeat, label, simState.t);
      }
    }
  }

  function updateTimeline(dt) {
    if (simState.done) return;
    simState.t = Math.min(simState.duration, simState.t + dt);
    const t = simState.t;

    // Handle 3-frame B&W invert & 2-frame negative flash callbacks
    if (simState.invertFrames > 0) {
      simState.invertFrames--;
      if (typeof onInvert === 'function') onInvert(simState.invertFrames > 0);
    }
    if (simState.flashAlpha > 0) {
      simState.flashAlpha = Math.max(0, simState.flashAlpha - dt * 2.4);
      if (typeof onFlash === 'function') onFlash(simState.flashAlpha);
    }

    if (t < 3.0) {
      // BEAT 1 (0.0 - 3.0s): City Weave between towers (y: 40m - 90m)
      setBeat(1, '1. City Weave');
      const u = t / 3.0;
      const pos = weaveCurve.getPointAt(u);
      const tan = weaveCurve.getTangentAt(u).normalize();
      coreMesh.position.copy(pos);
      coreMesh.scale.setScalar(1.0);
      coreMat.color.copy(cStart);
      coreMat.emissive.copy(cStart);
      pMat.color.setHex(0xff6a00);
      simState.pullInward = 0;
      simState.sprayBoost = 0;
      boltGroup.visible = false;

      if (!useGsap) {
        camera.fov = 92;
        camera.updateProjectionMatrix();
        simState.camRollDeg = Math.sin(t * 7.5) * 4.0;
        const camPos = pos.clone().addScaledVector(tan, -15.0);
        camPos.y += 2.2;
        camera.position.lerp(camPos, Math.min(1, dt * 10));
        camera.lookAt(pos.clone().addScaledVector(tan, 12.0));
      }
    } else if (t < 4.5) {
      // BEAT 2 (3.0 - 4.5s): Hover & Spin (30 rad/s, radius 4m -> 1.5m, pull inward, #ff4500 -> #00bfff)
      setBeat(2, '2. Hover & Spin');
      const u = (t - 3.0) / 1.5;
      const exitPt = weaveCurve.getPointAt(1.0);
      coreMesh.position.copy(exitPt);
      coreMesh.rotation.y += 30.0 * dt;

      // Radius shrinks from 4.0m down to 1.5m (core base radius is 2.5m -> scale 1.6 -> 0.6)
      const rad = THREE.MathUtils.lerp(4.0, 1.5, u);
      coreMesh.scale.setScalar(rad / 2.5);
      coreMat.color.copy(cStart).lerp(cBlue, u);
      coreMat.emissive.copy(cStart).lerp(cBlue, u);
      pMat.color.copy(cStart).lerp(cBlue, u);
      simState.pullInward = u;
      boltGroup.visible = false;

      if (!useGsap) {
        camera.fov = 32;
        camera.updateProjectionMatrix();
        simState.camRollDeg = 0;
        const orbAng = u * (Math.PI * 0.25); // 45 deg orbit
        const camDist = 11.0;
        camera.position.set(
          exitPt.x + Math.cos(orbAng) * camDist,
          exitPt.y + 2.5,
          exitPt.z + Math.sin(orbAng) * camDist
        );
        camera.lookAt(exitPt);
      }
    } else if (t < 6.5) {
      // BEAT 3 (4.5 - 6.5s): Reverse & Tower Dip (rockets backward, plunges down 180m tower, compresses to 0.8m)
      setBeat(3, '3. Reverse & Tower Dip');
      const u = (t - 4.5) / 2.0;
      const exitPt = weaveCurve.getPointAt(1.0);
      const towerTop = new THREE.Vector3(exitPt.x + 28, 180, exitPt.z - 15);
      const towerBottom = new THREE.Vector3(towerTop.x, 2.0, towerTop.z);

      if (u < 0.35) {
        const ru = u / 0.35;
        coreMesh.position.lerpVectors(exitPt, weaveCurve.getPointAt(0.35), ru);
      } else {
        const du = (u - 0.35) / 0.65;
        if (du < 0.25) {
          coreMesh.position.lerpVectors(weaveCurve.getPointAt(0.35), towerTop, du / 0.25);
        } else {
          const fallU = (du - 0.25) / 0.75;
          coreMesh.position.lerpVectors(towerTop, towerBottom, fallU * fallU);
        }
      }

      coreMesh.rotation.z += 22.0 * dt;
      coreMesh.rotation.x += 16.0 * dt;
      // Compresses to 0.8m radius (scale ~ 0.32)
      const compRad = THREE.MathUtils.lerp(1.5, 0.8, u);
      coreMesh.scale.setScalar(compRad / 2.5);
      coreMat.color.copy(cBlue);
      coreMat.emissive.copy(cBlue);
      pMat.color.setHex(0x38bdf8);
      boltGroup.visible = false;

      if (!useGsap) {
        camera.fov = 85;
        camera.updateProjectionMatrix();
        simState.camRollDeg = 0;
        const cTarget = coreMesh.position.clone().add(new THREE.Vector3(0, 14, 10));
        camera.position.lerp(cTarget, Math.min(1, dt * 8));
        camera.lookAt(coreMesh.position);
      }
    } else if (t < 7.3) {
      // BEAT 4 (6.5 - 7.3s): Bottom Pause & Impact (0.6s freeze 2m above ground, white torus shockwave, 3-frame B&W invert, 20 deg Dutch tilt)
      setBeat(4, '4. Bottom Pause & Impact');
      const u = (t - 6.5) / 0.8;
      const towerBottom = new THREE.Vector3(
        weaveCurve.getPointAt(1.0).x + 28,
        2.0,
        weaveCurve.getPointAt(1.0).z - 15
      );
      coreMesh.position.copy(towerBottom);

      if (u < 0.75) {
        // 0.6s hard freeze at y = 2m
        if (simState.beat === 4 && simState.invertFrames === 0 && u < 0.12) {
          simState.invertFrames = 3;
        }
      } else {
        // Expanding white torus shockwave ring (wind gust)
        const expU = (u - 0.75) / 0.25;
        shockMesh.position.set(towerBottom.x, 0.3, towerBottom.z);
        shockMesh.scale.setScalar(1.0 + expU * 18.0);
        shockMat.opacity = Math.max(0, 1.0 - expU);
      }

      if (!useGsap) {
        simState.camRollDeg = 20.0;
        const desiredCam = towerBottom.clone().add(new THREE.Vector3(12, 6, 14));
        camera.position.lerp(desiredCam, Math.min(1, dt * 6));
        camera.lookAt(towerBottom);
      }
    } else if (t < 9.5) {
      // BEAT 5 (7.3 - 9.5s): 90 deg Lake Skim (y = 1.5m across lake/bay, pulsing #00ff88 green & #aa00ff purple + spray)
      setBeat(5, '5. 90° Lake Skim');
      const u = (t - 7.3) / 2.2;
      const baseX = weaveCurve.getPointAt(1.0).x + 28;
      const baseZ = weaveCurve.getPointAt(1.0).z - 15;
      // Snaps 90 deg horizontally across the water surface at y = 1.5m
      const skimX = baseX - u * 160;
      const skimZ = baseZ + 26.0;
      coreMesh.position.set(skimX, 1.5, skimZ);
      coreMesh.scale.setScalar(0.55);

      const pulse = 0.5 + 0.5 * Math.sin(t * 14.0);
      const mixCol = cGreen.clone().lerp(cPurple, pulse);
      coreMat.color.copy(mixCol);
      coreMat.emissive.copy(mixCol);
      pMat.color.copy(mixCol);
      simState.sprayBoost = 1.0;
      shockMat.opacity = 0;
      boltGroup.visible = false;

      if (!useGsap) {
        simState.camRollDeg = 0;
        camera.position.set(skimX + 8, 2.5, skimZ + 18);
        camera.lookAt(skimX - 10, 8.0, skimZ);
      }
    } else if (t < 11.0) {
      // BEAT 6 (9.5 - 11.0s): Skyward Plasma Launch (y: 2m -> 350m, white-violet plasma core + jagged lightning arcs, 35 deg Dutch roll)
      setBeat(6, '6. Skyward Plasma Launch');
      const u = (t - 9.5) / 1.5;
      const launchX = weaveCurve.getPointAt(1.0).x - 132;
      const launchZ = weaveCurve.getPointAt(1.0).z + 11;
      const launchY = THREE.MathUtils.lerp(2.0, 350.0, u * u);
      coreMesh.position.set(launchX, launchY, launchZ);
      coreMesh.scale.setScalar(THREE.MathUtils.lerp(0.6, 1.35, u));

      coreMat.color.copy(cPlasma).lerp(cPurple, 0.35);
      coreMat.emissive.copy(cPurple);
      pMat.color.copy(cPlasma);
      simState.sprayBoost = 0;
      boltGroup.visible = true;

      simState.lightningTimer += dt;
      if (simState.lightningTimer >= 0.08) {
        simState.lightningTimer = 0;
        rebuildLightningBolts(false);
      }

      if (!useGsap) {
        simState.camRollDeg = 35.0;
        const highCamY = THREE.MathUtils.lerp(45, 280, u);
        camera.position.lerp(new THREE.Vector3(launchX + 55, highCamY, launchZ + 65), Math.min(1, dt * 6));
        camera.lookAt(coreMesh.position);
      }
    } else if (t < 13.0) {
      // BEAT 7 (11.0 - 13.0s): Lightning Overcharge (hovers at 350m, rapid lightning every 80ms, camera spirals up & zooms FOV 60 -> 100 deg)
      setBeat(7, '7. Lightning Overcharge');
      const u = (t - 11.0) / 2.0;
      const hoverX = weaveCurve.getPointAt(1.0).x - 132;
      const hoverZ = weaveCurve.getPointAt(1.0).z + 11;
      coreMesh.position.set(hoverX, 350.0, hoverZ);
      coreMesh.scale.setScalar(1.35 + Math.sin(t * 28.0) * 0.15);
      boltGroup.visible = true;

      simState.lightningTimer += dt;
      if (simState.lightningTimer >= 0.08) {
        simState.lightningTimer = 0;
        rebuildLightningBolts(false);
      }

      if (!useGsap) {
        camera.fov = THREE.MathUtils.lerp(60, 100, u);
        camera.updateProjectionMatrix();
        const spiralAngle = u * Math.PI * 1.5;
        const radius = 95 + u * 65;
        camera.position.set(
          hoverX + Math.cos(spiralAngle) * radius,
          350.0 + u * 45,
          hoverZ + Math.sin(spiralAngle) * radius
        );
        camera.lookAt(hoverX, 180.0, hoverZ);
      }
    } else {
      // BEAT 8 (13.0 - 14.0s): Implosion (arcs snap inward, core collapses to 0.01m, 0.2s vacuum silence, white flash, violent shake decay)
      setBeat(8, '8. Implosion');
      const u = Math.min(1, (t - 13.0) / 1.0);
      rebuildLightningBolts(true);

      if (u < 0.72) {
        const snapU = u / 0.72;
        const rScale = THREE.MathUtils.lerp(1.35, 0.01 / 2.5, snapU * snapU);
        coreMesh.scale.setScalar(Math.max(0.004, rScale));
      } else {
        // ~0.2s vacuum collapse + flash
        coreMesh.scale.setScalar(0.004);
        boltGroup.visible = false;
        if (!simState.imploded) {
          simState.imploded = true;
          simState.flashAlpha = 1.0;
          simState.shake = 1.0;
        }
      }

      simState.shake = Math.max(0, 1.0 - u * 1.15);
      if (simState.shake > 0 && !useGsap) {
        camera.position.x += (Math.random() - 0.5) * simState.shake * 14.0;
        camera.position.y += (Math.random() - 0.5) * simState.shake * 14.0;
      }

      if (t >= simState.duration && !simState.done) {
        simState.done = true;
        if (typeof onComplete === 'function') onComplete();
      }
    }

    // Update particle streaks around coreMesh
    const posAttr = pGeo.getAttribute('position');
    for (let i = 0; i < particleCount; i++) {
      const sx = pSeeds[i * 3];
      const sy = pSeeds[i * 3 + 1];
      const sz = pSeeds[i * 3 + 2];
      const radialShrink = 1.0 - simState.pullInward * 0.72;
      const sprayY = simState.sprayBoost > 0 ? Math.abs(sy) * 0.85 : 0;
      posAttr.setXYZ(
        i,
        coreMesh.position.x + sx * radialShrink,
        coreMesh.position.y + sy * radialShrink + sprayY,
        coreMesh.position.z + sz * radialShrink
      );
    }
    posAttr.needsUpdate = true;

    // Apply camera roll if not driven by GSAP
    if (!useGsap) {
      camera.rotation.z = THREE.MathUtils.degToRad(simState.camRollDeg);
    }
  }

  // Optional GSAP timeline hookup when gsap is available
  let gsapTl = null;
  if (useGsap && gsap && typeof gsap.timeline === 'function') {
    const proxy = { p: 0 };
    gsapTl = gsap.timeline({
      onUpdate: () => {
        const targetT = proxy.p * simState.duration;
        const delta = Math.max(0, targetT - simState.t);
        if (delta > 0) updateTimeline(delta);
      }
    });
    gsapTl.to(proxy, { p: 1, duration: simState.duration, ease: 'none' });
  }

  return {
    root,
    coreMesh,
    shockMesh,
    boltGroup,
    update(dt) {
      if (useGsap && gsapTl) {
        // GSAP drives timeline progression; still tick visual frame state
        updateTimeline(dt);
      } else {
        updateTimeline(dt);
      }
    },
    seek(seconds) {
      simState.t = Math.max(0, Math.min(simState.duration, seconds));
      simState.done = false;
      simState.imploded = false;
      updateTimeline(0.001);
    },
    dispose() {
      scene.remove(root);
      coreGeo.dispose();
      coreMat.dispose();
      auraGeo.dispose();
      auraMat.dispose();
      shockGeo.dispose();
      shockMat.dispose();
      pGeo.dispose();
      pMat.dispose();
      boltMat.dispose();
      if (gsapTl) gsapTl.kill();
    }
  };
}
