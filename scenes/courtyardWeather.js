import * as THREE from 'three';

export function createCourtyardWeather(scene, arena, getMove) {
  const { staff, staffTip, obstacles } = arena;
  const basin = new THREE.Mesh(new THREE.CylinderGeometry(1.85, 2.1, 1.0, 40), new THREE.MeshStandardMaterial({ color: 0x343b3c, roughness: 0.38, metalness: 0.25 }));
  basin.position.set(0, -0.52, 2.7);
  scene.add(basin);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1.9, 0.16, 10, 48), new THREE.MeshStandardMaterial({ color: 0x66716f, roughness: 0.28, metalness: 0.35 }));
  rim.rotation.x = -Math.PI / 2;
  rim.position.set(0, -0.02, 2.7);
  scene.add(rim);
  const liquid = new THREE.Mesh(new THREE.CircleGeometry(1.72, 40), new THREE.MeshBasicMaterial({ color: 0x164d5a, transparent: true, opacity: 0.82 }));
  liquid.rotation.x = -Math.PI / 2;
  liquid.position.set(0, -0.06, 2.7);
  scene.add(liquid);

  const barGeometry = new THREE.PlaneGeometry(1.2, 0.07);
  const barMaterials = [0x51d66b, 0x4ca8ff].map((color) => new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide }));
  const dummies = [];
  for (const [index, x] of [-4.6, 0, 4.6].entries()) {
    const shieldMaterial = new THREE.MeshStandardMaterial({ color: 0x66716d, metalness: 0.75, roughness: 0.3, emissive: 0x071010 });
    const shield = new THREE.Mesh(new THREE.BoxGeometry(1.45, 1.8, 0.18), shieldMaterial);
    shield.position.set(x, 1.25, -5.25);
    scene.add(shield);
    const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.42, 1.15, 4, 8), new THREE.MeshStandardMaterial({ color: 0x333b40, metalness: 0.55, roughness: 0.55 }));
    body.position.set(x, 1.25, -5.85);
    scene.add(body);
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.26, 12, 8), new THREE.MeshStandardMaterial({ color: 0x87908a, metalness: 0.7, roughness: 0.3 }));
    head.position.set(x, 2.35, -5.82);
    scene.add(head);
    const splash = new THREE.Mesh(new THREE.SphereGeometry(0.3, 12, 8), new THREE.MeshBasicMaterial({ color: 0xb6d849, transparent: true, opacity: 0.9 }));
    splash.position.set(x, 1.25, -5.12);
    splash.visible = false;
    scene.add(splash);
    const arcPositions = new Float32Array(144);
    const arcGeometry = new THREE.BufferGeometry();
    arcGeometry.setAttribute('position', new THREE.BufferAttribute(arcPositions, 3));
    for (let i = 0; i < 24; i++) {
      const x0 = x + (Math.random() - 0.5) * 1.2;
      const y0 = 0.45 + Math.random() * 1.5;
      arcPositions.set([x0, y0, -5.13, x0 + (Math.random() - 0.5) * 0.4, y0 + (Math.random() - 0.5) * 0.5, -5.13], i * 6);
    }
    const arcs = new THREE.LineSegments(arcGeometry, new THREE.LineBasicMaterial({ color: 0x64f5ed, transparent: true, opacity: 0.95 }));
    arcs.visible = false;
    scene.add(arcs);
    const bars = barMaterials.map((material, barIndex) => {
      const bar = new THREE.Mesh(barGeometry, material);
      bar.position.set(x, 2.82 - barIndex * 0.12, -4.98);
      scene.add(bar);
      return bar;
    });
    obstacles.push({ id: `shield-${index}`, type: 'wall', minX: x - 0.8, maxX: x + 0.8, minZ: -5.4, maxZ: -5.1, height: 2.2 });
    dummies.push({ x, shield, splash, arcs, bars, arcMaterial: arcs.material, statA: 100, statB: 100, shieldCooldown: 0, bodyCooldown: 0, flash: 0, elapsed: 0 });
  }
  const resetButton = document.createElement('button');
  resetButton.className = 'reset-targets';
  resetButton.type = 'button';
  resetButton.textContent = 'Reset Targets';
  resetButton.hidden = true;
  document.getElementById('catalyst-sandbox')?.append(resetButton);
  resetButton.addEventListener?.('click', () => {
    for (const dummy of dummies) {
      dummy.statA = dummy.statB = 100;
      dummy.shieldCooldown = dummy.bodyCooldown = 0;
      dummy.bars.forEach((bar) => { bar.visible = true; bar.scale.x = 1; });
    }
    resetButton.hidden = true;
  });
  const orbs = [];
  let orbTimer = 0;
  function spawnOrb(cameraPosition) {
    const backPillar = obstacles.filter((obstacle) => obstacle.type === 'cylinder').sort((a, b) => a.z - b.z)[0];
    const origin = backPillar
      ? new THREE.Vector3(backPillar.x - 2.2, 1.4, backPillar.z - backPillar.radius - 0.5)
      : new THREE.Vector3(0, 1.4, -7.5);
    const orb = new THREE.Mesh(new THREE.SphereGeometry(0.18, 12, 8), new THREE.MeshBasicMaterial({ color: 0xff8a32 }));
    orb.position.copy(origin);
    scene.add(orb);
    orbs.push({ mesh: orb, origin, direction: cameraPosition.clone().sub(origin).normalize() });
  }

  const rainCount = 180, rainPositions = new Float32Array(rainCount * 6);
  for (let i = 0; i < rainCount; i++) {
    const x = (Math.random() - 0.5) * 28, y = Math.random() * 15, z = (Math.random() - 0.5) * 26;
    rainPositions.set([x, y, z, x + 0.04, y - 0.2, z], i * 6);
  }
  const rainGeometry = new THREE.BufferGeometry();
  rainGeometry.setAttribute('position', new THREE.BufferAttribute(rainPositions, 3));
  const rain = new THREE.LineSegments(rainGeometry, new THREE.LineBasicMaterial({ color: 0x9fc8d3, transparent: true, opacity: 0.36 }));
  scene.add(rain);

  const vaporCount = 120, vaporPositions = new Float32Array(vaporCount * 3), vaporColors = new Float32Array(vaporCount * 3);
  for (let i = 0; i < vaporCount; i++) {
    const color = new THREE.Color(i % 2 ? 0xf2d84e : 0x36e7ed);
    vaporColors.set([color.r, color.g, color.b], i * 3);
  }
  const vaporGeometry = new THREE.BufferGeometry();
  vaporGeometry.setAttribute('position', new THREE.BufferAttribute(vaporPositions, 3));
  vaporGeometry.setAttribute('color', new THREE.BufferAttribute(vaporColors, 3));
  const vapor = new THREE.Points(vaporGeometry, new THREE.PointsMaterial({ size: 0.14, vertexColors: true, transparent: true, opacity: 0.86, blending: THREE.AdditiveBlending, depthWrite: false }));
  scene.add(vapor);

  const staffHome = staff.position.clone(), tipHome = staffTip.position.clone();
  const staffDip = staffHome.clone().add(new THREE.Vector3(0, -1.45, -4.7));
  const tipDip = tipHome.clone().add(new THREE.Vector3(0, -1.45, -4.7));
  const tipColor = staffTip.material.color.clone();
  const coatStatus = document.getElementById('coat-status'), swingReadout = document.getElementById('coated-swings');
  let time = 0, dipTime = -1, coatedSwings = 0, coatTime = 0, smotherReady = false;
  document.getElementById('dip-staff').addEventListener('click', () => dip(getMove()));
  function status(text) { coatStatus.textContent = text; }
  function dip(move) {
    if (!move || !['GALVANIC_STAFF_COAT', 'SMOTHER_AND_SLIP'].includes(move.id)) return status('Select Galvanic Coat or Smother and Slip');
    dipTime = 0;
    if (move.id === 'GALVANIC_STAFF_COAT') {
      coatedSwings = 3; coatTime = move.durationSeconds || 15;
      staffTip.material.color.set(0xff9a42);
      status('Galvanic coat ready · 15 s');
    } else {
      smotherReady = true;
      staffTip.material.color.set(0x9a9b79);
      status('Quartz vapor loaded');
    }
    swingReadout.textContent = `${coatedSwings}/3`;
  }
  function cast(move, aim) {
    if (move.id === 'SMOTHER_AND_SLIP' && smotherReady) { smotherReady = false; staffTip.material.color.copy(tipColor); status('Vapor released'); return true; }
    if (move.id !== 'GALVANIC_STAFF_COAT' || coatedSwings < 1 || coatTime <= 0) return false;
    coatedSwings -= 1;
    const dummy = dummies.reduce((nearest, item) => Math.abs(item.x - aim.x) < Math.abs(nearest.x - aim.x) ? item : nearest, dummies[0]);
    dummy.flash = 0.45; dummy.splash.visible = true; dummy.arcs.visible = true; dummy.arcMaterial.opacity = 0.95;
    swingReadout.textContent = `${coatedSwings}/3`;
    status(coatedSwings ? 'Shield splashed · coating active' : 'Coating spent');
    if (!coatedSwings) staffTip.material.color.copy(tipColor);
    return true;
  }
  function updateTargets(path, emitter, dt) {
    if (!emitter?.ages?.some((age) => age >= 0)) return;
    const curved = emitter.spiralRadius > 0.1;
    for (const dummy of dummies) {
      const withinTarget = (point) => Math.abs(point.x - dummy.x) < 0.78 && point.y > 0 && point.y < 2.8;
      const shieldHit = path.some((point) => withinTarget(point) && point.z < -4.84 && point.z > -5.48);
      const bodyHit = curved && path.some((point) => withinTarget(point) && Math.abs(point.z - dummy.shield.position.z) < emitter.spiralRadius + 0.09 && point.z - emitter.spiralRadius < dummy.shield.position.z - 0.09);
      for (const [hit, stat, cooldown] of [[shieldHit, 'statB', 'shieldCooldown'], [bodyHit, 'statA', 'bodyCooldown']]) {
        if (!hit || dummy[stat] <= 0) { dummy[cooldown] = 0; continue; }
        dummy[cooldown] += dt;
        if (dummy[cooldown] >= 0.3) {
          dummy[stat] = Math.max(0, dummy[stat] - 1);
          dummy[cooldown] = 0;
          const bar = dummy.bars[stat === 'statA' ? 0 : 1];
          bar.scale.x = dummy[stat] / 100;
          bar.visible = dummy[stat] > 0;
        }
      }
    }
    resetButton.hidden = !dummies.every((dummy) => dummy.statA === 0 && dummy.statB === 0);
  }
  function updateOrbs(dt, emitter, cameraPosition) {
    orbTimer += dt;
    if (orbTimer >= 4) { orbTimer -= 4; spawnOrb(cameraPosition); }
    const pillars = obstacles.filter((obstacle) => obstacle.type === 'cylinder');
    const vortexActive = emitter?.outwardFlameEmission === false;
    const vortexCenter = new THREE.Vector3(0, 1.4, 8);
    for (const orb of orbs) {
      orb.mesh.position.addScaledVector(orb.direction, dt * 1.1);
      const point = orb.mesh.position;
      const pillarHit = pillars.some((pillar) => point.y < pillar.height && Math.hypot(point.x - pillar.x, point.z - pillar.z) < pillar.radius + 0.18);
      const vortexHit = vortexActive && point.distanceTo(vortexCenter) < (emitter.spiralRadius || 0) + 0.18;
      if (pillarHit || vortexHit) point.copy(orb.origin);
    }
  }
  function update(dt, path = [], emitter = null, cameraPosition = new THREE.Vector3(0, 10.5, 15)) {
    time += dt;
    for (let i = 0; i < rainCount; i++) {
      const offset = i * 6, y = rainPositions[offset + 1] - dt * 8;
      rainPositions[offset] += dt * 0.25; rainPositions[offset + 3] += dt * 0.25;
      if (y < -0.3) { const x = (Math.random() - 0.5) * 28, z = (Math.random() - 0.5) * 26, nextY = 12 + Math.random() * 4; rainPositions.set([x, nextY, z, x + 0.04, nextY - 0.2, z], offset); }
      else { rainPositions[offset + 1] = y; rainPositions[offset + 4] = y - 0.2; }
    }
    for (let i = 0; i < vaporCount; i++) {
      const angle = time * (i % 2 ? 1.25 : -1.5) + i * 2.4, radius = 0.18 + i % 8 * 0.12;
      vaporPositions.set([Math.cos(angle) * radius, -0.02 + (time * 0.32 + i * 0.013) % 0.85, 2.7 + Math.sin(angle) * radius], i * 3);
    }
    rainGeometry.attributes.position.needsUpdate = vaporGeometry.attributes.position.needsUpdate = true;
    if (dipTime >= 0) { dipTime += dt; const t = Math.min(1, dipTime / 0.36); const mix = dipTime < 0.36 ? t : Math.max(0, 1 - (dipTime - 0.36) / 0.46); staff.position.lerpVectors(staffHome, staffDip, mix); staffTip.position.lerpVectors(tipHome, tipDip, mix); if (dipTime > 0.82) dipTime = -1; }
    if (coatedSwings && (coatTime -= dt) <= 0) { coatedSwings = 0; staffTip.material.color.copy(tipColor); status('Coating expired'); swingReadout.textContent = '0/3'; }
    for (const dummy of dummies) if (dummy.flash > 0) { dummy.flash -= dt; dummy.splash.material.opacity = Math.max(0, dummy.flash / 0.45); dummy.arcMaterial.opacity = Math.max(0, dummy.flash / 0.45); if (dummy.flash <= 0) dummy.splash.visible = dummy.arcs.visible = false; }
    updateTargets(path, emitter, dt);
    updateOrbs(dt, emitter, cameraPosition);
  }
  return { dip, cast, update };
}
