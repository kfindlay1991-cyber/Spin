import type { SpinAxisConfig, Vec3 } from './axisController';

export type RotationForm = 'vortex' | 'sheet' | 'shell' | 'helix';
export type PathBehavior = 'forward' | 'orbit' | 'wall' | 'return';

export interface FieldEvalParams {
  form: RotationForm;
  path: PathBehavior;
  envelopeRadius: number;
  coupling: number;
  timeSec: number;
  netOmega: number;
  center?: Vec3;
}

export function evaluateSpinFieldVelocity(
  pos: Vec3,
  axes: readonly SpinAxisConfig[],
  params: FieldEvalParams
): Vec3 {
  const active = axes.filter((axis) => axis.enabled);
  const count = active.length;
  const radius = Math.max(0.5, params.envelopeRadius);
  const cx = params.center?.x ?? 0;
  const cy = params.center?.y ?? 0.25;
  const cz = params.center?.z ?? 0;

  let vx = 0;
  let vy = 0;
  let vz = 0;

  for (let j = 0; j < count; j++) {
    const axis = active[j];
    const offset = count > 1 ? 0.14 * radius : 0;
    const ox = cx + (j === 1 ? offset : j === 2 ? -offset : 0);
    const oz = cz + (j === 2 ? offset * 0.7 : 0);

    const rx = pos.x - ox;
    const ry = pos.y - cy;
    const rz = pos.z - oz;

    const u = axis.unitVec;
    const projection = rx * u.x + ry * u.y + rz * u.z;
    const px = rx - projection * u.x;
    const py = ry - projection * u.y;
    const pz = rz - projection * u.z;
    const perpendicularRadius = Math.hypot(px, py, pz) + 0.08;

    const normalizedRadius = perpendicularRadius / radius;
    const falloff = normalizedRadius < 1
      ? 0.45 + 0.55 * normalizedRadius
      : Math.exp(-1.15 * (normalizedRadius - 1));

    const sx = u.y * pz - u.z * py;
    const sy = u.z * px - u.x * pz;
    const sz = u.x * py - u.y * px;
    const speedScale = axis.omega * 0.34 * falloff;

    vx += sx * speedScale;
    vy += sy * speedScale;
    vz += sz * speedScale;

    if (params.form === 'vortex') {
      const pull = (perpendicularRadius - radius * 0.55) * 0.45;
      vx -= (px / perpendicularRadius) * pull + u.x * (0.05 * Math.sign(axis.omega || 1) * Math.min(8, Math.abs(axis.omega)));
      vy -= (py / perpendicularRadius) * pull - u.y * (0.038 * Math.abs(axis.omega));
      vz -= (pz / perpendicularRadius) * pull;
    } else if (params.form === 'sheet') {
      vx -= u.x * projection * 2.4;
      vy -= u.y * projection * 2.4;
      vz -= u.z * projection * 2.4;
      const edgePull = (perpendicularRadius - radius * 0.78) * 0.55;
      vx -= (px / perpendicularRadius) * edgePull;
      vy -= (py / perpendicularRadius) * edgePull;
      vz -= (pz / perpendicularRadius) * edgePull;
    } else if (params.form === 'shell') {
      const distance = Math.hypot(rx, ry, rz) + 0.05;
      const shellError = (distance - radius * 0.92) * 2.3;
      vx -= (rx / distance) * shellError;
      vy -= (ry / distance) * shellError;
      vz -= (rz / distance) * shellError;
    } else if (params.form === 'helix') {
      const phaseWave = Math.sin(projection * 1.4 - axis.phase);
      const targetRadius = radius * (0.58 + 0.18 * phaseWave);
      const radiusError = (perpendicularRadius - targetRadius) * 1.45;
      vx -= (px / perpendicularRadius) * radiusError;
      vy -= (py / perpendicularRadius) * radiusError;
      vz -= (pz / perpendicularRadius) * radiusError;
      const climb = 0.22 * axis.omega;
      vx += u.x * climb;
      vy += u.y * climb;
      vz += u.z * climb;
    }
  }

  if (count > 1 && params.coupling > 0.02) {
    const a0 = active[0];
    const a1 = active[1];
    const beat = Math.sin(a0.phase - a1.phase);
    const gx = a0.unitVec.y * a1.unitVec.z - a0.unitVec.z * a1.unitVec.y;
    const gy = a0.unitVec.z * a1.unitVec.x - a0.unitVec.x * a1.unitVec.z;
    const gz = a0.unitVec.x * a1.unitVec.y - a0.unitVec.y * a1.unitVec.x;
    const couplingAmplitude = params.coupling * beat * 0.9;
    vx += gx * couplingAmplitude;
    vy += gy * couplingAmplitude;
    vz += gz * couplingAmplitude;
  }

  const netMagnitude = Math.max(1.2, params.netOmega);
  if (params.path === 'forward') {
    vz += 0.42 * Math.min(12, netMagnitude);
  } else if (params.path === 'orbit') {
    const dx = pos.x - cx;
    const dy = pos.y - cy;
    const dz = pos.z - cz;
    const distance = Math.hypot(dx, dy, dz) + 0.01;
    if (distance > radius * 1.15) {
      const pull = (distance - radius * 1.15) * 2.2;
      vx -= (dx / distance) * pull;
      vy -= (dy / distance) * pull;
      vz -= (dz / distance) * pull;
    }
  } else if (params.path === 'wall') {
    const wallX = cx + radius * 0.92;
    const distanceToWall = wallX - pos.x;
    if (distanceToWall < radius * 0.85) {
      const suction = Math.max(0, 1 - Math.abs(distanceToWall) / (radius * 0.9)) * 2.8;
      vx += distanceToWall > 0.22 ? suction : -suction * 2.6;
      vz += suction * 1.45;
    }
  } else if (params.path === 'return') {
    const zSign = pos.x - cx >= 0 ? 1 : -1;
    vz += zSign * (1.5 + 0.16 * netMagnitude);
    vx -= (pos.z - cz) * 0.55;
    vy += Math.sin(params.timeSec * 1.1) * 0.28;
  }

  return { x: vx, y: vy, z: vz };
}
