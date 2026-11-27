/**
 * THE PRAGMATIST 3D — Integrated Combat Loop & 4-Step Combo Pipeline
 * Connects: progression_gates.json -> VoxelFluidGrid -> Enemy State -> GLSL Uniforms
 */
import { VoxelFluidGrid, Vec3, BlastEvent } from './voxel_fluid_grid';
import progressionGates from '../config/progression_gates.json';

export interface CombatEntity {
  id: string;
  hp: number;
  maxHp: number;
  position: Vec3;
  armorTempK: number;
  heatedTimerS: number;
  isBrittlePrimed: boolean;
  laserLockProgressS?: number;
}

export interface ShaderUniformState {
  u_temp_k: number;
  u_phi: number;
  u_delta_p: number;
  u_radius_m: number;
  u_freq_hz: number;
  u_amplitude: number;
}

export class PragmatistCombatController {
  public grid: VoxelFluidGrid;
  public comboStep = 0;
  public comboWindowTimer = 0;
  public readonly maxComboWindowS = 8.0;
  public mcCurrentMp = progressionGates.mc_hard_caps.disciplined_max_mp; // 14.5 MP disciplined ceiling

  constructor() {
    this.grid = new VoxelFluidGrid({ x: -30, y: -4.5, z: -30 }, { x: 30, y: 45, z: 30 });
  }

  private advanceCombo(): { dmgMult: number; impulseMult: number; aoeBonusM: number } {
    this.comboStep = Math.min(7, this.comboStep + 1);
    this.comboWindowTimer = this.maxComboWindowS;
    const entry = progressionGates.chain_scaling[this.comboStep - 1];
    return {
      dmgMult: entry.dmg_mult,
      impulseMult: entry.impulse_mult,
      aoeBonusM: entry.aoe_bonus_m,
    };
  }

  public executeFourStepCombo(targetPos: Vec3, enemies: CombatEntity[]): void {
    // Step 1: Aerosol Oil-Mist Globe (0.0 MP)
    const scale1 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, 5.0 + scale1.aoeBonusM, {
      fuelConc: 0.85,
      density: 1.24,
      opacity: 0.72,
      polarity: '0-Spin',
      ttl: 18.0,
    });

    // Step 2: CCW+CC Stabilized Shear Wind-Spin (1.25 MP)
    this.mcCurrentMp = Math.max(0, this.mcCurrentMp - 1.25);
    const scale2 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, 4.5 + scale2.aoeBonusM, {
      deltaP: -580,
      polarity: 'CCW+CC',
      windVel: { x: 0, y: 0.5, z: 0 },
      ttl: 6.0,
    });

    // Step 3: Ember / Friction Spark (0.0 MP) -> 1,920 K Blue Flame Ignition
    const scale3 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, 3.2 + scale3.aoeBonusM, {
      tempK: 1920,
      polarity: 'CCW+CC',
      ttl: 7.0,
    });

    for (const enemy of enemies) {
      const dist = Math.hypot(
        enemy.position.x - targetPos.x,
        enemy.position.y - targetPos.y,
        enemy.position.z - targetPos.z
      );
      if (dist <= 6.5) {
        enemy.armorTempK = 850;
        enemy.heatedTimerS = 7.0;
      }
    }

    // Step 4: Saltpeter Cold-Fog (2.0 MP combo) + Charged Staff Strike (0.0 MP)
    this.mcCurrentMp = Math.max(0, this.mcCurrentMp - 2.0);
    const scale4 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, 4.2 + scale4.aoeBonusM, {
      tempK: 268,
      ttl: 4.0,
    });

    for (const enemy of enemies) {
      const dist = Math.hypot(
        enemy.position.x - targetPos.x,
        enemy.position.y - targetPos.y,
        enemy.position.z - targetPos.z
      );
      if (dist <= 5.2) {
        const baseStaffDmg = 22;
        const shatterBonus = enemy.heatedTimerS > 0 ? 2.5 : 1.0;
        const finalDamage = Math.round(baseStaffDmg * scale4.dmgMult * shatterBonus);
        enemy.hp = Math.max(0, enemy.hp - finalDamage);
        enemy.isBrittlePrimed = false;
        enemy.heatedTimerS = 0;
        enemy.armorTempK = 268;
      }
    }
  }

  public tickFrame(
    dt: number,
    elapsedTime: number,
    activeVortexPos: Vec3,
    mcPos: Vec3,
    enemies: CombatEntity[]
  ): { triggeredBlasts: BlastEvent[]; shaderUniforms: ShaderUniformState } {
    if (this.comboWindowTimer > 0) {
      this.comboWindowTimer -= dt;
      if (this.comboWindowTimer <= 0) {
        this.comboStep = 0;
      }
    }

    const triggeredBlasts = this.grid.update(dt, elapsedTime);
    for (const blast of triggeredBlasts) {
      for (const enemy of enemies) {
        const d = Math.hypot(
          enemy.position.x - blast.position.x,
          enemy.position.y - blast.position.y,
          enemy.position.z - blast.position.z
        );
        if (d <= blast.radiusM) {
          enemy.hp = Math.max(0, enemy.hp - 180);
        }
      }
    }

    for (const enemy of enemies) {
      if (enemy.id === 'overwatch_sniper' && enemy.laserLockProgressS !== undefined) {
        const occluded = this.grid.isRayOccludedByVapor(enemy.position, mcPos, 0.45);
        if (occluded) {
          enemy.laserLockProgressS = Math.max(0, enemy.laserLockProgressS - dt * 1.5);
        } else {
          enemy.laserLockProgressS = Math.min(2.2, enemy.laserLockProgressS + dt);
        }
      }
    }

    const cellSample = this.grid.sampleShaderUniforms(activeVortexPos);
    const shaderUniforms: ShaderUniformState = {
      u_temp_k: cellSample.tempK,
      u_phi: cellSample.phi,
      u_delta_p: cellSample.deltaP,
      u_radius_m: 1.4 + this.comboStep * 0.85,
      u_freq_hz: Math.abs(cellSample.deltaP) > 200 ? 12.0 : 20.0,
      u_amplitude: Math.min(1.0, Math.abs(cellSample.deltaP) / 580.0),
    };

    return { triggeredBlasts, shaderUniforms };
  }
}
