import * as THREE from 'three';

export const FlameShapeType = { FIREBALL: 'FIREBALL', FIRE_WHIP: 'FIRE_WHIP', VENTURI_LANCE: 'VENTURI_LANCE', VACUUM_DOME: 'VACUUM_DOME' };

const SHAPE_DEFS = {
  FIREBALL: { name: 'Fireball', mp: 12, count: 240, radius: 1.8, dispersion: 0.85, pressureRange: [0.2, 0.6], spinRange: [0, 0.3] },
  FIRE_WHIP: { name: 'Fire Whip', mp: 8.5, count: 180, splinePoints: 12, whipLength: 6, curlRadius: 0.35, pressureRange: [0.4, 0.8], spinRange: [0.6, 1] },
  VENTURI_LANCE: { name: 'Venturi Lance', mp: 10, count: 160, jetLength: 10, coreRadius: 0.15, expansionAngle: 0.08, pressureRange: [0.7, 1], spinRange: [0.1, 0.4], oilMist: true },
  VACUUM_DOME: { name: 'Vacuum Dome', mp: 9, count: 200, domeRadius: 3, coreRadius: 0.25, spiralTurns: 3.5, pressureRange: [0.1, 0.5], spinRange: [0.7, 1] }
};

const COLOR_STOPS = {
  FIREBALL: [{ t: 0, c: new THREE.Color(0x00FFFF) }, { t: 0.4, c: new THREE.Color(0xF59E0B) }, { t: 1, c: new THREE.Color(0xFFFFFF) }],
  FIRE_WHIP: [{ t: 0, c: new THREE.Color(0x38BDF8) }, { t: 0.5, c: new THREE.Color(0xF97316) }, { t: 1, c: new THREE.Color(0xFDE047) }],
  VENTURI_LANCE: [{ t: 0, c: new THREE.Color(0x1D4ED8) }, { t: 0.3, c: new THREE.Color(0x38BDF8) }, { t: 0.7, c: new THREE.Color(0x7DD3FC) }, { t: 1, c: new THREE.Color(0xF8FAFC) }],
  VACUUM_DOME: [{ t: 0, c: new THREE.Color(0x06B6D4) }, { t: 0.5, c: new THREE.Color(0x38BDF8) }, { t: 0.8, c: new THREE.Color(0xF59E0B) }, { t: 1, c: new THREE.Color(0xFFFFFF) }]
};

function getColor(stops, t) {
  for (let i = 0; i < stops.length - 1; i++) {
    if (t >= stops[i].t && t <= stops[i + 1].t) {
      const lt = (t - stops[i].t) / (stops[i + 1].t - stops[i].t);
      return stops[i].c.clone().lerp(stops[i + 1].c, lt);
    }
  }
  return stops[stops.length - 1].c.clone();
}

function createSpline(points) {
  return new THREE.CatmullRomCurve3(points);
}

export function pressureToColor(pressure, oilMist = false) {
  const t = THREE.MathUtils.clamp(pressure / 16, 0, 1);
  const stops = oilMist ? [{ t: 0, c: new THREE.Color(0x1D4ED8) }, { t: 0.5, c: new THREE.Color(0x38BDF8) }, { t: 1, c: new THREE.Color(0xC084FC) }] : COLOR_STOPS[FlameShapeType.FIREBALL];
  return getColor(stops, t);
}

export function createFlameEmitter(scene, type, options = {}) {
  const def = SHAPE_DEFS[type];
  const pressure = options.pressure ?? 0.5;
  const spin = options.spin ?? 0.5;
  const oilMist = options.oilMist ?? false;
  const time = options.time ?? 0;
  const count = def.count;
  const positions = new Float32Array(count * 3);
  const colors = new Float32Array(count * 3);
  const sizes = new Float32Array(count);
  const velocities = new Float32Array(count * 3);
  const life = new Float32Array(count);
  const maxLife = new Float32Array(count);
  const colorStops = oilMist ? [{ t: 0, c: new THREE.Color(0x1D4ED8) }, { t: 0.5, c: new THREE.Color(0x38BDF8) }, { t: 1, c: new THREE.Color(0xC084FC) }] : COLOR_STOPS[type];
  for (let i = 0; i < count; i++) {
    const t = Math.random();
    const c = getColor(colorStops, t);
    colors[i * 3] = c.r; colors[i * 3 + 1] = c.g; colors[i * 3 + 2] = c.b;
    sizes[i] = 0.05 + Math.random() * 0.1;
    life[i] = 0;
    maxLife[i] = 0.5 + Math.random();
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  geo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
  geo.setAttribute('size', new THREE.BufferAttribute(sizes, 1));
  geo.setAttribute('velocity', new THREE.BufferAttribute(velocities, 3));
  geo.setAttribute('life', new THREE.BufferAttribute(life, 1));
  geo.setAttribute('maxLife', new THREE.BufferAttribute(maxLife, 1));
  const mat = new THREE.PointsMaterial({ size: 0.1, vertexColors: true, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true });
  const points = new THREE.Points(geo, mat);
  scene.add(points);
  const splinePts = [];
  const spline = new THREE.CatmullRomCurve3(splinePts);
  const splineLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints(splinePts), new THREE.LineBasicMaterial({ color: 0xF59E0B }));
  scene.add(splineLine);
  return { points, splineLine, geometry: geo, def, pressure, spin, oilMist, time, positions, colors, sizes, velocities, life, maxLife, colorStops };
}

export function updateFlameEmitter(emitter, dt) {
  const { geometry, def, pressure, spin, oilMist, time, positions, colors, sizes, velocities, life, maxLife, colorStops } = emitter;
  const newTime = time + dt;
  const count = def.count;
  for (let i = 0; i < count; i++) {
    life[i] += dt;
    const lifeRatio = life[i] / maxLife[i];
    if (lifeRatio >= 1) {
      life[i] = 0;
      maxLife[i] = 0.5 + Math.random();
      const t = Math.random();
      const c = getColor(colorStops, t);
      colors[i * 3] = c.r; colors[i * 3 + 1] = c.g; colors[i * 3 + 2] = c.b;
      if (def.name === 'Fireball') {
        const r = def.radius * (0.5 + pressure * 0.8);
        const theta = Math.random() * Math.PI * 2;
        const phi = Math.acos(2 * Math.random() - 1);
        const radius = r * (0.3 + Math.random() * 0.7);
        positions[i * 3] = radius * Math.sin(phi) * Math.cos(theta);
        positions[i * 3 + 1] = radius * Math.cos(phi);
        positions[i * 3 + 2] = radius * Math.sin(phi) * Math.sin(theta);
        const vMult = 0.5 + pressure * 2;
        velocities[i * 3] = (Math.random() - 0.5) * vMult;
        velocities[i * 3 + 1] = (Math.random() - 0.5) * vMult;
        velocities[i * 3 + 2] = (Math.random() - 0.5) * vMult;
      } else if (def.name === 'Fire Whip') {
        const pts = [];
        for (let j = 0; j <= def.splinePoints; j++) {
          const tt = j / def.splinePoints;
          const angle = tt * Math.PI * 2 * spin * 1.5 + newTime * 3;
          const radius = def.curlRadius * (1 + tt * 2);
          pts.push(new THREE.Vector3(Math.cos(angle) * radius, tt * def.whipLength, Math.sin(angle) * radius));
        }
        const sp = createSpline(pts);
        const pos = sp.getPoint(t);
        const tan = sp.getTangent(t).normalize();
        const nor = new THREE.Vector3(-tan.z, 0, tan.x).normalize();
        const off = (Math.random() - 0.5) * def.curlRadius * 0.5;
        positions[i * 3] = pos.x + nor.x * off;
        positions[i * 3 + 1] = pos.y;
        positions[i * 3 + 2] = pos.z + nor.z * off;
        const speed = 2 + pressure * 4;
        velocities[i * 3] = tan.x * speed + (Math.random() - 0.5) * 0.5;
        velocities[i * 3 + 1] = tan.y * speed;
        velocities[i * 3 + 2] = tan.z * speed + (Math.random() - 0.5) * 0.5;
      } else if (def.name === 'Venturi Lance') {
        const tt = Math.pow(Math.random(), 0.5);
        const y = tt * def.jetLength;
        const radiusAtY = def.coreRadius + y * Math.tan(def.expansionAngle);
        const r = radiusAtY * Math.sqrt(Math.random());
        const theta = Math.random() * Math.PI * 2;
        positions[i * 3] = r * Math.cos(theta);
        positions[i * 3 + 1] = y;
        positions[i * 3 + 2] = r * Math.sin(theta);
        const speed = 8 + pressure * 12;
        velocities[i * 3] = (Math.random() - 0.5) * 0.3;
        velocities[i * 3 + 1] = speed;
        velocities[i * 3 + 2] = (Math.random() - 0.5) * 0.3;
      } else {
        const tt = Math.random();
        const radius = def.domeRadius * (1 - tt * 0.7);
        const turns = def.spiralTurns * tt;
        const angle = turns * Math.PI * 2 + newTime * 2 * spin;
        const y = (tt - 0.5) * def.domeRadius * 0.8;
        positions[i * 3] = radius * Math.cos(angle);
        positions[i * 3 + 1] = y;
        positions[i * 3 + 2] = radius * Math.sin(angle);
        const inwardSpeed = 3 + pressure * 5;
        const dirX = -positions[i * 3] / (radius + 0.001);
        const dirZ = -positions[i * 3 + 2] / (radius + 0.001);
        velocities[i * 3] = dirX * inwardSpeed + (Math.random() - 0.5) * 0.4;
        velocities[i * 3 + 1] = -y * 0.5 + (Math.random() - 0.5) * 0.3;
        velocities[i * 3 + 2] = dirZ * inwardSpeed + (Math.random() - 0.5) * 0.4;
      }
      continue;
    }
    positions[i * 3] += velocities[i * 3] * dt;
    positions[i * 3 + 1] += velocities[i * 3 + 1] * dt;
    positions[i * 3 + 2] += velocities[i * 3 + 2] * dt;
    const fade = 1 - lifeRatio * 0.5;
    sizes[i] *= fade;
    const t = 1 - lifeRatio;
    const c = getColor(colorStops, t);
    colors[i * 3] = c.r * fade;
    colors[i * 3 + 1] = c.g * fade;
    colors[i * 3 + 2] = c.b * fade;
  }
  geometry.attributes.position.needsUpdate = true;
  geometry.attributes.size.needsUpdate = true;
  geometry.attributes.color.needsUpdate = true;
  geometry.attributes.life.needsUpdate = true;
  emitter.time = newTime;
}

export function getFlameShapeInfo(type) { return SHAPE_DEFS[type] || null; }
export function getAllFlameShapeTypes() { return Object.values(FlameShapeType); }
export function estimateMpCost(type, pressure = 0.5) { const d = SHAPE_DEFS[type]; return d ? d.mp * (1 + pressure * 0.5) : 0; }
