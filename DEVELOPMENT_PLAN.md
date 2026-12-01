# Development plan

**First release goal.** A new player opens the hub on a phone, understands which alley the patrol is watching, uses or saves a Wind-Spin feint, and escapes or gets caught. They can explain the outcome and start another run without coaching. [Game design](GAME_DESIGN.md)

## Starting point

The hub launches the 3D Studio and Sector 01 simulator. Clear either exit in the courtyard demo and its badge changes to *Open Exit*. The simulation keeps running. It keeps its own copy of the map and advances time by a fixed amount per rendered frame. The new encounter can use the level JSON and give the player a way to leave and finish the run. [Hub manifest](simulations/manifest.json) · [Courtyard simulator](simulations/sector_01_courtyard_3d.html) · [Level source](levels/sector_01_courtyard.json)

The Python engine evaluates action sequences against rules such as MP budget and terrain. Its suite and the generated-target check are the baseline for every milestone. Godot has an add-on sandbox and Unreal has an import kit. Both continue to consume their existing exports while browser work proceeds. [Validator](simulation/pragmatist_engine.py) · [Tests](tests/test_engine.py) · [CI](.github/workflows/ci.yml)

## 1. First pull request — make an exit playable in a headless test

**Deliverable.** A deterministic route from a fresh courtyard to an open alley and an explicit escape. This can ship before deciding patrol timing or power formulas.

- [ ] Create `tests/courtyard_game.test.mjs` and `engine/courtyard-game.mjs`. Use Node's built-in test runner and plain ES modules that the static browser page can also import. Load the real level JSON in the test and pass it as `rules.level`.
- [ ] Implement `createGame(rules)` and `tick(state, commands, dtSeconds, rules)`. Start both exits from the map, allow work on one alley at a time, and keep each run's progress independent. Handle clear, withdraw, leave, pause, resume, and reset commands.
- [ ] Prove both opening times, attempted departure from a blocked alley, abandoned work, pause during clearance, and reset after a win. Run identical input twice and compare states. Check that the input level is identical before and after each run.
- [ ] Add a `test:game` script for `node --test tests/courtyard_game.test.mjs`. Run it in `npm run check` and in `.github/workflows/ci.yml` alongside the existing Python and sync checks when this module lands.

This acceptance case uses the proposed API and the actual map.

```js
const exit = rules.level.exits.find(entry => entry.id === 'alley_left')
const initial = createGame(rules)
const cleared = tick(initial, [{ type: 'clear', exitId: exit.id }], exit.clear_time_s, rules)
assert.equal(cleared.exits[exit.id].open, true)
assert.equal(cleared.status, 'playing')
const escaped = tick(cleared, [{ type: 'leave', exitId: exit.id }], 0, rules)
assert.equal(escaped.status, 'won')
assert.equal(escaped.reason, 'escaped')
```

## 2. Give the player a reason to choose an alley

**Depends on milestone 1.** The game designer sets opening MP and patrol timing. Engine work can use labeled test fixtures until those values are ready. [Open decisions](GAME_DESIGN.md#decisions-still-due)

- [ ] Add the encounter settings in `config/courtyard_escape.json`. Reference the existing action by `C1_WIND` and load its cost and polarity from the catalogue. Keep the opening reserve distinct from the disciplined and overload caps. [Action catalogue](entities/weapons_catalysts.json) · [Progression gates](config/progression_gates.json)
- [ ] Add patrol warnings, a visible change of attention after an accepted feint, and capture to the headless engine. Settle each tick in the outcome order specified in the design. After editing canonical data, run the sync script, inspect the diff, and check the outputs it owns.
- [ ] Add deterministic winning runs through each exit and a losing run where the player stays at a watched alley. Include a feint that changes which route is viable, an unaffordable command, and a capture on the same tick as departure. Confirm a single MP charge for an accepted command, a reason of `caught` on capture, and a clean reset after loss.

**Playtest build criterion.** With a single encounter configuration, the shorter route is a good choice in one patrol state and the longer route is a good choice in another. The test inputs that demonstrate both become repeatable examples for the UI.

## 3. Make the encounter playable from the hub

**Depends on milestones 1 and 2.** Add `simulations/courtyard_escape/index.html` and a page-specific module alongside it. Register the new page in `simulations/manifest.json` once a complete run works through its controls.

- [ ] Add the encounter settings and action catalogue paths to the public file list in `scripts/public_site.py` when the page starts fetching them. Load the rules relative to the page or module so a GitHub Pages project subpath works. Pass them to the engine. Drive ticks from elapsed simulation time and discard paused or hidden-tab time on return.
- [ ] Provide touch and keyboard actions for clearing, withdrawing, using Spin, and leaving. Show the watched alley, warning, seconds remaining, and MP in text. Put pause and restart apart, show a won/lost overlay with the reason, and make the debug panel dismissible.
- [ ] On a phone-sized viewport, play a win and a loss using touch events. Pause mid-warning, background and resume the page, and reset. Check that timers, patrol, mana, and objective state match the headless examples.
- [ ] With live JSON, launch all three pages through the hub. With the manifest unavailable, launch the studio from its existing HTML card. With constants unavailable, read the fallback metrics. With required encounter data unavailable, show a retry action and verify it starts a fresh run after recovery.

## 4. Playtest and decide the next release

**Depends on milestone 3.** Give the game designer and a first-time player the Pages build on a physical phone. Record the browser, which alley each chose, when they spent MP, and what they thought caused the result. Try the other alley and retry after a loss. Watch for warnings obscured by a thumb, hard-to-read values, or accidental restarts.

- [ ] Check that each player can identify the objective and the outcome on screen. Have them explain when the longer route is worth taking. Use their answers to tune the encounter settings and rerun the same headless cases.
- [ ] Record the tested build, device, and any remaining playability issues. Once the release goal above is met, choose the next increment based on the playtest. A second encounter can reuse the same state module. The Act 01 patrol encounter and later acts supply content candidates. [Storyboard](config/storyboard_acts_m0_m60.json)

### Power and progression follow-up

Schedule this work when an encounter needs sustained power and the policy is defined. Extend the headless engine with a pure `engine/power.mjs` behind `rules.power`. Define generation, demand, storage, distribution order, source and consumer failures, overload, blackout, and recharge independently. Keep the power diagnostics available from the game state. [Power design decisions](GAME_DESIGN.md#decisions-still-due)

Test initial reserve, zero generation with full demand, depletion, recharge, and pause/resume/reset. Exercise MP exactly at the disciplined cap and overload ceiling and above the ceiling under the chosen overflow policy. Exercise individual failures and a same-tick blackout and escape. The expected values and boundaries must come from the approved policy. Use phone playtest results to decide when a second level, party progression, or a native port is worth developing.
