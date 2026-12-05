# THE PRAGMATIST 3D ENGINE — Unified Repository, Godot 4 Add-on & UE5 Plugin

A single-source-of-truth physics parameter repository, interactive 3D browser studio, **Godot 4** add-on (Android & Desktop), **Unreal Engine 5** plugin kit, and **GitHub Pages** mobile testing hub for **The Pragmatist 3D**.

## Directory Structure
- `index.html` — Mobile-first [GitHub Pages](https://pages.github.com/) launcher and live JSON parameter inspector.
- `config/` — Canonical SI engine constants (`1.0 m = 100.0 UE5 cm`), 7-state Spin Polarity Matrix (`0-Spin` through `CC+CCW`), and progression/acoustic gates (`14.5 MP` disciplined cap, `108/118/135 dB` terrain caps).
- `entities/` — Canonical 9-archetype kinematics (`kinematics.json`) and weapons/catalysts/combos (`weapons_catalysts.json`).
- `godot_addon/` — Ready-to-open [Godot 4](https://godotengine.org/download/android/) project (`project.godot`) and drop-in [`addons/pragmatist_3d/`](godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md) plugin (`plugin.cfg`, `PragmatistCore` autoload, `PragmatistSpinVortex3D`, `PragmatistVoxelGrid3D`, and native `blackbody_stoich.gdshader`).
- `unreal_engine/` — UE 5.4+ plugin descriptor (`Plugins/Pragmatist3D/Pragmatist3D.uplugin`), C++ `FTableRowBase` headers (`PragmatistTypes.h`), cm-scaled DataTable CSVs (`DT_*.csv`), and `M_BlackbodyStoich_HLSL.hlsl`.
- `simulation/` — Python validation/permutation engine (`pragmatist_engine.py`) and TypeScript modules (`combat_controller.ts`, `voxel_fluid_grid.ts`, `qgp_endgame_routine.ts`).
- `simulations/` — Interactive 3D web simulators (`pragmatist_3d_studio.html`) plus `manifest.json` for adding more `.html` sims.
- `shaders/` — WebGL2/GLSL 300 es shaders (`blackbody_stoich.glsl`, `blackbody_stoich.vert`, `telemetry_hud.glsl`).
- `prompts/` — VFX pipeline configuration (`vfx_pipeline_config.json`).
- `scripts/sync_all_targets.py` — Syncs canonical JSONs into Godot 4 `addons/pragmatist_3d/data/` and UE5 `DT_*.csv`.
- `tests/test_engine.py` — Automated unit, sync, Godot, Unreal, shader, and GitHub Pages consistency tests.
- `.github/workflows/` — Automated GitHub Pages deployment (`pages.yml`) and CI test runner (`ci.yml`).

## Quick Start
```bash
# 1. Sync canonical JSONs to Godot 4 and Unreal Engine 5 targets
python3 scripts/sync_all_targets.py

# 2. Run the full consistency & physics test suite
python3 -m unittest discover -s tests -v
```

See `CONTRIBUTING_PHONE_GUIDE.md` for uploading extra files from your phone, `godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md` for Godot 4 Android/Desktop setup, and `unreal_engine/README_UE5_IMPORT.md` for UE5 import.
