# Production Roadmap — The Pragmatist 3D

## Phase 0 — Vertical slice (included)
- Third-person controller and touch UI.
- Prototype arena, player, four enemy archetypes.
- Weapon switching, wind/ember actions, spin selection, mana and combo HUD.
- Measured movement and source data constants.

## Phase 1 — Combat fidelity
- Replace simple enemy movement with distinct AI state machines:
  - Flank Gunner: 4.8 / 6.4 m/s, 78 kg, 1.90 m jump.
  - Dragoon/Jumper: 4.5 / 6.0 m/s, 105 kg, launch thrust 2,850 N, air-kick pulse 1,600 N.
  - Aerial Arch-Mage: 4.0 / 5.2 m/s, 66 kg, 12 m/s² hover damping, 4.2 m/s lateral glide.
  - Stationary Mage: anchored, 110 HP rune barrier.
  - Overwatch Sniper: balcony perch at +4.4 m; 2.2 s laser acquisition, 56 damage, 1,900 N slug.
- Add target lock, guard, stagger, status effects, and interrupt windows.
- Convert source forces to mass-aware impulses using a documented time-step model.

## Phase 2 — Element and reaction graph
- Implement carriers: oil, mist, vapor, cologne, abrasives.
- Implement environmental state fields: temperature, pressure, density, conductivity, visibility, buoyancy.
- Build reaction graph triggers for fire, wind, lightning, poison, cryo, and shell effects.
- Keep source-defined gates: shell behavior beyond Blue Flame space; no practical gravity/strong-force field application in early progression.

## Phase 3 — Character / roster / story progression
- Preserve Primary Bard pivot and vocal/acoustic conduction (Boo, Cheer, Whistle).
- Keep the 12 active + 3 part-time roster structure.
- Implement Book 1–6 chronology, M18 crash and 5–6 week recovery/recruitment window, M23.5 cap lift, Book 4 Chemist, and M60 finale.
- Preserve character limitations and unlock conditions; do not grant late-game powers early.

## Phase 4 — Content production
- Rigged character models, animation, VFX, audio, music, environment art.
- Multi-stage boss encounters and campaign mission scripting.
- Save/load, accessibility, controller remapping, localization.

## Phase 5 — Mobile optimization and release
- Device profiling, scalable shadows and effects, memory budgets.
- Touch layout customization, haptics, pause/settings screens.
- Android signing, crash analytics, QA, store assets, privacy and compliance review.

## Canon guardrails from the supplied Master Codex
- Main job: Primary Bard, not Secondary/Third.
- Starter mana pool ~10 MP with slow linear growth.
- Early outward emission baseline 0 m; avoid granting later elixir range prematurely.
- 85% suppression lock after M17–18 managed with pain pills, not cured.
- Shell rule: beyond Blue Flame / gravity / strong nuclear-force concepts must appear/act as a Shell; early conceptual familiarity does not mean practical field control.
- Pre-M23.5 five-cap; post-M23.5 eight-field limit.
- 12 active + 3 part-time roster slots; no hard mages outside White/Red; no summoners.
- Specialists: Engineer end Book 3 after calibration; Chemist Book 4; Physicist later.
