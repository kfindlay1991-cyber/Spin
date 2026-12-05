# The Pragmatist 3D

*The Pragmatist* follows a survivor who gets by on observation and limited magic. This repository brings that world into a game. Today you can explore Sector 01 and experiment with Spin in two browser simulators. The first planned game is a mobile courtyard escape in which you read a patrol, spend mana on a Wind-Spin feint, and clear an alley before you are caught.

## Run the prototypes

From the repository root, run the following command with Python 3. CI uses Python 3.11.

```sh
python3 scripts/public_site.py
```

In **Sector 01**, try the *Exits & States* tab to see how the two alleys open. In **3D Studio**, switch between arenas or use the synthesizer to generate an action sequence. The studio loads Three.js from a CDN and needs WebGL. [Open the local hub](http://127.0.0.1:8000/)

If you have npm, `npm run dev` starts the same server. Both commands use the Python standard library. The preview reads public files as you edit them. For a phone on the same Wi-Fi, add `--bind <computer-LAN-IP>` to the Python command and open that address on port 8000 on the phone. Stop the server with Ctrl+C. The Pages deployment also provides a shareable phone link. [Phone guide](CONTRIBUTING_PHONE_GUIDE.md)

## Develop the game

The first pull request will implement exit clearance and departure in `engine/courtyard-game.mjs`, with deterministic tests in `tests/courtyard_game.test.mjs`. The browser page belongs in `simulations/courtyard_escape/` once the encounter works headlessly. [Game design](GAME_DESIGN.md) · [Development plan](DEVELOPMENT_PLAN.md)

Run the same checks as CI before a pull request. With npm, run `npm run check`. With Python alone, run both commands below.

```sh
python3 scripts/sync_all_targets.py --check
python3 -m unittest discover -s tests -v
```

After changing canonical JSON, run `python3 scripts/sync_all_targets.py`, inspect the generated diff, then rerun the checks. The sync script lists the Godot files it copies and the Unreal tables it generates. [Sync script](scripts/sync_all_targets.py) · [Repository rules](AGENTS.md)

## Where work belongs

| Working on | Location |
| --- | --- |
| Browser hub and demos | `index.html` launches the pages under `simulations/`. Register a playable page in the [simulator manifest](simulations/manifest.json). |
| Rules and maps | `config/` owns engine constants, Spin, and progression. `entities/` owns actors and actions. `levels/` owns topology and exits. [Courtyard map](levels/sector_01_courtyard.json) |
| Simulation research | `simulation/` contains the Python action validator and TypeScript experiments. `shaders/` contains the display shaders. [Validator](simulation/pragmatist_engine.py) |
| Story and art | `lore/` holds the source manuscript. `lore_book.html` is the interactive reader. `assets/source/plates/` holds full-resolution art, `assets/images/` and `assets/videos/` hold display media, and `prompts/` holds VFX authoring settings. [Art guide](assets/images/README.md) |
| Native imports | `godot_addon/` contains the Godot project and add-on. `unreal_engine/` contains the plugin kit and generated DataTables. [Godot setup](godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md) · [Unreal setup](unreal_engine/README_UE5_IMPORT.md) |
| Checks and publishing | `tests/` checks the rules, exports, and public build. `.github/workflows/` runs CI and deploys Pages. Local preview and Pages use the same selection of public resources. Add a newly fetched data file to the [public site script](scripts/public_site.py). |

## Repository Structure

```
Spin/
├── config/                 # Canonical JSON constants (world, spin, progression, loadouts)
├── entities/               # Actor kinematics & weapons/catalysts
├── levels/                 # Level topology & exit definitions
├── engine/                 # Headless game engine modules (ES modules)
├── simulations/            # Browser simulator pages
│   ├── studio/             # Core 3D Studio
│   ├── courtyard_escape/   # Sector 01 playable encounter
│   └── labs/               # Physics lab prototypes
├── shaders/                # GLSL/WGSL display shaders
├── assets/                 # Images, source plates, videos
├── lore/                   # Compound lore bible (Markdown)
├── scripts/                # Build/sync/deploy utilities
├── tests/                  # Deterministic unit & integration tests
├── godot_addon/            # Godot 4 plugin & data
├── unreal_engine/          # UE5 plugin & DataTable CSVs
└── node_modules/           # Three.js & dependencies (generated)
```
