const CATALYSTS = ['quartzDust', 'ironFilings', 'oilMist', 'copperDust'];
const REGULATION_LEVEL = 16;
const REGULATED_COST_MULTIPLIER = 0.4;
const CATALYST_SPARK_MP = 3;

export const POWER_RULES = Object.freeze({
  formalSpellCostMp: [25, 100],
  catalystSparkMp: CATALYST_SPARK_MP,
  regulatedCostMultiplier: REGULATED_COST_MULTIPLIER,
  regulationLevel: REGULATION_LEVEL,
  approximationLevel: 4,
  meterNote: 'Sternum burnout is an abstract strain meter; gain is configurable.'
});

export function createPowerState({
  mp = 0,
  sternumBurnout = 0,
  characterLevel = 1,
  inventory = {}
} = {}) {
  if (!Number.isFinite(mp) || mp < 0) throw new RangeError('mp must be non-negative.');
  if (!Number.isFinite(sternumBurnout) || sternumBurnout < 0) {
    throw new RangeError('sternumBurnout must be non-negative.');
  }
  if (!Number.isInteger(characterLevel) || characterLevel < 1) {
    throw new RangeError('characterLevel must be an integer of at least 1.');
  }
  const cleanInventory = Object.fromEntries(CATALYSTS.map((name) => {
    const quantity = inventory[name] ?? 0;
    if (!Number.isInteger(quantity) || quantity < 0) {
      throw new RangeError(`${name} quantity must be a non-negative integer.`);
    }
    return [name, quantity];
  }));
  return { mp, sternumBurnout, characterLevel, inventory: cleanInventory, lastMode: 'STANDARD' };
}

function regulateCost(state, baseCost) {
  const cost = state.characterLevel >= REGULATION_LEVEL
    ? baseCost * REGULATED_COST_MULTIPLIER
    : baseCost;
  return Number(cost.toFixed(2));
}

function spendMp(state, cost) {
  if (state.mp < cost) return { ok: false, reason: 'insufficient_mp', state };
  return { ok: true, state: { ...state, mp: Number((state.mp - cost).toFixed(2)) } };
}

export function getPowerPreview(state, { kind = 'formal', costMp = 50, burnoutGain = 1 } = {}) {
  if (kind !== 'formal' && kind !== 'catalyst') throw new RangeError('Unknown power action.');
  if (kind === 'formal' && (!Number.isFinite(costMp) || costMp < 25 || costMp > 100)) {
    throw new RangeError('Formal spell cost must be between 25 and 100 MP.');
  }
  if (!Number.isFinite(burnoutGain) || burnoutGain < 0) {
    throw new RangeError('burnoutGain must be non-negative.');
  }
  const cost = regulateCost(state, kind === 'catalyst' ? CATALYST_SPARK_MP : costMp);
  const strain = kind === 'formal' && state.characterLevel < REGULATION_LEVEL ? burnoutGain : 0;
  return {
    costMp: cost,
    burnoutGain: strain,
    mpAfter: state.mp >= cost ? Number((state.mp - cost).toFixed(2)) : null,
    sufficientMp: state.mp >= cost
  };
}

export function castFormalSpell(state, costMp, { burnoutGain = 1 } = {}) {
  if (!Number.isFinite(costMp) || costMp < 25 || costMp > 100) {
    throw new RangeError('Formal spell cost must be between 25 and 100 MP.');
  }
  if (!Number.isFinite(burnoutGain) || burnoutGain < 0) {
    throw new RangeError('burnoutGain must be non-negative.');
  }
  const cost = regulateCost(state, costMp);
  const spent = spendMp(state, cost);
  if (!spent.ok) return spent;
  const regulated = state.characterLevel >= REGULATION_LEVEL;
  return {
    ok: true,
    costMp: cost,
    state: {
      ...spent.state,
      sternumBurnout: regulated ? state.sternumBurnout : state.sternumBurnout + burnoutGain,
      lastMode: 'FORMAL'
    }
  };
}

export function useCatalystMove(state, catalysts) {
  if (!Array.isArray(catalysts) || catalysts.length === 0) {
    throw new TypeError('Provide at least one catalyst for a move.');
  }
  if (catalysts.some((name) => !CATALYSTS.includes(name))) {
    throw new RangeError('Unknown catalyst.');
  }
  const inventory = { ...state.inventory };
  for (const name of catalysts) {
    if (inventory[name] < 1) return { ok: false, reason: `missing_${name}`, state };
    inventory[name] -= 1;
  }
  const cost = regulateCost(state, CATALYST_SPARK_MP);
  const spent = spendMp(state, cost);
  if (!spent.ok) return spent;
  const blueFlame = state.characterLevel >= REGULATION_LEVEL && catalysts.includes('oilMist');
  return {
    ok: true,
    costMp: cost,
    mode: blueFlame ? 'BLUE_FLAME' : 'CATALYST',
    state: { ...spent.state, inventory, lastMode: blueFlame ? 'BLUE_FLAME' : 'CATALYST' }
  };
}

export function setCharacterLevel(state, characterLevel) {
  if (!Number.isInteger(characterLevel) || characterLevel < 1) {
    throw new RangeError('characterLevel must be an integer of at least 1.');
  }
  return { ...state, characterLevel };
}

export function getPowerSnapshot(state) {
  return {
    mp: state.mp,
    sternumBurnout: state.sternumBurnout,
    characterLevel: state.characterLevel,
    regulated: state.characterLevel >= REGULATION_LEVEL,
    blueFlameUnlocked: state.characterLevel >= REGULATION_LEVEL && state.inventory.oilMist > 0,
    inventory: { ...state.inventory },
    lastMode: state.lastMode
  };
}

export function getMovesetMovePreview(state, move) {
  if (!move || typeof move !== 'object') throw new TypeError('Provide a moveset move.');
  if (move.mp === null) return { costMp: null, mpAfter: null, sufficientMp: false };
  if (!Number.isFinite(move.mp) || move.mp < 0) throw new RangeError('Move MP cost must be non-negative.');
  const costMp = regulateCost(state, move.mp);
  return { costMp, mpAfter: state.mp >= costMp ? Number((state.mp - costMp).toFixed(2)) : null, sufficientMp: state.mp >= costMp };
}

export function castMovesetMove(state, move) {
  const preview = getMovesetMovePreview(state, move);
  if (preview.costMp === null) return { ok: false, reason: 'move_cost_tbd', state };
  const spent = spendMp(state, preview.costMp);
  if (!spent.ok) return spent;
  return { ok: true, costMp: preview.costMp, state: { ...spent.state, lastMode: `MOVE_${move.id}` } };
}