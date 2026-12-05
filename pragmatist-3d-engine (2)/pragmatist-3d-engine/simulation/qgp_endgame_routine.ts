/**
 * THE PRAGMATIST 3D — 4-Phase Quark-Gluon Plasma (QGP) Synchronized Event
 * Enforces MC progression cap (no solo QGP) and Partner Circuit-Breaker load sharing.
 */
import { Vec3 } from './voxel_fluid_grid';

export type QGPPhase =
  | 'IDLE'
  | 'PHASE_1_HEAVY_ION_INJECTION'
  | 'PHASE_2_MAGNETIC_IONIZATION'
  | 'PHASE_3_RELATIVISTIC_DRIVE'
  | 'PHASE_4_DECONFINEMENT_JET'
  | 'ABORTED_OVERLOAD';

export interface QGPParticipant {
  entityId: string;
  role: 'CASTER_MC' | 'THERMAL_INJECTOR' | 'CONFINEMENT_ANCHOR' | 'CIRCUIT_BREAKER';
  currentMp: number;
  maxHp: number;
  currentHp: number;
  isDisrupted: boolean;
}

export interface QGPOutputEffect {
  jetOrigin: Vec3;
  jetDirection: Vec3;
  energyDensityGeVFm3: number; // Target: 0.5 GeV/fm³ deconfinement threshold
  lorentzGamma: number;        // Relativistic compression factor (0.99999c -> 223.6)
  circuitBreakerDamage: number;
  shaderColorHex: string[];
}

export class QGPEndgameRoutine {
  public phase: QGPPhase = 'IDLE';
  public phaseTimer = 0;

  private readonly phaseDurations: Record<
    Exclude<QGPPhase, 'IDLE' | 'ABORTED_OVERLOAD'>,
    number
  > = {
    PHASE_1_HEAVY_ION_INJECTION: 0.45, // Vaporizes Au-197 (Z=79) / Pb-208 (Z=82)
    PHASE_2_MAGNETIC_IONIZATION: 0.40, // Strips electrons -> Au 79+ inside Lorentz cage
    PHASE_3_RELATIVISTIC_DRIVE: 0.50,  // Counter-rotating lightning accelerates to 0.99999c
    PHASE_4_DECONFINEMENT_JET: 0.25,   // 0.5 GeV/fm³ collision -> Zero-viscosity jet + Hadron flash
  };

  /**
   * Validates that 3–4 coordinated entities are present (MC cannot solo-cast QGP)
   */
  public canInitiate(participants: QGPParticipant[]): { ok: boolean; reason?: string } {
    const hasMC = participants.some((p) => p.role === 'CASTER_MC' && !p.isDisrupted);
    const hasThermal = participants.some((p) => p.role === 'THERMAL_INJECTOR' && !p.isDisrupted);
    const hasBreaker = participants.some((p) => p.role === 'CIRCUIT_BREAKER' && !p.isDisrupted);

    if (!hasMC || !hasThermal) {
      return { ok: false, reason: 'Requires synchronized team roles (MC + Thermal/Magnetic allies).' };
    }
    if (!hasBreaker) {
      return { ok: false, reason: 'Missing Partner Circuit-Breaker: lethal self-ionization risk.' };
    }
    return { ok: true };
  }

  public start(participants: QGPParticipant[]): boolean {
    if (!this.canInitiate(participants).ok) return false;
    this.phase = 'PHASE_1_HEAVY_ION_INJECTION';
    this.phaseTimer = 0;
    return true;
  }

  public update(
    dt: number,
    participants: QGPParticipant[],
    origin: Vec3,
    direction: Vec3
  ): QGPOutputEffect | null {
    if (this.phase === 'IDLE' || this.phase === 'ABORTED_OVERLOAD') return null;

    if (participants.some((p) => p.isDisrupted)) {
      this.phase = 'ABORTED_OVERLOAD';
      return null;
    }

    this.phaseTimer += dt;
    const targetDuration = this.phaseDurations[this.phase];
    if (this.phaseTimer < targetDuration) return null;

    this.phaseTimer = 0;
    switch (this.phase) {
      case 'PHASE_1_HEAVY_ION_INJECTION':
        this.phase = 'PHASE_2_MAGNETIC_IONIZATION';
        return null;
      case 'PHASE_2_MAGNETIC_IONIZATION':
        this.phase = 'PHASE_3_RELATIVISTIC_DRIVE';
        return null;
      case 'PHASE_3_RELATIVISTIC_DRIVE':
        this.phase = 'PHASE_4_DECONFINEMENT_JET';
        return null;
      case 'PHASE_4_DECONFINEMENT_JET': {
        this.phase = 'IDLE';
        const breaker = participants.find((p) => p.role === 'CIRCUIT_BREAKER');
        const inductionStrain = breaker ? Math.round(breaker.maxHp * 0.35) : 0;
        if (breaker) {
          breaker.currentHp = Math.max(1, breaker.currentHp - inductionStrain);
        }
        return {
          jetOrigin: { ...origin },
          jetDirection: { ...direction },
          energyDensityGeVFm3: 0.5,
          lorentzGamma: 223.6,
          circuitBreakerDamage: inductionStrain,
          shaderColorHex: ['#F8FAFC', '#C084FC', '#38BDF8'],
        };
      }
    }
  }
}
