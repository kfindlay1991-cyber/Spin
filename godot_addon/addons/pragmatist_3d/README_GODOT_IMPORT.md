# Godot 4 Plugin Guide (Android & Desktop)

This folder is a self-contained **Godot 4.3+** add-on (`res://addons/pragmatist_3d/`) synced directly from the repository's canonical SI JSON files (`1.0 Godot unit = 1.0 meter`).

## Option A — Open Directly in the Godot 4 Android Editor
1. Install the official [Godot Engine 4 Android Editor](https://godotengine.org/download/android/) (and optionally [GABE](https://godotengine.org/article/gabe-stable-release/) for exporting Android APKs on-device).
2. Extract or clone this repo on your Android device and import `godot_addon/project.godot`.
3. `PragmatistCore` is already enabled as an Autoload singleton—add `PragmatistSpinVortex3D` or `PragmatistVoxelGrid3D` nodes to any 3D scene.

## Option B — Add to an Existing Godot 4 Project
1. Copy `godot_addon/addons/pragmatist_3d/` into your project's `res://addons/pragmatist_3d/` directory.
2. Go to **Project → Project Settings → Plugins** and enable **The Pragmatist 3D**.
3. Use `PragmatistCore.evaluate_sequence(...)`, `PragmatistCore.get_spin_polarity(...)`, or attach `blackbody_stoich.gdshader` to a `ShaderMaterial`.

## Keeping Parameters Synced
Never edit files inside `addons/pragmatist_3d/data/` directly. Edit the canonical JSON files in `config/` or `entities/` and run:
```bash
python3 scripts/sync_all_targets.py
```
