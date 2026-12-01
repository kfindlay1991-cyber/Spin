# The Pragmatist 3D

*The Pragmatist* follows a survivor who gets by on observation and limited magic. This repository brings that world into a game. Today you can explore Sector 01 and experiment with Spin in two browser simulators. The first planned game is a mobile courtyard escape in which you read a patrol, spend mana on a Wind-Spin feint, and clear an alley before you are caught.

## Run the prototypes

From the repository root, run the following command with Python 3. CI uses Python 3.11.

```sh
python3 -m http.server --bind 127.0.0.1
```

In **Sector 01**, try the *Exits & States* tab to see how the two alleys open. In **3D Studio**, switch between arenas or use the synthesizer to generate an action sequence. The studio loads Three.js from a CDN and needs WebGL. [Open the local hub](http://127.0.0.1:8000/)

If you have npm, `npm run dev` starts the same server. Both routes use the Python standard library with no package installation. For a phone on the same Wi-Fi, substitute the computer's LAN address for `127.0.0.1` in the Python command and open that address on port 8000 on the phone. Stop the server with Ctrl+C. The Pages deployment also provides a shareable phone link. [Phone guide](CONTRIBUTING_PHONE_GUIDE.md)

## Develop the game

Read the [game design](GAME_DESIGN.md) for the first encounter and its open rules. The [development plan](DEVELOPMENT_PLAN.md) lists the first pull request, milestone dependencies, and the phone playtest that defines a playable build.

Run the same checks as CI before a pull request. With npm, run `npm run check`. With Python alone, run both commands below.

```sh
python3 scripts/sync_all_targets.py --check
python3 -m unittest discover -s tests -v
```

After changing canonical JSON, run `python3 scripts/sync_all_targets.py`, inspect the generated diff, then rerun the checks. The sync script lists the Godot files it copies and the Unreal tables it generates. [Sync script](scripts/sync_all_targets.py) · [Repository rules](AGENTS.md)

## Directory Structure

- `index.html` — Mobile-first [GitHub Pages](https://pages.github.com/) launcher and live JSON parameter inspector.
- `config/` — Canonical SI engine constants (`1.0 m = 100.0 UE5 cm`), 7-state Spin Polarity Matrix (`0-Spin` through `CC+CCW`), and progression/acoustic gates (`14.5 MP` disciplined cap, `108/118/135 dB` terrain caps).
- `entities/` — Canonical 9-archetype kinematics (`kinematics.json`) and weapons/catalysts/combos (`weapons_catalysts.json`).
- `godot_addon/` — Ready-to-open [Godot 4](https://godotengine.org/download/android/) project (`project.godot`) and drop-in [`addons/pragmatist_3d/`](godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md) plugin (`plugin.cfg`, `PragmatistCore` autoload, `PragmatistSpinVortex3D`, `PragmatistVoxelGrid3D`, and native `blackbody_stoich.gdshader`).
- `unreal_engine/` — UE 5.4+ plugin descriptor (`Plugins/Pragmatist3D/Pragmatist3D.uplugin`), C++ `FTableRowBase` headers (`PragmatistTypes.h`), cm-scaled DataTable CSVs (`DT_*.csv`), and `M_BlackbodyStoich_HLSL.hlsl`.
- `simulation/` — Python validation/permutation engine (`pragmatist_engine.py`) and TypeScript modules (`combat_controller.ts`, `voxel_fluid_grid.ts`, `qgp_endgame_routine.ts`).
- `simulations/` — The 3D Studio and Sector 01 Courtyard browser demos, listed in `manifest.json`.
- `levels/` — Map data, including the courtyard's zones, connections, and blocked exits.
- `lore/` — Ken's source material for the setting and characters.
- `shaders/` — WebGL2/GLSL 300 es shaders (`blackbody_stoich.glsl`, `blackbody_stoich.vert`, `telemetry_hud.glsl`).
- `prompts/` — VFX pipeline configuration (`vfx_pipeline_config.json`).
- `scripts/sync_all_targets.py` — Copies its listed JSON sources into Godot 4 `addons/pragmatist_3d/data/` and generates UE5 `DT_*.csv`.
- `tests/test_engine.py` — Automated unit, sync, Godot, Unreal, shader, and GitHub Pages consistency tests.
- `.github/workflows/` — Automated GitHub Pages deployment (`pages.yml`) and CI test runner (`ci.yml`).

For phone contributions and native imports, see the [phone guide](CONTRIBUTING_PHONE_GUIDE.md), [Godot setup](godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md), and [Unreal setup](unreal_engine/README_UE5_IMPORT.md).
