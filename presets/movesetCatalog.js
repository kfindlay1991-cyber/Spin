export const MOVESET_TUNING = Object.freeze({
  approximationLevel: 4,
  status: 'prototype',
  note: 'Particle radius, speed multipliers, and recoil are playtest tuning, not canonical physics. Null MP or damage means TBD.'
});

export const MOVESET_CATALOG = Object.freeze([
  { id: 'DRAFT_STEER', tier: 1, name: 'Draft-Steer', description: 'Green vapor guides around walls.', damage: 1, mp: 1.0, spin: 'CCW', colors: ['#78d65b', '#a8cf79'], spiralRadiusM: 0.18, speedMultiplier: 0.72, recoil: 0.0 },
  { id: 'GALE_SLING', tier: 1, name: 'Gale-Sling', description: 'High-speed air projectile.', damage: 3, mp: 1.5, spin: 'CCW', colors: ['#8cecff', '#e9fbff'], spiralRadiusM: 0.08, speedMultiplier: 1.65, recoil: 0.15 },
  { id: 'TOXIN_FUNNEL', tier: 2, name: 'Toxin Funnel', description: 'Compressed green cone bypasses armor.', damage: 5, mp: 2.0, spin: 'CC', colors: ['#6bd347', '#c4e65b'], spiralRadiusM: 0.12, speedMultiplier: 1.08, recoil: 0.2 },
  { id: 'AEROSOL_FLASH', tier: 2, name: 'Aerosol Flash', description: 'Wide orange/cyan vortex flash burst.', damage: 6, mp: 2.5, spin: 'CCW+CC', colors: ['#ff9b37', '#32d9ef'], spiralRadiusM: 0.82, speedMultiplier: 1.0, recoil: 0.45 },
  { id: 'SHRAPNEL_GALE', tier: 3, name: 'Shrapnel Gale', description: 'Pressurized tube blasts metallic sparks and shrapnel.', damage: 7.5, mp: 3.0, spin: 'CCW+CCW', colors: ['#d7e0e5', '#ffb34e'], spiralRadiusM: 0.24, speedMultiplier: 1.85, recoil: 0.9 },
  { id: 'VACUUM_IMPLOSION', tier: 3, name: 'Vacuum Implosion', description: 'Inward green dome snuffs flames and air.', damage: 8.5, mp: 3.5, spin: 'CC+CC', colors: ['#70c95c', '#c1df79'], spiralRadiusM: 1.1, speedMultiplier: 1.22, recoil: 0.35 },
  { id: 'THERMOBARIC_VORTEX', tier: 4, name: 'Thermobaric Vortex', description: 'Massive swirling hypergolic overpressure.', damage: 9.5, mp: 4.5, spin: 'CCW+CC', colors: ['#ff742f', '#ffd166'], spiralRadiusM: 1.45, speedMultiplier: 1.35, recoil: 1.35 },
  { id: 'DUST_FIRE_LANCE', tier: 4, name: 'Dust-Fire Lance', description: 'Narrow venturi blinding jet with high recoil.', damage: 10, mp: 6.0, spin: 'CC+CCW', colors: ['#ffc247', '#fff4cf'], spiralRadiusM: 0.05, speedMultiplier: 2.1, recoil: 2.0 },
  { id: 'SMOTHER_AND_SLIP', tier: 'signature', name: 'Smother and Slip', description: 'Conduit-trimmed stealth cloud; close-range green-grey quartz and soil centrifugal blind.', damage: null, mp: 1.5, spin: null, colors: ['#777b67', '#a2a18a'], spiralRadiusM: 0.68, speedMultiplier: 0.6, recoil: 0.0, outwardFlameEmission: false, range: 'close' },
  { id: 'SPELL_CAPTURE_CLEAVE', tier: 'signature', name: 'Spell Capture Cleave', description: 'Captures volatile overcharge into a green wind-spin seed, then releases a wide blue-flame concussive arc.', damage: null, mp: null, spin: null, colors: ['#66c86a', '#41a9ff'], spiralRadiusM: 1.35, speedMultiplier: 1.25, recoil: 1.1, requiresOvercharge: true },
  { id: 'GALVANIC_STAFF_COAT', tier: 'signature', name: 'Galvanic Staff Coat', description: 'Copper-rot acid/oil gel coats the staff tip for three swings; shield impacts emit orange fire and cyan/violet arcs that corrode armor.', damage: null, mp: null, spin: null, colors: ['#ff8b38', '#38dcf2', '#b58cff'], spiralRadiusM: 0.3, speedMultiplier: 1.0, recoil: 0.55, durationSeconds: 15, swings: 3 }
]);

export function getMovesetMove(id) {
  return MOVESET_CATALOG.find((move) => move.id === id) || null;
}
