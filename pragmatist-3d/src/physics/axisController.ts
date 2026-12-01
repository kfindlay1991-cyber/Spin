export type AxisMode = 'basis8' | 'legacy15';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export interface SpinAxisConfig {
  id: string;
  label: string;
  enabled: boolean;
  pitchDeg: number;
  yawDeg: number;
  torque: number;
  inertia: number;
  friction: number;
  omega: number;
  phase: number;
  impulseTorque: number;
  unitVec: Vec3;
}

export interface AxisTelemetry {
  netOmega: number;
  netTorque: number;
  rotationalEnergy: number;
  netAxisVec: Vec3;
  activeCount: number;
}

const DEG2RAD = Math.PI / 180;
const TWO_PI = Math.PI * 2;

export const BASIS_8_PRESET: Array<Omit<SpinAxisConfig, 'unitVec' | 'impulseTorque'>> = [
  { id: 'A1', label: 'A1 · Primary Vertical Vortex', enabled: true, pitchDeg: 88, yawDeg: 0, torque: 16.0, inertia: 2.0, friction: 0.42, omega: 7.5, phase: 0.2 },
  { id: 'A2', label: 'A2 · E–W Shear Roll', enabled: false, pitchDeg: 4, yawDeg: 0, torque: 14.0, inertia: 2.4, friction: 0.40, omega: 6.0, phase: 1.4 },
  { id: 'A3', label: 'A3 · N–S Baroclinic Roll', enabled: false, pitchDeg: 4, yawDeg: 90, torque: -13.5, inertia: 2.5, friction: 0.40, omega: -5.8, phase: 2.7 },
  { id: 'A4', label: 'A4 · Gyroscopic Nutation', enabled: false, pitchDeg: 42, yawDeg: -45, torque: 15.0, inertia: 2.2, friction: 0.38, omega: 6.8, phase: 3.9 },
  { id: 'A5', label: 'A5 · Helical Updraft Spiral', enabled: false, pitchDeg: -36, yawDeg: 130, torque: 17.5, inertia: 1.9, friction: 0.36, omega: 8.2, phase: 4.8 },
  { id: 'A6', label: 'A6 · Coandă Boundary Curl', enabled: false, pitchDeg: 24, yawDeg: -120, torque: 14.5, inertia: 2.3, friction: 0.44, omega: 6.2, phase: 5.5 },
  { id: 'A7', label: 'A7 · Slosh & Repose Tilt', enabled: false, pitchDeg: -60, yawDeg: 35, torque: -11.0, inertia: 3.1, friction: 0.46, omega: -4.4, phase: 0.9 },
  { id: 'A8', label: 'A8 · Tether / Lorentz Cone', enabled: false, pitchDeg: 55, yawDeg: 155, torque: 18.0, inertia: 2.1, friction: 0.39, omega: 8.0, phase: 2.1 },
];

export function computeAxisUnitVec(
  pitchDeg: number,
  yawDeg: number,
  globalAngleDeg = 0
): Vec3 {
  const p = pitchDeg * DEG2RAD;
  const y = yawDeg * DEG2RAD;
  const x = Math.cos(p) * Math.sin(y);
  const yy = Math.sin(p);
  const z = Math.cos(p) * Math.cos(y);
  const ga = globalAngleDeg * DEG2RAD;
  const cg = Math.cos(ga);
  const sg = Math.sin(ga);
  const rx = x * cg - yy * sg;
  const ry = x * sg + yy * cg;
  const len = Math.hypot(rx, ry, z) || 1;
  return { x: rx / len, y: ry / len, z };
}

export class AxisController {
  public axes: SpinAxisConfig[] = [];
  public globalAngleDeg = 0;
  public coupling = 0.25;
  public mode: AxisMode = 'basis8';

  constructor(mode: AxisMode = 'basis8') {
    this.setMode(mode);
  }

  public setMode(mode: AxisMode): void {
    this.mode = mode;
    if (mode === 'basis8') {
      this.axes = BASIS_8_PRESET.map((cfg) => ({
        ...cfg,
        impulseTorque: 0,
        unitVec: computeAxisUnitVec(cfg.pitchDeg, cfg.yawDeg, this.globalAngleDeg),
      }));
    } else {
      this.axes = Array.from({ length: 15 }, (_, idx) => {
        const pitch = ((idx * 37) % 160) - 80;
        const yaw = ((idx * 73) % 360) - 180;
        return {
          id: `A${idx + 1}`,
          label: `Axis ${idx + 1}`,
          enabled: idx === 0,
          pitchDeg: pitch,
          yawDeg: yaw,
          torque: idx % 2 === 0 ? 14 : -13,
          inertia: 2.0 + (idx % 4) * 0.35,
          friction: 0.4,
          omega: idx === 0 ? 6.5 : 0,
          phase: (idx * 1.17) % TWO_PI,
          impulseTorque: 0,
          unitVec: computeAxisUnitVec(pitch, yaw, this.globalAngleDeg),
        };
      });
    }
  }

  public injectFingertipTorque(impulseNm: number): void {
    const active = this.axes.filter((axis) => axis.enabled);
    active.forEach((axis, idx) => {
      axis.impulseTorque += impulseNm * (idx === 0 ? 1.0 : 0.45);
    });
  }

  public step(dt: number, substeps = 2): AxisTelemetry {
    const active = this.axes.filter((axis) => axis.enabled);
    const count = active.length;

    active.forEach((axis) => {
      axis.unitVec = computeAxisUnitVec(axis.pitchDeg, axis.yawDeg, this.globalAngleDeg);
    });

    const h = dt / Math.max(1, substeps);
    for (let substep = 0; substep < substeps; substep++) {
      const couplingTorques = new Float64Array(count);

      for (let i = 0; i < count; i++) {
        const ai = active[i];
        for (let j = 0; j < count; j++) {
          if (i === j) continue;
          const aj = active[j];
          const align = ai.unitVec.x * aj.unitVec.x + ai.unitVec.y * aj.unitVec.y + ai.unitVec.z * aj.unitVec.z;
          const dPhase = ai.phase - aj.phase;
          const viscous = this.coupling * align * (aj.omega - ai.omega) * 1.45;
          const gyro = this.coupling * (1 - Math.abs(align)) * aj.omega * 0.42 * Math.sin(dPhase);
          couplingTorques[i] += viscous + gyro;
        }
      }

      for (let i = 0; i < count; i++) {
        const axis = active[i];
        const netTau = axis.torque + couplingTorques[i] + axis.impulseTorque - axis.friction * axis.omega;
        const alpha = netTau / Math.max(0.25, axis.inertia);
        axis.omega = Math.max(-48, Math.min(48, axis.omega + alpha * h));
        axis.phase = (((axis.phase + axis.omega * h) % TWO_PI) + TWO_PI) % TWO_PI;
        axis.impulseTorque *= Math.exp(-3.2 * h);
        if (Math.abs(axis.impulseTorque) < 0.01) axis.impulseTorque = 0;
      }
    }

    return this.computeTelemetry(active);
  }

  public computeTelemetry(active = this.axes.filter((axis) => axis.enabled)): AxisTelemetry {
    let wx = 0, wy = 0, wz = 0;
    let tx = 0, ty = 0, tz = 0;
    let energy = 0;

    for (const axis of active) {
      wx += axis.unitVec.x * axis.omega;
      wy += axis.unitVec.y * axis.omega;
      wz += axis.unitVec.z * axis.omega;
      const totalTorque = axis.torque + axis.impulseTorque;
      tx += axis.unitVec.x * totalTorque;
      ty += axis.unitVec.y * totalTorque;
      tz += axis.unitVec.z * totalTorque;
      energy += 0.5 * axis.inertia * axis.omega * axis.omega;
    }

    const netOmega = Math.hypot(wx, wy, wz);
    const netTorque = Math.hypot(tx, ty, tz);

    return {
      netOmega,
      netTorque,
      rotationalEnergy: energy,
      netAxisVec: netOmega > 1e-4
        ? { x: wx / netOmega, y: wy / netOmega, z: wz / netOmega }
        : { x: 0, y: 1, z: 0 },
      activeCount: active.length,
    };
  }
}
