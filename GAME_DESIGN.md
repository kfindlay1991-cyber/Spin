# The Pragmatist 3D game design

## The first playable encounter

You are the scavenger in Ken's *The Pragmatist*. You have enough magic to distract a Vanguard patrol. Can you read where it will look next and get out of Sector 01? The setting, protagonist, and early courtyard encounter come from the lore and Act 01. The escape described here is a proposed encounter for the mobile browser game. [Compound lore bible](lore/00_compound_lore_bible.md) · [Act 01 storyboard](config/storyboard_acts_m0_m60.json)

1. **Observe.** Start in the courtyard. See both blocked alleys, the work each takes, and which alley the patrol is about to check. The left exit takes 8 seconds to clear and the right takes 12. The map gives both the same exposure zones. Watching the patrol should give the player a reason to take the longer route. [Sector 01 map](levels/sector_01_courtyard.json)
2. **Commit.** Tap an alley to start clearing it. Work continues while you watch the patrol. Backing away or switching alleys abandons unfinished work. Once open, an exit stays open for the rest of the run.
3. **Use Spin.** Spend mana on a Wind-Spin feint to draw the patrol's attention away, or keep the mana and wait for an opening. A visible warning gives you a chance to act before the patrol checks an alley. Its check catches a player who is still at the watched alley.
4. **Escape or retry.** Tap *Leave* at an open exit to win. Being caught ends the run with the reason on screen. Pause freezes the encounter, including clearance and patrol warnings. Restart restores the opening position, mana, patrol, and both blocked exits.

The first build needs one arena, one patrol, and one Spin action. The studio and courtyard simulator already serve as places to experiment. The playable encounter gets its own entry on the hub. Campaign progression, party combat, and native ports can follow a phone playtest.

## Rules and their sources

| Rule | How the game uses it |
| --- | --- |
| Map and exits | Read `zones`, `exits[].is_open`, and `exits[].clear_time_s` from the level. Runtime clearance belongs to the current run. [Courtyard map](levels/sector_01_courtyard.json) |
| Mana (MP) | The disciplined cap is 14.5 MP and the overload ceiling is 16.0 MP. The rookie loadout describes a 10.0 MP pool and variable waste in prose. Selecting a starting reserve and applying waste are encounter decisions. [Progression gates](config/progression_gates.json) · [Rookie loadout LD_M0_3](config/loadouts_m0_m18.json) |
| Wind-Spin | `C1_WIND` supplies the 1.25 MP cost and `CCW+CC` polarity. The distraction is a fictional game effect. Its duration and the patrol's response are playtest parameters. [Action catalogue](entities/weapons_catalysts.json) · [Spin polarity matrix](config/spin_polarity_matrix.json) |
| Terrain | Courtyard, corridor, and basement acoustic limits are 135, 118, and 108 dB. Use the zone's limit for any future acoustic check. This encounter communicates patrol attention through a visible cue that also works with sound muted. [World constants](config/world_constants.json) · [Zone data](levels/sector_01_courtyard.json) |

For numeric engine values, `config/*.json` has precedence. For example, the engine JSON contains `gravity_m_s2 = 9.81` and `ambient_temp_k = 293.0`. The repository rules list reference values of 9.80665 m/s² and 293.15 K, plus 101325 Pa for reference pressure. The world constants have no atmospheric reference-pressure field. Reconcile the intended precision and pressure source with Ken when a mechanic needs them. [World constants](config/world_constants.json) · [Repository rules](AGENTS.md)

## Runtime contract

The browser adapter loads JSON and passes plain data into a headless JavaScript module. The module exposes `createGame(rules)` for a fresh run and `tick(state, commands, dtSeconds, rules)` for updates. The adapter sends player commands and renders the returned state. Node tests can drive the same module with simulated seconds.

| Owner | Responsibility |
| --- | --- |
| Configuration | Static level geometry, exit times, move costs, MP caps, and encounter tuning. The proposed `config/courtyard_escape.json` owns only encounter-specific settings. |
| Headless engine | Current alley, exit progress, MP, patrol state, tick count, elapsed simulation seconds, status, and outcome reason. Two runs created from the same rules have independent state. |
| Browser adapter | Load the rules, collect touch and keyboard input, and advance the engine in fixed simulation steps. Discard time spent paused or in a background tab. Show a retry action if required game data fails to load. |
| View | Draw the scene, name the watched alley, show MP and clearance progress as text, and present pause, restart, and the outcome. A glow is a visual cue. |

`evaluateGameState(state)` resolves each active tick after input and simulation updates. Check capture first (`lost / caught`), then MP blackout if its rule is enabled (`lost / mp_blackout`), then a successful departure (`won / escaped`). Otherwise the run is `playing`. A paused run reports `paused` and retains its full state. A terminal result persists until restart. Invalid input or state should be visible in diagnostics.

### Mechanics to validate

| Mechanic and approximation | Inputs, rule, and observable result | Validation |
| --- | --- | --- |
| Clearing debris, Level 3 (tuned) | Add elapsed simulation seconds to the active alley's work while the player clears it. Open the alley when work reaches its configured duration. Show seconds remaining and an open indicator. | Test just before and at each exit's duration, switching alleys, and pausing partway through. An open alley still requires a departure command. |
| Wind feint, Level 4 (fictional) | An accepted Wind-Spin command spends its catalogue cost once. Patrol state and the targeted alley determine the response. Display a distraction cue and the next patrol warning. | Replay the same commands and patrol schedule. Compare the MP balance and watched alley. Changing the cue's color produces the same outcome. |

The physics levels above use the definitions in the repository rules. The referenced `SPIN laws partial and not.txt` is absent from this checkout. [Physics rules](AGENTS.md#physics-rules)

## Decisions still due

| Decision for Ken and the first playtest | What can proceed |
| --- | --- |
| **Patrol timing — TBD.** Supply a starting route, warning interval, and distraction duration that make both exits viable. | Build and test the patrol with clearly labeled fixture timings. Put chosen encounter values in the encounter configuration. |
| **Opening MP — TBD.** Confirm the rookie's available reserve and whether the loadout's waste applies to this action. | Test spending against an explicit fixture balance. Add a numeric source for the chosen starting reserve before wiring the live encounter. |
| **Power and blackout — TBD.** Define how MP relates to reserve, what happens at depletion or overflow, and how recharge works. | Keep capture as a playable loss. A later power module reads an explicit `rules.power` policy for generation, demand, reserve/storage, distribution priority, source failure, consumer failure, overload, blackout/depletion, and recharge. Its debug snapshot exposes generation, demand, reserve, tick, and status. |

The [development plan](DEVELOPMENT_PLAN.md) assigns these decisions to the milestones that use them.
