export type ProjectileElement =
  | 'wind'
  | 'fire'
  | 'water'
  | 'metal'
  | 'ion'
  | 'neutral'
  | 'blue_flame'
  | 'heated_metal'
  | 'plasma'
  | 'mist'
  | string;

export interface ProjectileFusionLaw {
  elements: [ProjectileElement, ProjectileElement];
  result_element: ProjectileElement;
  scaling: 'additive' | 'multiplicative';
  temperature_offset_k?: number;
  temperature_factor?: number;
  force_factor?: number;
}

export interface ElementProjectile {
  id: string;
  element: ProjectileElement;
  position: { x: number; y: number; z: number };
  velocity: { x: number; y: number; z: number };
  radiusM: number;
  temperatureK: number;
  forceN: number;
  ttlS: number;
  colorHex: string;
}

export interface ProjectileExtinguishLaw {
  elements: [ProjectileElement, ProjectileElement];
  destroy_below_ratio: number;
  survive_at_ratio: number;
  survivor_output_multiplier: number;
}

export interface ProjectileLawRegistry {
  projectile_fusions: ProjectileFusionLaw[];
  projectile_extinguish: ProjectileExtinguishLaw[];
}

export interface FusionResult {
  fused: boolean;
  projectile?: ElementProjectile;
  extinguished: boolean;
  survivors?: ElementProjectile[];
  outcome: 'pass_through' | 'fused' | 'extinguished_both' | 'survivor';
}

export class ProjectileCollisionSystem {
  constructor(private readonly laws: ProjectileLawRegistry) {}

  resolvePairs(projectiles: ElementProjectile[]): ElementProjectile[] {
    const remaining = projectiles.map((projectile) => ({ ...projectile }));

    for (let firstIndex = 0; firstIndex < remaining.length; firstIndex++) {
      const first = remaining[firstIndex];
      for (let secondIndex = firstIndex + 1; secondIndex < remaining.length; secondIndex++) {
        const second = remaining[secondIndex];
        const result = resolveProjectileOverlap(
          first,
          second,
          this.laws,
          `${first.id}+${second.id}`
        );
        if (result.outcome === 'extinguished_both') {
          remaining.splice(secondIndex, 1);
          remaining.splice(firstIndex, 1);
          firstIndex = -1;
          break;
        }
        if (result.outcome === 'survivor' && result.survivors) {
          remaining.splice(secondIndex, 1);
          remaining[firstIndex] = result.survivors[0];
          secondIndex = firstIndex;
          continue;
        }
        if (!result.fused || !result.projectile) continue;

        remaining[firstIndex] = result.projectile;
        remaining.splice(secondIndex, 1);
        secondIndex = firstIndex;
      }
    }

    return remaining;
  }
}

export function getTemperatureColor(temperatureK: number): string {
  if (temperatureK < 2200) {
    return temperatureK >= 1550 ? '#FDE047' : '#F97316';
  }
  if (temperatureK <= 4500) return '#F8FAFC';
  return temperatureK >= 8000 ? '#C084FC' : '#38BDF8';
}

export function getProjectileFusionLaw(
  firstElement: ProjectileElement,
  secondElement: ProjectileElement,
  laws: ProjectileFusionLaw[]
): ProjectileFusionLaw | null {
  for (const law of laws) {
    const [a, b] = law.elements;
    if ((firstElement === a && secondElement === b) ||
        (firstElement === b && secondElement === a)) {
      return law;
    }
  }
  return null;
}

export function resolveProjectileOverlap(
  first: ElementProjectile,
  second: ElementProjectile,
  laws: ProjectileLawRegistry,
  mergedId: string
): FusionResult {
  const distance = Math.hypot(
    first.position.x - second.position.x,
    first.position.y - second.position.y,
    first.position.z - second.position.z
  );
  if (distance > first.radiusM + second.radiusM) {
    return { fused: false, extinguished: false, outcome: 'pass_through' };
  }

  for (const extinguishLaw of laws.projectile_extinguish ?? []) {
    const [a, b] = extinguishLaw.elements;
    const matches = (first.element === a && second.element === b) ||
      (first.element === b && second.element === a);
    if (!matches) continue;

    const weaker = Math.min(first.forceN, second.forceN);
    const stronger = Math.max(first.forceN, second.forceN);
    const ratio = weaker > 0 ? stronger / weaker : (stronger > 0 ? Infinity : 1);

    if (ratio < extinguishLaw.destroy_below_ratio) {
      return { fused: false, extinguished: true, outcome: 'extinguished_both' };
    }
    if (ratio >= extinguishLaw.survive_at_ratio) {
      const survivor = stronger === first.forceN ? first : second;
      return {
        fused: false,
        extinguished: true,
        outcome: 'survivor',
        survivors: [{
          ...survivor,
          forceN: survivor.forceN * extinguishLaw.survivor_output_multiplier,
        }],
      };
    }
    return { fused: false, extinguished: false, outcome: 'pass_through' };
  }

  const law = getProjectileFusionLaw(first.element, second.element, laws.projectile_fusions);
  if (!law) return { fused: false, extinguished: false, outcome: 'pass_through' };

  const offset = law.temperature_offset_k ?? 0;
  const factor = law.temperature_factor ?? 1;
  let temperatureK: number;
  if (law.scaling === 'multiplicative') {
    temperatureK = Math.sqrt(first.temperatureK * second.temperatureK) * factor + offset;
  } else {
    temperatureK = first.temperatureK + second.temperatureK + offset;
  }

  const forceFactor = law.force_factor ?? 1;
  const position = {
    x: (first.position.x + second.position.x) * 0.5,
    y: (first.position.y + second.position.y) * 0.5,
    z: (first.position.z + second.position.z) * 0.5,
  };
  const velocity = {
    x: (first.velocity.x + second.velocity.x) * 0.5,
    y: (first.velocity.y + second.velocity.y) * 0.5,
    z: (first.velocity.z + second.velocity.z) * 0.5,
  };

  return {
    fused: true,
    extinguished: false,
    outcome: 'fused',
    projectile: {
      id: mergedId,
      element: law.result_element,
      position,
      velocity,
      radiusM: Math.max(first.radiusM, second.radiusM),
      temperatureK,
      forceN: (first.forceN + second.forceN) * forceFactor,
      ttlS: Math.max(first.ttlS, second.ttlS),
      colorHex: getTemperatureColor(temperatureK),
    },
  };
}
