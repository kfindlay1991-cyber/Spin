# AGENTS.md — Repository Working Rules

## Scope

These rules apply to automated coding agents and human-assisted AI workflows working on this repository.

When instructions conflict:

1. `config/*.json` wins for canonical numeric engine values.
2. `lore/00_compound_lore_bible.md` wins for established lore.
3. `GAME_DESIGN.md` wins for implementation architecture and incomplete TODO decisions.
4. An unverified response or prompt must not override these files.

## Primary Goal

Make small, testable changes that preserve the existing repository hub and simulation behavior. Prefer isolated new modules and opt-in integration over rewrites.

## Required Before Editing

Before modifying code, inspect:

- `index.html`
- `simulations/manifest.json`
- `GAME_DESIGN.md`
- relevant files in `config/`
- the exact simulator page being changed

For a gameplay change, locate or create a pure state module before editing DOM or rendering code.

## Absolute Do-Not-Break Rules

- Never delete or rewrite the existing hub when adding a simulator.
- Preserve existing fallback HTML for cards and metrics.
- Do not remove existing JSON fetches or live JSON hydration behavior.
- Do not use inline invented formulas to replace canonical JSON values.
- Do not make the DOM the source of truth for simulation state.
- Do not store changing game state in `world_constants.json` or `spin_polarity_matrix.json`.
- Do not silently change canonical MP, acoustic, gravity, unit-scale, or progression values.
- Do not interpret every glow or magical visual as a real temperature or physical reaction.
- Do not mix dangerous real-world weapons or chemistry instructions into implementation comments or generated UI.
- Do not delete existing files to “clean up” an implementation.
- Do not remove a working fallback just because live data is available.
- Do not commit untested or unvalidated generated code as complete.

## Canonical Values

Treat these as repository facts until explicitly revised:

- Disciplined MP: `14.5`
- Overload ceiling: `16.0`
- Unit scale: `1.0 m = 100 cm`
- Acoustic limits: Courtyard `135 dB`, Corridor `118 dB`, Basement `108 dB`
- Standard gravity: `9.80665 m/s²`
- Reference air density: `1.204 kg/m³`
- Reference atmospheric pressure: `101325 Pa`
- Reference temperature: `293.15 K`

If a task requires a different value, add the requested value in one place, update the relevant design/configuration, and document the change. Never silently overwrite existing constants.

## Architecture

Use this dependency direction:

```text
Configuration JSON
        ↓
Headless engine/state module
        ↓
UI adapter/render functions
        ↓
DOM or 3D scene
```

The engine must not:

- inspect the DOM
- create UI elements
- depend on browser globals
- know which HTML page hosts it
- infer physical values from visual styles

The UI must not:

- calculate core power or win/lose rules
- mutate canonical configuration
- become the authoritative store for damage, MP, timers, or objective state

## Recommended Module Shapes

For browser JavaScript, favor:

- `engine/*.js` for pure state and rules
- `engine/*.test.js` or a compatible existing test location for tests
- `simulations/<name>/` for page-specific UI integration
- JSON for tunable static values

Use an explicit state object with fields named for meaning:

```js
{
  mp,
  maxMp,
  overloadCeilingMp,
  somaDebt,
  psycheDebt,
  lifeMonthsRemaining,
  elapsedSeconds,
  status,
  winCondition,
  loseConditions
}
```

## Tick and Game Loop Rules

- Use a single game-tick entry point.
- Keep fixed game math in a pure function where practical.
- Apply loss checks in a documented priority order.
- Apply win checks after loss checks unless a task explicitly defines otherwise.
- Never allow the UI to decide the outcome and then leave engine state inconsistent.
- Pause must freeze simulation updates, not merely stop animation.
- Reset must return to a known initial state.
- Add no timer-dependent behavior to module initialization without tests.

## Power System Rules

Until power formulas are supplied, mark exact behavior as `TBD` rather than inventing it.

Required implementation separation:

- generation
- demand
- reserve/storage
- distribution priority
- source failure
- consumer failure
- overload
- blackout/depletion
- recharge

Do not derive state from button text or CSS colors. Expose a debug snapshot that includes power generation, demand, reserve, tick, and status.

## Physics Rules

Each new mechanic should include:

- required inputs
- units
- governing equation or approximation
- calculated output
- environmental dependencies
- constraints
- visual representation
- approximation level
- validation notes

Use the levels in `SPIN laws partial and not.txt`:

- Level 1: direct physical equation
- Level 2: simplified physical model
- Level 3: empirical/tuned model
- Level 4: artistic or fictional effect

Do not present fictional power or stylized bloom as real temperature, pressure, or damage evidence.

## Win/Lose Rules

Create explicit named predicates instead of scattered `if` statements:

```js
const result = evaluateGameState(state);
```

Every result should be one of:

- `playing`
- `won`
- `lost`
- `paused`

Define the reason for won/lost outcomes, such as:

- objective complete
- MP blackout
- party incapacitated
- timer expired

Do not use an outcome transition to repair invalid state silently. Emit or expose the invalid state for debugging.

## UI Integration

Before editing `index.html`:

- keep the manifest card renderer intact
- keep the metric hydration structure intact
- keep network-failure fallback behavior intact
- prefer adding a separate simulator entry or dedicated page

For a mobile UI:

- support touch targets
- avoid hover-only controls
- place pause/reset where it cannot be accidentally activated
- keep reading values text-readable
- provide a won/lost overlay
- keep the debug panel optional or dismissible

Do not replace existing fallback cards with an empty state. If a manifest load fails, the existing page content should remain usable.

## JSON and Synchronization

When changing canonical JSON:

1. edit the relevant JSON source
2. run `python3 scripts/sync_all_targets.py`
3. inspect generated diffs
4. verify the hub and relevant simulator

Do not edit generated engine copies by hand if the repository sync script owns them.

## Testing and Validation

Before claiming completion, test at least:

- initial state
- no generation and full demand
- reserve depletion
- MP at disciplined cap
- MP at overload ceiling
- MP above overload ceiling if overflow is allowed
- pause/resume/reset
- win trigger
- lose trigger
- simultaneous win/lose trigger precedence
- JSON unavailable
- manifest unavailable
- mobile viewport with touch controls
- existing simulator still launches

Add small deterministic tests rather than browser-only visual tests where possible.

## Commits and Branches

For major work:

1. create or use a focused branch
2. preserve a buildable commit after each isolated phase
3. avoid mixing engine, UI, and lore changes in one commit
4. review diffs before committing
5. never remove existing work to make a diff appear smaller

Recommended commit sequence:

- headless engine and tests
- power/game-state integration
- mobile HUD
- enemy and objective content
- polish and tuning

## Handling Unclear Requirements

If a formula, threshold, or gameplay value is not in repository files:

- do not guess
- mark it `TBD` in `GAME_DESIGN.md` or JSON comments/fields if supported
- implement it behind a named configuration boundary
- ask only when the value is required to continue

A safe placeholder must be visually and functionally separate from a canonical value.

## Response Format for AI-Assisted Coding

Before editing, summarize:

- files intended to change
- existing behavior being preserved
- new state or formula introduced
- validation performed

Avoid wholesale rewrites. Prefer patch-sized changes with clear diffs.
