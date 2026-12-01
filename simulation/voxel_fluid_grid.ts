/**
 * THE PRAGMATIST 3D — Voxel-Lite Fluid, Buoyancy, Raycast Occlusion & Chain Graph
 * Engine Unit Standard: 1.0 unit = 1.0 meter (m) [100.0 cm in Unreal Engine 5]
 * Grid Resolution: 1.5m x 1.5m x 1.5m cells | Fluid Tick: 0.1s (10 Hz)
 */

import progressionGates from '../config/progression_gates.json';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export type SpinPolarity =
  | '0-Spin'
  | 'CC'
  | 'CCW'
  | 'CC+CC'
  | 'CCW+CC'
  | 'CCW+CCW'
  | 'CC+CCW';

export interface VoxelCell {
  tempK: number;      // Ambient: 293.0 K (20°C)
  fuelConc: number;   // mol/m³ (Aerosol Oil-Mist)
  poisonConc: number; // mol/m³ (Blight-Ash / Miasma)
  ionConc: number;    // mol/m³ (2.0 M NaCl Ionized Mist)
  metalConc: number;  // kg/m³ (0.65 kg/m³ Cu/Fe shavings)
  density: number;    // kg/m³ (Ambient air = 1.204 kg/m³)
  windVel: Vec3;      // m/s advection vector
  deltaP: number;     // Pascals (Pa) core pressure differential
  polarity: SpinPolarity;
  opacity: number;    // [0.0, 1.0] for Sniper laser raycast occlusion
  ttl: number;        // Remaining cloud life in seconds
}

export interface BlastEvent {
  type: 'OVERPRESSURE_IMPLOSION' | 'BLUE_FLAME_SHEAR' | 'MIASMA_CYCLONE' | 'PLASMA_ARC';
  position: Vec3;
  radiusM: number;
  forceN: number;
  deltaPKPa: number;
  tempK: number;
  chainStep: number;
  damageMult: number;
  impulseMult: number;
  triggerTime: number;
}

export class VoxelFluidGrid {
  public readonly cellSize = 1.5; // 1.5m x 1.5m x 1.5m
  public readonly tickRate = 0.1; // 0.1s physics step
  public readonly ambientTempK = 293.0;
  public readonly ambientDensity = 1.204;

  private nx: number;
  private ny: number;
  private nz: number;
  private origin: Vec3; // Supports sunken basement down to y = -4.5m (-3.6m node)
  private cells: VoxelCell[];
  private scratchCells: VoxelCell[];
  private pendingEvents: BlastEvent[] = [];
  private accumulator = 0;
  private chainStep = 1;
  private visualShellActive = false;
  private triggerCooldownS: number[] = [];

  constructor(worldMin: Vec3, worldMax: Vec3) {
    this.origin = { ...worldMin };
    this.nx = Math.max(1, Math.ceil((worldMax.x - worldMin.x) / this.cellSize));
    this.ny = Math.max(1, Math.ceil((worldMax.y - worldMin.y) / this.cellSize));
    this.nz = Math.max(1, Math.ceil((worldMax.z - worldMin.z) / this.cellSize));

    const total = this.nx * this.ny * this.nz;
    this.cells = Array.from({ length: total }, () => this.createAmbientCell());
    this.scratchCells = Array.from({ length: total }, () => this.createAmbientCell());
    this.triggerCooldownS = Array(total).fill(0);
  }

  private createAmbientCell(): VoxelCell {
    return {
      tempK: this.ambientTempK,
      fuelConc: 0,
      poisonConc: 0,
      ionConc: 0,
      metalConc: 0,
      density: this.ambientDensity,
      windVel: { x: 0, y: 0, z: 0 },
      deltaP: 0,
      polarity: '0-Spin',
      opacity: 0,
      ttl: 0,
    };
  }

  public worldToGrid(pos: Vec3): { ix: number; iy: number; iz: number } | null {
    const ix = Math.floor((pos.x - this.origin.x) / this.cellSize);
    const iy = Math.floor((pos.y - this.origin.y) / this.cellSize);
    const iz = Math.floor((pos.z - this.origin.z) / this.cellSize);
    if (ix < 0 || ix >= this.nx || iy < 0 || iy >= this.ny || iz < 0 || iz >= this.nz) {
      return null;
    }
    return { ix, iy, iz };
  }

  public isVisualVaporColumn(tempK: number): boolean {
    return tempK >= 650;
  }

  public isVisualShellActive(tempK: number): boolean {
    return tempK > 2200;
  }

  public setChainStep(chainStep: number): void {
    this.chainStep = Math.max(1, chainStep);
  }

  public deriveChainScale(): { damageMult: number; impulseMult: number; aoeBonusM: number } {
    const exact = progressionGates.chain_scaling[this.chainStep - 1];
    if (exact) return { damageMult: exact.dmg_mult, impulseMult: exact.impulse_mult, aoeBonusM: exact.aoe_bonus_m };
    const lastIndex = progressionGates.chain_scaling.length - 1;
    const last = progressionGates.chain_scaling[lastIndex];
    const previous = progressionGates.chain_scaling[lastIndex - 1];
    const extra = this.chainStep - progressionGates.chain_scaling.length;
    return {
      damageMult: last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult),
      impulseMult: last.impulse_mult + extra * (last.impulse_mult - previous.impulse_mult),
      aoeBonusM: last.aoe_bonus_m + extra * (last.aoe_bonus_m - previous.aoe_bonus_m),
    };
  }

  public chainRadius(step: number = this.chainStep): number {
    const scale = this.deriveChainScaleForStep(step);
    return 1.4 + step * 0.85 + scale.aoeBonusM;
  }

  private deriveChainScaleForStep(step: number): { damageMult: number; impulseMult: number; aoeBonusM: number } {
    const exact = progressionGates.chain_scaling[step - 1];
    if (exact) return { damageMult: exact.dmg_mult, impulseMult: exact.impulse_mult, aoeBonusM: exact.aoe_bonus_m };
    const lastIndex = progressionGates.chain_scaling.length - 1;
    const last = progressionGates.chain_scaling[lastIndex];
    const previous = progressionGates.chain_scaling[lastIndex - 1];
    const extra = step - progressionGates.chain_scaling.length;
    return {
      damageMult: last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult),
      impulseMult: last.impulse_mult + extra * (last.impulse_mult - previous.impulse_mult),
      aoeBonusM: last.aoe_bonus_m + extra * (last.aoe_bonus_m - previous.aoe_bonus_m),
    };
  }

  public deriveChainTemperature(cell: VoxelCell): number {
    const exact = progressionGates.chain_scaling[this.chainStep - 1];
    let damageMultiplier: number;
    if (exact) {
      damageMultiplier = exact.dmg_mult;
    } else {
      const lastIndex = progressionGates.chain_scaling.length - 1;
      const last = progressionGates.chain_scaling[lastIndex];
      const previous = progressionGates.chain_scaling[lastIndex - 1];
      const extra = this.chainStep - progressionGates.chain_scaling.length;
      damageMultiplier = last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult);
    }

    const fuelMultiplier = 1 + cell.fuelConc * 0.08;
    const ionMultiplier = 1 + cell.ionConc * 0.12;
    const metalMultiplier = 1 + cell.metalConc * 0.08;
    const elementalMultiplier = fuelMultiplier * ionMultiplier * metalMultiplier;
    return cell.tempK * damageMultiplier * elementalMultiplier;
  }

  private idx(ix: number, iy: number, iz: number): number {
    return ix + this.nx * (iy + this.ny * iz);
  }

  /**
   * Injects a catalyst cloud, wind vortex, or thermal source into spherical radius (m)
   */
  public injectCatalyst(center: Vec3, radiusM: number, payload: Partial<VoxelCell>): void {
    const rCells = Math.ceil(radiusM / this.cellSize);
    const c = this.worldToGrid(center);
    if (!c) return;

    for (let dz = -rCells; dz <= rCells; dz++) {
      for (let dy = -rCells; dy <= rCells; dy++) {
        for (let dx = -rCells; dx <= rCells; dx++) {
          const ix = c.ix + dx;
          const iy = c.iy + dy;
          const iz = c.iz + dz;
          if (ix < 0 || ix >= this.nx || iy < 0 || iy >= this.ny || iz < 0 || iz >= this.nz) continue;

          const distM = Math.hypot(dx, dy, dz) * this.cellSize;
          if (distM > radiusM) continue;

          const falloff = 1.0 - (distM / Math.max(0.001, radiusM)) * 0.35;
          const cell = this.cells[this.idx(ix, iy, iz)];

          if (payload.tempK !== undefined) {
            cell.tempK = payload.tempK < this.ambientTempK
              ? Math.min(cell.tempK, payload.tempK)
              : Math.max(cell.tempK, payload.tempK * falloff);
          }
          if (payload.fuelConc !== undefined) cell.fuelConc += payload.fuelConc * falloff;
          if (payload.poisonConc !== undefined) cell.poisonConc += payload.poisonConc * falloff;
          if (payload.ionConc !== undefined) cell.ionConc += payload.ionConc * falloff;
          if (payload.metalConc !== undefined) cell.metalConc += payload.metalConc * falloff;
          if (payload.density !== undefined) cell.density = payload.density;
          if (payload.windVel !== undefined) cell.windVel = { ...payload.windVel };
          if (payload.deltaP !== undefined) cell.deltaP = payload.deltaP;
          if (payload.polarity !== undefined) cell.polarity = payload.polarity;
          if (payload.opacity !== undefined) cell.opacity = Math.min(1.0, Math.max(cell.opacity, payload.opacity * falloff));
          if (payload.ttl !== undefined) cell.ttl = Math.max(cell.ttl, payload.ttl);
        }
      }
    }
  }

  /**
   * Frame update called from 60fps loop; executes deterministic 0.1s fluid steps
   */
  public update(dt: number, elapsedTime: number): BlastEvent[] {
    this.accumulator += dt;
    while (this.accumulator >= this.tickRate) {
      this.stepFluid(elapsedTime);
      this.accumulator -= this.tickRate;
    }

    const ready: BlastEvent[] = [];
    this.pendingEvents = this.pendingEvents.filter((ev) => {
      if (elapsedTime >= ev.triggerTime) {
        ready.push(ev);
        return false;
      }
      return true;
    });
    return ready;
  }

  private stepFluid(elapsedTime: number): void {
    for (let i = 0; i < this.triggerCooldownS.length; i++) {
      this.triggerCooldownS[i] = Math.max(0, this.triggerCooldownS[i] - this.tickRate);
    }
    for (let i = 0; i < this.scratchCells.length; i++) {
      this.scratchCells[i] = this.createAmbientCell();
    }

    for (let iz = 0; iz < this.nz; iz++) {
      for (let iy = 0; iy < this.ny; iy++) {
        for (let ix = 0; ix < this.nx; ix++) {
          const i = this.idx(ix, iy, iz);
          const cell = this.cells[i];
          if (cell.ttl <= 0 && Math.abs(cell.tempK - this.ambientTempK) <= 1.0) continue;

          // 1. Buoyancy & Sinking Physics
          let vy = cell.windVel.y;
          if (cell.density > 1.25) {
            vy = -1.8; // Heavy poison sinks into -3.6m basement
          } else if (cell.tempK >= 340) {
            const worldY = this.origin.y + iy * this.cellSize;
            vy = worldY < 40.0 ? 18.0 : 0.0; // Buoyant plume rises up to +40m Sniper altitude
          }

          // 2. Semi-Lagrangian Advection along windVel (0.1s tick)
          const targetX = Math.min(this.nx - 1, Math.max(0, Math.round(ix + (cell.windVel.x * this.tickRate) / this.cellSize)));
          const targetY = Math.min(this.ny - 1, Math.max(0, Math.round(iy + (vy * this.tickRate) / this.cellSize)));
          const targetZ = Math.min(this.nz - 1, Math.max(0, Math.round(iz + (cell.windVel.z * this.tickRate) / this.cellSize)));

          const dst = this.scratchCells[this.idx(targetX, targetY, targetZ)];
          const decay = 0.96;

          dst.tempK = this.ambientTempK + (cell.tempK - this.ambientTempK) * 0.92;
          dst.fuelConc += cell.fuelConc * decay;
          dst.poisonConc += cell.poisonConc * decay;
          dst.ionConc += cell.ionConc * decay;
          dst.metalConc += cell.metalConc * decay;
          dst.density = cell.density;
          dst.windVel = { x: cell.windVel.x * 0.9, y: vy * 0.9, z: cell.windVel.z * 0.9 };
          dst.deltaP = cell.deltaP * 0.9;
          dst.polarity = cell.polarity;
          dst.opacity = Math.min(1.0, Math.max(dst.opacity, cell.opacity * decay));
          dst.ttl = Math.max(dst.ttl, cell.ttl - this.tickRate);

          // 3. Coupled Multi-Beat Trigger Graph
          const dstIndex = this.idx(targetX, targetY, targetZ);
          if (dst.tempK > 850 && dst.fuelConc > 0.5 && this.triggerCooldownS[dstIndex] <= 0) {
            const worldPos: Vec3 = {
              x: this.origin.x + (targetX + 0.5) * this.cellSize,
              y: this.origin.y + (targetY + 0.5) * this.cellSize,
              z: this.origin.z + (targetZ + 0.5) * this.cellSize,
            };
            const derivedTempK = this.deriveChainTemperature(dst);
            const chainScale = this.deriveChainScale();
            this.visualShellActive = this.isVisualShellActive(derivedTempK);
            const overlappingEvent = this.pendingEvents.some((event) =>
              Math.hypot(event.position.x - worldPos.x, event.position.y - worldPos.y, event.position.z - worldPos.z) < 7.0
            );
            if (!overlappingEvent) {
              this.pendingEvents.push({
              type: 'OVERPRESSURE_IMPLOSION',
              position: worldPos,
              radiusM: this.chainRadius(this.chainStep),
              forceN: derivedTempK * 1.3 * chainScale.impulseMult,
              deltaPKPa: 45,
              tempK: derivedTempK,
              chainStep: this.chainStep,
              damageMult: chainScale.damageMult,
              impulseMult: chainScale.impulseMult,
              triggerTime: elapsedTime + 0.08,
              });
              this.triggerCooldownS[dstIndex] = 0.1;
            }
            dst.fuelConc = 0;
            dst.tempK = derivedTempK;
          }
        }
      }
    }

    const temp = this.cells;
    this.cells = this.scratchCells;
    this.scratchCells = temp;
  }

  /**
   * Real-Time Raycast Occlusion for AI (Overwatch Sniper 2.2s Laser Lock)
   */
  public isRayOccludedByVapor(start: Vec3, end: Vec3, opacityThreshold = 0.45): boolean {
    const dx = end.x - start.x;
    const dy = end.y - start.y;
    const dz = end.z - start.z;
    const dist = Math.hypot(dx, dy, dz);
    if (dist < 0.001) return false;

    const steps = Math.max(1, Math.ceil(dist / (this.cellSize * 0.5)));
    for (let s = 0; s <= steps; s++) {
      const t = s / steps;
      const samplePos: Vec3 = {
        x: start.x + dx * t,
        y: start.y + dy * t,
        z: start.z + dz * t,
      };
      const g = this.worldToGrid(samplePos);
      if (!g) continue;
      const cell = this.cells[this.idx(g.ix, g.iy, g.iz)];
      if (cell.opacity > opacityThreshold) {
        return true;
      }
    }
    return false;
  }

  /**
   * Samples voxel cell at target position to drive blackbody_stoich.glsl & telemetry_hud.glsl
   */
  public sampleShaderUniforms(pos: Vec3): { tempK: number; phi: number; deltaP: number } {
    const g = this.worldToGrid(pos);
    if (!g) {
      return { tempK: this.ambientTempK, phi: 1.0, deltaP: 0 };
    }
    const cell = this.cells[this.idx(g.ix, g.iy, g.iz)];
    const phi = cell.fuelConc > 0.05 ? Math.min(2.0, 0.8 + cell.fuelConc * 0.8) : 1.0;
    return {
      tempK: cell.tempK,
      phi,
      deltaP: cell.deltaP,
    };
  }
}
