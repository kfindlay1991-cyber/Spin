# Pragmatist 3D Codebase Context

Generated from the current workspace for use as a project brief and source reference. The code blocks below preserve each listed file verbatim.

## 1. File Tree & Architecture

```text
Spin/
|-- index.html                         GitHub Pages launcher
|-- config/                            Canonical engine laws and progression
|-- entities/                          Kinematics and action definitions
|-- simulation/                        Python and TypeScript simulation logic
|-- simulations/                       Browser-based renderers and manifest
|-- godot_addon/                       Godot 4 project, addon, nodes, shaders, data mirrors
|-- unreal_engine/                     UE plugin and generated DataTables
|-- shaders/                           Shared GLSL/HLSL shader sources
|-- tests/                             Python consistency/regression suite
|-- scripts/                           Sync and codex generation tools
|-- assets/                            Images and videos used by browser experiences
|-- lore/                              Narrative canon
|-- prompts/                           VFX pipeline configuration
```

### Entry Points and Data Flow

- `index.html` is the project launcher; `simulations/manifest.json` catalogs browser simulations. The primary interactive experience is `simulations/pragmatist_3d_studio.html`; the sector sandbox is `simulations/sector_01_courtyard_3d.html`.
- `simulation/combat_controller.ts` advances combo state, calls `VoxelFluidGrid`, applies triggered blast damage, tracks AI occlusion, and prepares shader uniforms.
- `simulation/voxel_fluid_grid.ts` owns the 1.5 m voxel field, catalyst injection, advection, temperature/element triggers, and deferred blast events. `simulation/projectile_collision.ts` handles overlap, fusion, and extinguish outcomes. `simulation/qgp_endgame_routine.ts` models the four-phase team QGP sequence.
- `simulation/pragmatist_engine.py` loads canonical JSON, validates sequences, synthesizes permutations, evaluates AI counter-states, and exports UE5 CSV tables.
- `config/` and `entities/` are canonical data sources. `scripts/sync_all_targets.py` mirrors canonical JSON into Godot data and generates UE5 tables.
- Godot entry surface: `godot_addon/project.godot` loads the addon; `PragmatistCore` loads configs and exposes lookups, while voxel/vortex/projectile nodes implement engine behavior.
- The browser studio renders with Three.js/WebGL and shader files under `shaders/`; Godot uses a `.gdshader` counterpart. Python tests check JSON validity, parity, engine structures, shader thresholds, and media presence.

### Core Interfaces and Constants

- Units: 1 engine unit = 1 m; UE5 conversion = 100 cm/m. Voxel size = 1.5 m, fluid tick = 0.1 s, ambient = 293 K, ambient air density = 1.204 kg/m³.
- Terrain acoustic maxima: courtyard 135 dB, corridor 118 dB, basement 108 dB; collapse threshold = 165 dB. Combo window = 8 s. Agent spacing is 0.35 s recommended, with violation below 0.25 s and +55 dB.
- Progression: disciplined MP 14.5, overload ceiling 16.0, configured maximum chain length 7, and `solo_qgp_allowed: false`. Chain entries define damage, impulse, and AoE multipliers. Beyond-table scaling is extrapolated without a multiplier cap; progression length is independently validated.
- `VoxelCell`: temperature, fuel/poison/ion/metal concentrations, density, wind velocity, pressure differential, spin polarity, opacity, and TTL. `BlastEvent`: type, position, radius, force, pressure, temperature, chain step, multipliers, and trigger time.
- `CombatEntity`: identity, HP, position, armor temperature, heat timer, brittle state, optional sniper lock progress. `ElementProjectile`: element, position/velocity, radius, temperature, force, TTL, and color. Fusion/extinguish rules are data-driven in `config/laws.json`.
- Buoyancy physics threshold = 340 K; vapor-column visual threshold = 650 K; heavy density threshold = 1.25 kg/m³; 2200 K shell state is visual only. Projectile color bands: below 2200 K orange/yellow, 2200–4500 K white, above 4500 K blue/violet.

## 2. Complete Source Code

### README.md

`````markdown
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
`````

### package.json

`````json
{
  "name": "pragmatist-3d-engine",
  "version": "1.1.0",
  "description": "Unified physics parameter repository, interactive 3D simulators, Godot 4 add-on, and Unreal Engine 5 plugin for The Pragmatist 3D.",
  "private": true,
  "scripts": {
    "sync": "python3 scripts/sync_all_targets.py",
    "test": "python3 -m unittest discover -s tests -v"
  }
}
`````

### tsconfig.json

`````json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": [
    "simulation/**/*.ts"
  ]
}
`````

### index.html

`````html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>The Pragmatist 3D — Repository &amp; Simulation Hub</title>
  <style>
    :root {
      --bg: #0b1120;
      --surface: #111827;
      --surface-2: #1e293b;
      --border: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-2: #34d399;
      --warn: #f59e0b;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }
    header {
      padding: 1.5rem 1.25rem;
      background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
      border-bottom: 1px solid var(--border);
    }
    .wrap { max-width: 980px; margin: 0 auto; padding: 0 1.25rem; }
    h1 { margin: 0 0 0.35rem; font-size: 1.5rem; letter-spacing: 0.02em; }
    .subtitle { margin: 0; color: var(--muted); font-size: 0.95rem; }
    main { padding: 1.5rem 0 3rem; }
    section { margin-bottom: 1.75rem; }
    h2 {
      font-size: 1.05rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--accent);
      margin: 0 0 0.75rem;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 0.9rem;
    }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1rem 1.1rem;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    .card h3 { margin: 0; font-size: 1rem; }
    .card p { margin: 0; color: var(--muted); font-size: 0.88rem; }
    .badge {
      display: inline-block;
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.15rem 0.5rem;
      border-radius: 999px;
      background: rgba(56, 189, 248, 0.14);
      color: var(--accent);
      width: fit-content;
    }
    .btn {
      display: inline-block;
      margin-top: auto;
      padding: 0.55rem 0.9rem;
      border-radius: 8px;
      background: var(--accent);
      color: #0b1120;
      text-decoration: none;
      font-weight: 600;
      font-size: 0.88rem;
      text-align: center;
    }
    .btn.secondary {
      background: var(--surface-2);
      color: var(--text);
      border: 1px solid var(--border);
    }
    .kv {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 0.65rem;
    }
    .metric {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 0.75rem 0.9rem;
    }
    .metric .label { font-size: 0.75rem; color: var(--muted); text-transform: uppercase; }
    .metric .val { font-size: 1.1rem; font-weight: 700; color: var(--accent-2); }
    .spin-row {
      display: flex;
      align-items: center;
      gap: 0.65rem;
      padding: 0.55rem 0.75rem;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      margin-bottom: 0.45rem;
      font-size: 0.85rem;
    }
    .swatch {
      width: 14px;
      height: 14px;
      border-radius: 50%;
      flex-shrink: 0;
    }
    code {
      background: var(--surface-2);
      padding: 0.1rem 0.35rem;
      border-radius: 4px;
      font-size: 0.84em;
    }
    footer {
      border-top: 1px solid var(--border);
      padding: 1.25rem;
      text-align: center;
      color: var(--muted);
      font-size: 0.82rem;
    }
  </style>
</head>
<body>
<div style="margin:16px 0;padding:14px 18px;background:#0f172a;border:1px solid #38bdf8;border-radius:10px;"><a href="interactive_codex.html" style="color:#38bdf8;font-weight:bold;text-decoration:none;font-size:16px;">⚡ Launch Interactive 3D Lore Codex (340 Nodes • 15,750 Permutations • M0–M60 Storyboard) →</a></div>
  <header>
    <div class="wrap">
      <h1>THE PRAGMATIST 3D — Simulation &amp; Plugin Hub</h1>
      <p class="subtitle">Unified SI Physics Repository &middot; Mobile GitHub Pages &middot; Godot 4 Add-on &middot; Unreal Engine 5 Plugin</p>
    </div>
  </header>

  <main class="wrap">

    <section>
      <h2>Compound Lore Book (Reader View)</h2>
      <div class="grid">
        <div class="card">
          <span class="badge">Illustrated Canon</span>
          <h3>The Pragmatist 3D — Compound Lore Book</h3>
          <p>Read all organized world-building rules, magic systems, character debts, and Sector 01 visual plates in a clean, book-style layout.</p>
          <a class="btn" href="lore_book.html">Read Lore Book</a>
        </div>
      </div>
    </section>
    <section>
      <h2>Interactive 3D Simulators</h2>
      <div id="sim-grid" class="grid">
        <div class="card">
          <span class="badge">Core 3D Studio</span>
          <h3>The Pragmatist 3D Studio</h3>
          <p>Interactive 3D viewport with spin polarity vortices, voxel fluid grid, acoustic caps, and tactical chain testing.</p>
          <a class="btn" href="simulations/pragmatist_3d_studio.html">Launch 3D Studio</a>
        </div>
      </div>
    </section>

    <section>
      <h2>Canonical Engine Standards (Live JSON)</h2>
      <div id="constants-grid" class="kv">
        <div class="metric"><div class="label">Unit Scale</div><div class="val">1.0 m = 100 cm</div></div>
        <div class="metric"><div class="label">Voxel Grid</div><div class="val">1.5 m&sup3; / 0.1 s</div></div>
        <div class="metric"><div class="label">MP Cap</div><div class="val">14.5 / 16.0 MP</div></div>
        <div class="metric"><div class="label">Acoustic Caps</div><div class="val">108 / 118 / 135 dB</div></div>
      </div>
    </section>

    <section>
      <h2>Spin Polarity Matrix</h2>
      <div id="spin-list">
        <p style="color: var(--muted); font-size: 0.88rem;">Loading canonical spin polarities from <code>config/spin_polarity_matrix.json</code>...</p>
      </div>
    </section>

    <section>
      <h2>Engine Plugins &amp; Raw Data</h2>
      <div class="grid">
        <div class="card">
          <span class="badge">Godot 4 (Android &amp; Desktop)</span>
          <h3><code>godot_addon/addons/pragmatist_3d/</code></h3>
          <p>Drop-in GDScript plugin with <code>PragmatistCore</code> autoload, <code>PragmatistSpinVortex3D</code>, <code>PragmatistVoxelGrid3D</code>, and native Blackbody shader.</p>
          <a class="btn secondary" href="godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md">Godot Setup Guide</a>
        </div>
        <div class="card">
          <span class="badge">Unreal Engine 5 (UE 5.4+)</span>
          <h3><code>unreal_engine/Plugins/Pragmatist3D/</code></h3>
          <p>UE5 plugin descriptor, C++ <code>FTableRowBase</code> structs, cm-scaled DataTable CSVs, and HLSL Blackbody Custom Node.</p>
          <a class="btn secondary" href="unreal_engine/README_UE5_IMPORT.md">Unreal Setup Guide</a>
        </div>
        <div class="card">
          <span class="badge">Canonical JSON</span>
          <h3><code>config/</code> &amp; <code>entities/</code></h3>
          <p>Single source of truth synced to Godot and Unreal via <code>scripts/sync_all_targets.py</code>.</p>
          <a class="btn secondary" href="config/world_constants.json">Inspect world_constants.json</a>
        </div>
      </div>
    </section>
  </main>

  <footer>
    Hosted on GitHub Pages &middot; Run <code>python3 scripts/sync_all_targets.py</code> after editing any JSON file in <code>config/</code> or <code>entities/</code>.
  </footer>

  <script>
    async function hydrate() {
      try {
        const [manifestRes, constRes, spinRes, gatesRes] = await Promise.all([
          fetch("simulations/manifest.json"),
          fetch("config/world_constants.json"),
          fetch("config/spin_polarity_matrix.json"),
          fetch("config/progression_gates.json")
        ]);

        if (manifestRes.ok) {
          const manifest = await manifestRes.json();
          const grid = document.getElementById("sim-grid");
          if (manifest.simulators && manifest.simulators.length) {
            grid.innerHTML = manifest.simulators.map(s => `
              <div class="card">
                <span class="badge">${s.category || "Simulator"}</span>
                <h3>${s.title}</h3>
                <p>${s.description || ""}</p>
                <a class="btn" href="${s.file}">Launch Simulator</a>
              </div>
            `).join("");
          }
        }

        if (constRes.ok && gatesRes.ok) {
          const wc = await constRes.json();
          const pg = await gatesRes.json();
          const std = wc.engine_standards;
          const caps = std.acoustic_caps_db;
          document.getElementById("constants-grid").innerHTML = `
            <div class="metric"><div class="label">Unit Scale</div><div class="val">${std.unit_scale_m} m = ${std.ue5_cm_per_m} cm</div></div>
            <div class="metric"><div class="label">Voxel / Tick</div><div class="val">${std.voxel_size_m[0]} m&sup3; / ${std.fluid_tick_s} s</div></div>
            <div class="metric"><div class="label">Disciplined / Max MP</div><div class="val">${pg.mc_hard_caps.disciplined_max_mp} / ${pg.mc_hard_caps.overload_ceiling_mp} MP</div></div>
            <div class="metric"><div class="label">Acoustic Caps</div><div class="val">${caps.safe_subsonic_max} / ${caps.corridor_max} / ${caps.courtyard_max} dB</div></div>
          `;
        }

        if (spinRes.ok) {
          const sm = await spinRes.json();
          const list = document.getElementById("spin-list");
          list.innerHTML = Object.entries(sm.spin_polarities).map(([key, sp]) => `
            <div class="spin-row">
              <span class="swatch" style="background:${sp.hex[0]}"></span>
              <strong>${sp.name}</strong>
              <span style="color:var(--muted)">v<sub>&theta;</sub>=${sp.v_theta_m_s} m/s &middot; f<sub>K</sub>=${sp.karman_freq_hz} Hz &middot; ${sp.effect}</span>
            </div>
          `).join("");
        }
      } catch (e) {
        console.warn("Live JSON hydration requires HTTP/HTTPS (GitHub Pages or local web server):", e);
      }
    }
    hydrate();
  </script>
</body>
</html>
`````

### simulations/manifest.json

`````json
{
  "version": "1.1.0",
  "note": "Drop additional .html simulators into simulations/ and register them below so they appear automatically on the GitHub Pages mobile launcher.",
  "simulators": [
    {
      "id": "pragmatist_3d_studio",
      "title": "The Pragmatist 3D \u2014 Unified Physics, Combat & Telemetry Studio",
      "file": "simulations/pragmatist_3d_studio.html",
      "category": "Core 3D Studio",
      "mobile_ready": true,
      "description": "Interactive 3D viewport with spin polarity vortices, voxel fluid physics, acoustic telemetry, and tactical chain evaluation."
    },
    {
      "id": "sector_01_courtyard_3d",
      "title": "Sector 01: Courtyard 3D Topology & Spin Physics (Lvl 1)",
      "file": "simulations/sector_01_courtyard_3d.html",
      "category": "Level 1 3D Prototype",
      "mobile_ready": true,
      "description": "Interactive 3D upgrade of Lvl1.pdf mapped to SI elevations (+4.4m Balcony, 0.0m Courtyard, -3.6m Basement) with Magnus lift, terrain friction/bounce, and stateful trash exits."
    }
  ]
}
`````

### config/world_constants.json

`````json
{
  "project": "THE_PRAGMATIST_3D_ENGINE",
  "version": "1.0.0",
  "engine_standards": {
    "unit_scale_m": 1.0,
    "ue5_cm_per_m": 100.0,
    "voxel_size_m": [1.5, 1.5, 1.5],
    "fluid_tick_s": 0.1,
    "chain_propagation_delay_s": 0.08,
    "combo_window_s": 8.0,
    "agent_stacking_min_spacing_s": 0.35,
    "agent_stacking_violation_threshold_s": 0.25,
    "mass_unit": "kg",
    "force_unit": "N",
    "impulse_unit": "N*s",
    "pressure_unit": "Pa",
    "temp_unit": "K",
    "ambient_temp_k": 293.0,
    "ambient_temp_c": 20.0,
    "air_density_kg_m3": 1.204,
    "gravity_m_s2": 9.81,
    "sniper_laser_occlusion_opacity": 0.45,
    "acoustic_caps_db": {
      "safe_subsonic_max": 108,
      "corridor_max": 118,
      "courtyard_max": 135,
      "supersonic_collapse_threshold": 165
    }
  },
  "terrain_rules": {
    "open_courtyard": {
      "label": "Open Courtyard",
      "max_safe_db": 135,
      "allow_aerial_plumes": true,
      "allow_coanda_wrap": false,
      "ceiling_m": 45.0,
      "floor_y_m": 0.0
    },
    "corridor_corner": {
      "label": "90-Deg Corridor Corner",
      "max_safe_db": 118,
      "allow_aerial_plumes": false,
      "allow_coanda_wrap": true,
      "ceiling_m": 4.2,
      "floor_y_m": 0.0
    },
    "basement_y_neg3_6": {
      "label": "Sunken Basement (-3.6m)",
      "max_safe_db": 108,
      "allow_aerial_plumes": false,
      "allow_coanda_wrap": true,
      "ceiling_m": 3.6,
      "floor_y_m": -3.6
    }
  },
  "blackbody_shader_lut": [
    {
      "temp_min_k": 300,
      "temp_max_k": 600,
      "phi": "any",
      "state": "Smoke / Aerosol Steam",
      "hex": ["#475569", "#CBD5E1"]
    },
    {
      "temp_min_k": 900,
      "temp_max_k": 1400,
      "phi": ">1.2",
      "state": "Fuel-Rich Sooty Orange Flame",
      "hex": ["#F97316", "#FDE047"]
    },
    {
      "temp_min_k": 1700,
      "temp_max_k": 2100,
      "phi": "~1.0",
      "state": "Stoichiometric Cobalt Blue Flame",
      "hex": ["#38BDF8", "#1D4ED8"]
    },
    {
      "temp_min_k": 8000,
      "temp_max_k": 15000,
      "phi": "ionized",
      "state": "Ionized Plasma / QGP Singularity",
      "hex": ["#C084FC", "#F8FAFC"]
    }
  ]
}
`````

### config/progression_gates.json

`````json
{
  "mc_hard_caps": {
    "disciplined_max_mp": 14.5,
    "overload_ceiling_mp": 16.0,
    "trimmed_catalyst_standard_cost_mp": 3.0,
    "trimmed_efficiency_loss_max_pct": 10,
    "max_disciplined_combo_templates": 3,
    "max_chain_length": 7,
    "solo_qgp_allowed": false,
    "raw_plasma_charge_allowed": false
  },
  "chain_scaling": [
    { "step": 1, "dmg_mult": 1.12, "impulse_mult": 1.15, "aoe_bonus_m": 0.0, "tier": "Primer Setup" },
    { "step": 2, "dmg_mult": 1.24, "impulse_mult": 1.15, "aoe_bonus_m": 0.0, "tier": "Primer Setup" },
    { "step": 3, "dmg_mult": 1.36, "impulse_mult": 1.15, "aoe_bonus_m": 0.0, "tier": "Primer Setup" },
    { "step": 4, "dmg_mult": 1.60, "impulse_mult": 1.50, "aoe_bonus_m": 1.6, "tier": "Threshold Break" },
    { "step": 5, "dmg_mult": 1.92, "impulse_mult": 1.80, "aoe_bonus_m": 3.2, "tier": "Resonance Spike" },
    { "step": 6, "dmg_mult": 2.25, "impulse_mult": 2.10, "aoe_bonus_m": 4.8, "tier": "Over-Pressure Peak" },
    { "step": 7, "dmg_mult": 2.55, "impulse_mult": 2.50, "aoe_bonus_m": 6.4, "tier": "Apex Synthesis", "overload_max_mult": 4.97 }
  ],
  "iq_milestones": [
    { "iq": 115, "stage": "pre_gunner", "unlocks": ["0_mp_weapons", "basic_wind_spin"], "risks": ["corridor_backdraft", "vortex_blowout"] },
    { "iq": 118, "stage": "gunner_inflection", "unlocks": ["calibrated_saturation", "brass_snatch_conduit", "two_beat_compression"], "risks": [] },
    { "iq": 121, "stage": "workbench_additive", "unlocks": ["saltwater_fire_metal_chain"], "risks": [] },
    { "iq": 148, "stage": "engineer_chemist_tier1", "unlocks": ["tamping_ward_anvil", "rijke_pulse_jet_horn"], "risks": [] },
    { "iq": 160, "stage": "engineer_chemist_apex", "unlocks": ["stoichiometric_blue_flame_pin", "endothermic_kno3_quench", "chain_7_synthesis"], "risks": [] }
  ]
}
`````

### config/spin_polarity_matrix.json

`````json
{
  "spin_polarities": {
    "0-Spin": {
      "id": 0,
      "name": "0-Spin (Neutral)",
      "omega_rad_s": [0.0],
      "v_theta_m_s": 0.0,
      "delta_p_pa": 0,
      "karman_freq_hz": 6.0,
      "effect": "Gravity drop (-1.8 m/s heavy vapor sink)",
      "hex": ["#94A3B8"]
    },
    "CC": {
      "id": 1,
      "name": "1. CC (Inward Compression)",
      "omega_rad_s": [-18.0],
      "v_theta_m_s": 14.5,
      "delta_p_pa": -126,
      "karman_freq_hz": 14.0,
      "effect": "Inward suction (1.4m core)",
      "hex": ["#F59E0B"]
    },
    "CCW": {
      "id": 2,
      "name": "2. CCW (Outward Radial)",
      "omega_rad_s": [18.0],
      "v_theta_m_s": 14.5,
      "delta_p_pa": 126,
      "karman_freq_hz": 14.0,
      "effect": "Radial outward push (4.5-6.5m)",
      "hex": ["#34D399"]
    },
    "CC+CC": {
      "id": 3,
      "name": "3. CC + CC (Thermal Split)",
      "omega_rad_s": [-32.0, -32.0],
      "v_theta_m_s": 26.0,
      "delta_p_pa": [-407, 180],
      "karman_freq_hz": 18.0,
      "effect": "Ranque-Hilsch Thermal Split (+150C wall / -40C core)",
      "hex": ["#FB923C", "#7DD3FC"]
    },
    "CCW+CC": {
      "id": 4,
      "name": "4. CCW + CC (Stabilized Counter-Shear)",
      "omega_rad_s": [28.0, -28.0],
      "v_theta_m_s": 31.0,
      "delta_p_pa": -580,
      "karman_freq_hz": 20.0,
      "effect": "Stabilized Counter-Shear (Phi=1.0 Cobalt Blue Flame, zero backdraft)",
      "hex": ["#38BDF8", "#1D4ED8"]
    },
    "CCW+CCW": {
      "id": 5,
      "name": "5. CCW + CCW (Double Outward Expansion)",
      "omega_rad_s": [24.0, 24.0],
      "v_theta_m_s": 24.0,
      "delta_p_pa": 347,
      "karman_freq_hz": 16.0,
      "effect": "Double Outward Expansion (7.5m curtain, +6.5 m/s lift)",
      "hex": ["#4ADE80"]
    },
    "CC+CCW": {
      "id": 6,
      "name": "6. CC + CCW (Karman Flutter)",
      "omega_rad_s": [-26.0, 18.0],
      "v_theta_m_s": 22.0,
      "delta_p_pa": 240,
      "karman_freq_hz": 12.0,
      "effect": "Asymmetric Boundary Conflict (12 Hz Karman vortex flutter)",
      "hex": ["#C084FC", "#38BDF8"]
    }
  }
}
`````

### config/laws.json

`````json
{
  "physics_laws": [
    {"id": "buoyancy_physics", "formula": "density > 1.25 kg/m3 sinks below 340K; temperature >= 340K rises", "applies_to": ["type_projectile", "voxel_fluid"], "affects": ["velocity_direction", "velocity_speed"], "scaling": "multiplicative"},
    {"id": "vapor_column_visual", "formula": "render vapor column at temperature >= 650K", "applies_to": ["renderer"], "affects": ["visual_vapor_column"], "scaling": "multiplicative"},
    {"id": "visual_shell_2200", "formula": "activate visual shell at temperature > 2200K", "applies_to": ["renderer", "director"], "affects": ["visual_shell"], "scaling": "additive"},
    {"id": "agent_spacing", "formula": "safe spacing >= 0.35s; violation below 0.25s adds 55dB", "applies_to": ["projectile", "agent"], "affects": ["stacking", "acoustic_db"], "scaling": "additive"},
    {"id": "density_unified", "formula": "heavy_density > 1.25 kg/m3", "applies_to": ["voxel_fluid", "projectile"], "affects": ["sink_velocity"], "scaling": "multiplicative"},
    {"id": "polarity_counter_shear", "formula": "CCW+CC stabilizes counter-shear with negative core pressure", "applies_to": ["polarity", "projectile"], "affects": ["delta_p", "stability"], "scaling": "multiplicative"},
    {"id": "gas_density", "formula": "ambient air density 1.204 kg/m3; heavy vapor density > 1.25 kg/m3", "applies_to": ["gas", "voxel_fluid"], "affects": ["buoyancy", "advection"], "scaling": "multiplicative"},
    {"id": "thermal_blackbody", "formula": "650K steam to orange; 1550K yellow; 2200K white; 4500K blue/violet", "applies_to": ["thermal", "renderer"], "affects": ["color", "vapor_state"], "scaling": "additive"},
    {"id": "fluid_advection", "formula": "semi-Lagrangian cell advection at 0.1s tick with 1.5m voxel size", "applies_to": ["fluid", "voxel"], "affects": ["position", "ttl"], "scaling": "exponential"},
    {"id": "aerodynamic_buoyancy", "formula": "buoyant rise velocity 18.0 m/s below 40m; heavy sink velocity -1.8 m/s", "applies_to": ["aero", "fluid"], "affects": ["velocity_y"], "scaling": "multiplicative"}
  ],
  "projectile_extinguish": [
    {
      "elements": ["fire", "water"],
      "destroy_below_ratio": 1.5,
      "survive_at_ratio": 2.0,
      "survivor_output_multiplier": 0.8
    }
  ],
  "projectile_fusions": [
    {
      "elements": ["wind", "fire"],
      "result_element": "blue_flame",
      "scaling": "additive",
      "temperature_offset_k": 0,
      "temperature_factor": 1.0,
      "force_factor": 1.15
    },
    {
      "elements": ["fire", "metal"],
      "result_element": "heated_metal",
      "scaling": "additive",
      "temperature_offset_k": 250,
      "temperature_factor": 1.0,
      "force_factor": 1.10
    },
    {
      "elements": ["fire", "ion"],
      "result_element": "plasma",
      "scaling": "multiplicative",
      "temperature_offset_k": 0,
      "temperature_factor": 1.35,
      "force_factor": 1.25
    },
    {
      "elements": ["wind", "water"],
      "result_element": "mist",
      "scaling": "additive",
      "temperature_offset_k": -300,
      "temperature_factor": 1.0,
      "force_factor": 0.90
    }
  ]
}
`````

### entities/kinematics.json

`````json
{
  "entities": {
    "protagonist_mc": {
      "id": "protagonist_mc",
      "name": "Protagonist (MC)",
      "role": "CASTER_MC",
      "capsule_h_m": 1.80,
      "capsule_r_m": 0.36,
      "mass_kg": 75.0,
      "walk_m_s": 5.2,
      "sprint_m_s": 8.6,
      "accel_time_s": 0.28,
      "accel_m_s2": 30.7,
      "decel_m_s2": 42.0,
      "jump": { "peak_m": 2.50, "time_to_peak_s": 0.45, "v0_m_s": 11.1, "fall_g_mult": 1.5, "wind_jump_m": 2.1 },
      "dash": { "name": "Wind-Step", "dist_m": 6.0, "duration_s": 0.24, "speed_m_s": 25.0, "i_frames_s": 0.35, "cd_s": 0.90 }
    },
    "tank_ally": {
      "id": "tank_ally",
      "name": "Tank Ally",
      "role": "CIRCUIT_BREAKER",
      "capsule_h_m": 2.05,
      "capsule_r_m": 0.52,
      "mass_kg": 135.0,
      "walk_m_s": 3.8,
      "sprint_m_s": 5.8,
      "accel_time_s": 0.45,
      "accel_m_s2": 12.9,
      "jump": { "peak_m": 1.30, "time_to_peak_s": 0.38, "fall_g_mult": 1.7 },
      "dash": { "name": "Shield Bash", "dist_m": 3.5, "knockback_n": 2400 }
    },
    "spatial_scout_ally": {
      "id": "spatial_scout_ally",
      "name": "Spatial / Scout Ally",
      "role": "CONFINEMENT_ANCHOR",
      "capsule_h_m": 1.72,
      "capsule_r_m": 0.34,
      "mass_kg": 64.0,
      "walk_m_s": 5.6,
      "sprint_m_s": 7.8,
      "accel_time_s": 0.22,
      "accel_m_s2": 35.5,
      "jump": { "peak_m": 2.80, "time_to_peak_s": 0.48, "fall_g_mult": 1.3 },
      "dash": { "name": "Spatial Rift Peel", "dist_m": 12.0, "instant": true, "cd_s": 7.0 }
    },
    "blitz_samurai": {
      "id": "blitz_samurai",
      "name": "Blitz Samurai",
      "role": "ENEMY_ARCHETYPE",
      "capsule_h_m": 1.82,
      "capsule_r_m": 0.38,
      "mass_kg": 82.0,
      "walk_m_s": 5.4,
      "sprint_m_s": 7.9,
      "accel_time_s": 0.20,
      "accel_m_s2": 39.5,
      "crit_threshold_hits": 4,
      "jump": { "peak_m": 2.40, "time_to_peak_s": 0.42, "fall_g_mult": 1.5 },
      "dash": { "name": "Iai Flush Lunge", "dist_m": 4.8, "duration_s": 0.18, "speed_m_s": 26.7, "impact_n": 1150 }
    },
    "flank_gunner": {
      "id": "flank_gunner",
      "name": "Flank Gunner",
      "role": "ENEMY_ARCHETYPE",
      "capsule_h_m": 1.78,
      "capsule_r_m": 0.37,
      "mass_kg": 78.0,
      "walk_m_s": 4.8,
      "sprint_m_s": 6.4,
      "accel_time_s": 0.30,
      "accel_m_s2": 21.3,
      "jump": { "peak_m": 1.90, "time_to_peak_s": 0.40, "fall_g_mult": 1.5 },
      "dash": { "name": "Slide-Flank", "dist_m": 4.2, "speed_m_s": 14.0 }
    },
    "dragoon_jumper": {
      "id": "dragoon_jumper",
      "name": "Dragoon / Jumper",
      "role": "ENEMY_ARCHETYPE",
      "capsule_h_m": 1.90,
      "capsule_r_m": 0.44,
      "mass_kg": 105.0,
      "walk_m_s": 4.5,
      "sprint_m_s": 6.0,
      "launch_thrust_n": 2850,
      "aerial": {
        "hard_ceiling_s": 30.0,
        "parabolic_range_m": 18.0,
        "apex_m": 14.0,
        "vertical_lock_m": 30.0,
        "altitude_band_m": [14.0, 40.0],
        "freefall_g_mult": 1.6
      },
      "dash": { "name": "Air-Kick Pulse", "downward_impulse_n": 1600, "interval_s": 1.7, "mp_cost": [1.0, 2.0] }
    },
    "aerial_arch_mage": {
      "id": "aerial_arch_mage",
      "name": "Aerial Arch-Mage",
      "role": "ENEMY_ARCHETYPE",
      "capsule_h_m": 1.76,
      "capsule_r_m": 0.35,
      "mass_kg": 66.0,
      "walk_m_s": 4.0,
      "sprint_m_s": 5.2,
      "hover_damping_m_s2": 12.0,
      "aerial": {
        "hard_ceiling_s": 30.0,
        "altitude_m": 14.0,
        "vertical_lock_m": 30.0,
        "disrupted_freefall_g_mult": 1.2
      },
      "dash": { "name": "Glide Drift", "lateral_speed_m_s": 4.2 }
    },
    "stationary_mage": {
      "id": "stationary_mage",
      "name": "Stationary Mage",
      "role": "ENEMY_ARCHETYPE",
      "capsule_h_m": 1.78,
      "capsule_r_m": 0.38,
      "mass_kg": 70.0,
      "walk_m_s": 0.0,
      "anchored_ring_diameter_m": 5.2,
      "elevation_y_m": -3.6,
      "special": { "name": "Rune Barrier", "absorb_hp": 110 }
    },
    "overwatch_sniper": {
      "id": "overwatch_sniper",
      "name": "Overwatch Sniper",
      "role": "ENEMY_ARCHETYPE",
      "capsule_h_m": 1.75,
      "capsule_r_m": 0.35,
      "mass_kg": 68.0,
      "walk_m_s": 0.0,
      "elevation_y_m": 4.4,
      "slant_range_m": 38.0,
      "special": { "name": "Laser Lock", "lock_time_s": 2.2, "damage": 56, "impact_n": 1900 }
    }
  }
}
`````

### entities/weapons_catalysts.json

`````json
{
  "weapons_0mp": [
    {
      "id": "W1",
      "key": "W1_STAFF",
      "name": "Metal-Banded Charged Staff",
      "mp": 0.0,
      "mass_kg": 2.4,
      "range_m": [2.2, 5.2],
      "rate_per_s": 3.7,
      "cd_s": 0.27,
      "force_n": 2150,
      "base_impact_n": 1350,
      "counter_impact_n": 2200,
      "impulse_ns": 54.0,
      "db": 86,
      "spin": "0-Spin",
      "is_chemical_agent": false,
      "traits": ["deflect_2.4m", "brittle_shatter_2.5x"],
      "tags": ["melee", "brittle_shatter"]
    },
    {
      "id": "W2",
      "key": "W2_MACE",
      "name": "Smooth Blunt Iron Mace (No Spikes)",
      "mp": 0.0,
      "mass_kg": 1.9,
      "range_m": [1.6, 3.9],
      "rate_per_s": 2.85,
      "cd_s": 0.35,
      "force_n": 2150,
      "impulse_ns": 82.0,
      "db": 88,
      "spin": "0-Spin",
      "is_chemical_agent": false,
      "traits": ["zero_plate_snag", "guard_break_1.8x"],
      "tags": ["melee", "guard_break"]
    },
    {
      "id": "W3",
      "key": "W3_KNIFE",
      "name": "Throwing Knives (x5)",
      "mp": 0.0,
      "mass_kg": 0.18,
      "count": 5,
      "range_m": [19.0],
      "v0_m_s": 32.0,
      "rate_per_s": 5.25,
      "cd_s": 0.19,
      "force_n": 380,
      "impulse_ns": 5.8,
      "db": 65,
      "spin": "0-Spin",
      "is_chemical_agent": false,
      "traits": ["1_beat_interrupt", "remote_trigger"],
      "tags": ["interrupt", "trigger"]
    },
    {
      "id": "W4",
      "key": "W4_SNATCH",
      "name": "Brass Snatch Conduit",
      "mp": 0.0,
      "mass_kg": 1.5,
      "range_m": [13.5],
      "radius_m": 0.9,
      "rate_per_s": 3.33,
      "cd_s": 0.30,
      "force_n": 920,
      "impulse_ns": 28.0,
      "hijack_dp_pa": -320,
      "db": 74,
      "spin": "CC",
      "is_chemical_agent": false,
      "traits": ["flame_hijack_neg320Pa", "clean_ignition"],
      "tags": ["conduit", "hijack"]
    },
    {
      "id": "W5",
      "key": "W5_SLING",
      "name": "Alchemical Sling (Saltpeter Cold-Fog)",
      "mp": 0.0,
      "payload_mass_kg": 0.45,
      "range_m": [22.0],
      "v0_m_s": 28.0,
      "launch_angle_deg": 35,
      "rate_per_s": 3.45,
      "cd_s": 0.29,
      "force_n": 640,
      "impulse_ns": 12.6,
      "temp_k": 268,
      "db": 90,
      "spin": "CC",
      "is_chemical_agent": true,
      "traits": ["ballistic_35deg", "balcony_delivery"],
      "tags": ["endothermic", "balcony"]
    }
  ],
  "base_catalysts": [
    {
      "id": "C1",
      "key": "C1_WIND",
      "name": "Step-2 Wind-Spin Seed",
      "mp": 1.25,
      "range_m": 14.0,
      "radius_m": 1.8,
      "force_n": 680,
      "shear_kpa": 0.45,
      "temp_k": 293,
      "dur_s": 0.42,
      "db": 74,
      "spin": "CCW+CC",
      "karman_freq_hz": [16, 24],
      "is_chemical_agent": false,
      "hex": ["#38BDF8"],
      "tags": ["wind", "coanda", "karman"]
    },
    {
      "id": "C2",
      "key": "C2_SPARK",
      "name": "Ember / Quartz-Iron Friction Spark",
      "mp": 0.0,
      "range_m": 12.0,
      "v0_m_s": 28.0,
      "radius_m": 0.6,
      "force_n": 140,
      "temp_k": 1173,
      "surface_heat_delta_c": 180,
      "dur_s": 0.28,
      "db": 72,
      "spin": "0-Spin",
      "is_chemical_agent": false,
      "hex": ["#F97316", "#FDE047"],
      "tags": ["ignition", "thermal_prime"]
    },
    {
      "id": "C3",
      "key": "C3_POISON",
      "name": "Poison / Blight-Ash Vial",
      "mp": 0.0,
      "range_m": 16.0,
      "radius_m": 5.4,
      "buoyancy_vy_m_s": -1.8,
      "density_kg_m3": 1.65,
      "molarity_m": 0.85,
      "temp_k": 295,
      "dur_s": 20.0,
      "db": 72,
      "spin": "0-Spin",
      "is_chemical_agent": true,
      "hex": ["#4ADE80", "#7E22CE"],
      "tags": ["heavy_vapor", "toxin", "sinks"]
    },
    {
      "id": "C4",
      "key": "C4_OIL_MIST",
      "name": "Aerosol Oil-Mist Globe",
      "mp": 0.0,
      "range_m": 16.0,
      "radius_m": 5.0,
      "density_kg_m3": 1.24,
      "opacity": 0.72,
      "temp_k": 293,
      "dur_s": 18.0,
      "db": 70,
      "spin": "0-Spin",
      "is_chemical_agent": true,
      "hex": ["#FBBF24"],
      "tags": ["fuel_aerosol", "laser_scatter", "blind"]
    },
    {
      "id": "C5",
      "key": "C5_ION_MIST",
      "name": "Ionized Water-Mist Vial (2.0M NaCl)",
      "mp": 1.0,
      "range_m": 15.0,
      "radius_m": 5.4,
      "settle_v_m_s": -0.25,
      "molarity_m": 2.0,
      "temp_k": 288,
      "dur_s": 18.0,
      "db": 72,
      "spin": "CCW",
      "is_chemical_agent": true,
      "hex": ["#7DD3FC"],
      "tags": ["electrolyte", "conductivity"]
    },
    {
      "id": "C6",
      "key": "C6_SHAVINGS",
      "name": "Metal Shavings Pouch (Cu/Fe)",
      "mp": 0.0,
      "range_m": 12.0,
      "radius_m": 3.8,
      "force_n": 90,
      "temp_k": 293,
      "dur_s": 15.0,
      "db": 60,
      "spin": "CCW",
      "is_chemical_agent": true,
      "hex": ["#CBD5E1", "#D97706"],
      "tags": ["conductive_dust", "spark_amp"]
    },
    {
      "id": "C7",
      "key": "C7_CYLINDER",
      "name": "Staged Pressure Cylinder",
      "mp": 0.0,
      "range_m": 14.0,
      "radius_m": 0.5,
      "mass_kg": 2.2,
      "stage_s": 0.45,
      "force_n": 0,
      "temp_k": 293,
      "dur_s": 20.0,
      "db": 60,
      "spin": "0-Spin",
      "is_chemical_agent": true,
      "hex": ["#FB7185"],
      "tags": ["staged_explosive", "remote_trigger"]
    },
    {
      "id": "C8",
      "key": "C8_ANVIL",
      "name": "Tamping Ward Anvil",
      "mp": 1.0,
      "range_m": 4.2,
      "radius_m": 4.2,
      "dimensions_m": [4.2, 4.2],
      "reflection_coeff": 1.0,
      "overpressure_mult": 2.0,
      "force_n": 0,
      "temp_k": 293,
      "dur_s": 14.0,
      "db": 70,
      "spin": "0-Spin",
      "is_chemical_agent": false,
      "hex": ["#C084FC"],
      "tags": ["rigid_reflector", "mach_stem_2x"]
    },
    {
      "id": "C9",
      "key": "C9_HORN",
      "name": "120 dB Rijke Pulse-Jet Horn",
      "mp": 1.0,
      "range_m": 18.0,
      "radius_m": 5.5,
      "arc_deg": 35,
      "spl_db": 120,
      "rms_pa": 20.0,
      "force_n": 850,
      "temp_k": 620,
      "freq_hz": 220,
      "dur_s": 0.35,
      "cd_s": 0.55,
      "db": 120,
      "spin": "0-Spin",
      "is_chemical_agent": false,
      "hex": ["#C084FC", "#38BDF8"],
      "tags": ["thermoacoustic", "anti_levitation"]
    }
  ],
  "amplified_combos": [
    {
      "id": "AC1",
      "key": "AC1_BLUE_FLAME",
      "name": "CCW+CW Blue Flame Shear",
      "inputs": ["C1", "C2"],
      "spin": "CCW+CC",
      "mp": 2.0,
      "length_m": 6.5,
      "diameter_m": 1.1,
      "temp_k": 1920,
      "equivalence_ratio": 1.0,
      "core_dp_pa": -580,
      "force_n": 1100,
      "impulse_ns": 42,
      "db": 95,
      "is_chemical_agent": false,
      "hex": ["#38BDF8", "#1D4ED8"],
      "status": "heated_7s",
      "target_armor_temp_k": 850
    },
    {
      "id": "AC2",
      "key": "AC2_BRITTLE_SHATTER",
      "name": "Coanda Wall-Peel -> Endothermic Brittle-Shatter",
      "inputs": ["AC1", "W5", "W1"],
      "spin": "CC",
      "mp": 1.5,
      "wall_wrap_m": 7.5,
      "fog_radius_m": 4.2,
      "reagent": "KNO3_4.0M",
      "delta_h_kj_mol": 34.9,
      "temp_k": 268,
      "thermal_stress_gpa": 1.40,
      "force_n": 2150,
      "shatter_mult": 2.5,
      "db": 90,
      "is_chemical_agent": false,
      "hex": ["#7DD3FC"],
      "status": "brittle_2.5x"
    },
    {
      "id": "AC3",
      "key": "AC3_MIASMA_CYCLONE",
      "name": "Miasma Air-Poison Cyclone",
      "inputs": ["C3", "C1"],
      "spin": "CCW+CCW",
      "mp": 1.5,
      "temp_k": 296,
      "force_n": 980,
      "db": 82,
      "is_chemical_agent": false,
      "hex": ["#4ADE80", "#A855F7"],
      "status": "blind_and_vuln_45pct"
    },
    {
      "id": "AC4",
      "key": "AC4_THERMOBARIC",
      "name": "Fuel-Air Volumetric Blast & Two-Phase Cycle",
      "inputs": ["C4", "C2"],
      "spin": "CCW+CC",
      "mp": 2.0,
      "temp_k": 2150,
      "force_n": 2800,
      "overpressure_kpa": 45.0,
      "vacuum_kpa": -22.0,
      "safe_pocket_m": 1.2,
      "db": 108,
      "is_chemical_agent": false,
      "hex": ["#FFFBEB", "#F97316"],
      "status": "two_phase_implosion"
    },
    {
      "id": "AC5",
      "key": "AC5_HELM_POP",
      "name": "88 dB Subsonic Closed-Helm Pop",
      "inputs": ["C3", "C4", "C2"],
      "spin": "0-Spin",
      "mp": 1.5,
      "temp_k": 1350,
      "force_n": 1250,
      "db": 88,
      "is_chemical_agent": false,
      "hex": ["#F59E0B"],
      "status": "helm_stun_2s"
    },
    {
      "id": "AC6",
      "key": "AC6_DUST_FIRE_LANCE",
      "name": "Staged Bomb -> Mach-Stem & Linear Breacher",
      "inputs": ["C7", "C1", "C8"],
      "spin": "CC",
      "mp": 2.0,
      "length_m": 14.0,
      "width_m": 2.8,
      "temp_k": 2200,
      "force_n": 5200,
      "db": 118,
      "is_chemical_agent": false,
      "hex": ["#FEF08A", "#38BDF8"],
      "status": "instant_guard_break"
    },
    {
      "id": "AC7",
      "key": "AC7_THUNDER_ARC",
      "name": "Amplified Thunder-Arc Storm",
      "inputs": ["C6", "C2"],
      "spin": "CC+CCW",
      "mp": 2.5,
      "temp_k": 8500,
      "force_n": 2400,
      "db": 125,
      "is_chemical_agent": false,
      "hex": ["#C084FC", "#38BDF8"],
      "status": "neuromuscular_stun_1.8s"
    },
    {
      "id": "AC8",
      "key": "AC8_PLASMA",
      "name": "Ionized Mist -> Baked Plasma Storm",
      "inputs": ["C5", "C2", "C1"],
      "spin": "CCW+CC",
      "mp": 2.5,
      "temp_k": 11500,
      "force_n": 3800,
      "db": 135,
      "is_chemical_agent": false,
      "hex": ["#C084FC", "#F8FAFC"],
      "status": "sky_discharge_ko"
    },
    {
      "id": "AC9",
      "key": "AC9_RUPERT",
      "name": "Buoyancy Vise & Drop-Zone Trap",
      "inputs": ["Acid_Iron_Plume", "Rupert_Glass"],
      "spin": "0-Spin",
      "mp": 1.0,
      "temp_k": 345,
      "force_n": 3100,
      "db": 92,
      "is_chemical_agent": false,
      "hex": ["#4ADE80", "#38BDF8"],
      "status": "aerial_blind_and_gel_root"
    }
  ],
  "elemental_matrices_125": {
    "tiers": [
      { "tier": 1, "suffix": "Base", "mp_range": [3, 6] },
      { "tier": 2, "suffix": "-ra", "mp_range": [8, 12] },
      { "tier": 3, "suffix": "-ga", "mp_range": [25, 40] },
      { "tier": 4, "suffix": "-ja", "mp_range": [60, 100] },
      { "tier": 5, "suffix": "Singularity", "mp_range": [101, 999] }
    ],
    "Fire": {
      "columns": ["Precision/Ignition", "Sustained/Status", "High-Output/Volatile", "Overheat/Recoil", "Singularity/Field"],
      "moves": [
        "1. Friction Spark", "2. Pilot Flame", "3. Flash Powder", "4. Backdraft Puff", "5. Heat Shimmer",
        "6. Jet Lance", "7. Blue-Flame Torch", "8. Fireball Bloom", "9. Thermite Flare", "10. Updraft Column",
        "11. Plasma Cutter", "12. Napalm Seep", "13. Standard Firaga", "14. Fuel-Air Detonation", "15. Firestorm Front",
        "16. Solar Beam", "17. White-Phosphorus Veil", "18. Firaja Cataclysm", "19. Overheat Nova", "20. Glassing Crucible",
        "21. Star-Core Piercer", "22. Eternal Pyre", "23. Zettaflare", "24. Supernova Collapse", "25. Sovereign's Crucible"
      ],
      "mc_path": [1, 6, 11, 16]
    },
    "Water_Mist": {
      "columns": ["Precision/Jet", "Sustained/Aerosol", "High-Output/Volatile", "Overheat/Recoil", "Singularity/Field"],
      "moves": [
        "1. Condensation Bead", "2. Aerosol Fog", "3. Splash Burst", "4. Steam Scald", "5. Humidity Spike",
        "6. Hydro-Needle", "7. Vapor Veils", "8. Watera Surge", "9. Flash-Boil Mist", "10. Dewpoint Drop",
        "11. Pressure Cutter", "12. Chemical Miasma", "13. Standard Waterga", "14. Superheated Steam", "15. Downpour Squall",
        "16. Cavitation Lance", "17. Acid-Mist Cloud", "18. Wateraja Deluge", "19. Boiling Implosion", "20. Monsoon Front",
        "21. Abyssal Piercer", "22. Perpetual Bog-Mist", "23. Zettatsunami", "24. Hydrostatic Crush", "25. Sovereign's Deluge"
      ],
      "mc_path": [1, 2, 12, 13]
    },
    "Lightning_Static": {
      "columns": ["Precision/Arc", "Sustained/Field", "High-Output/Volatile", "Overheat/Recoil", "Singularity/Field"],
      "moves": [
        "1. Static Pinprick", "2. Ion Thread", "3. Arc Flash", "4. Nerve Jolt", "5. Ozone Static",
        "6. Rail Arc", "7. Stun Web", "8. Thundara Bolt", "9. Defibrillator Slam", "10. Ionized Corridor",
        "11. Magneto-Pierce", "12. Faraday Cage", "13. Standard Thundaga", "14. Arc-Flash Overload", "15. Step-Leader Grid",
        "16. Particle Lance", "17. Neural Lockout", "18. Thundaja Smite", "19. Capacitor Meltdown", "20. EMP Blackout",
        "21. Heaven's Needle", "22. Perpetual Storm-Core", "23. Zettathunder", "24. Magnetic Collapse", "25. Sovereign's Ionosphere"
      ],
      "mc_path": [6, 7, 8, 10]
    },
    "Earth_Spatial": {
      "columns": ["Precision/Pin", "Sustained/Barrier", "High-Output/Volatile", "Overheat/Recoil", "Singularity/Field"],
      "moves": [
        "1. Pebble Spike", "2. Grit Screen", "3. Clod Burst", "4. Friction Brace", "5. Anchor Chalk",
        "6. Obsidian Shard", "7. Gravity Tether", "8. Stonra Boulder", "9. Tectonic Jolt", "10. Ward Perimeter",
        "11. Kinetic Nail", "12. Spatial Friction", "13. Standard Stonga", "14. Shrapnel Mine", "15. Sinkhole Trap",
        "16. Rail-Penetrator", "17. Stasis Lock", "18. Quake Cataclysm", "19. Lithic Implosion", "20. Dimensional Seal",
        "21. Core-Bore Lance", "22. Eternal Prison", "23. Zettaquake", "24. Gravity Collapse", "25. Sovereign's Anchor"
      ],
      "mc_path": [7, 12, 13, 20, 5]
    },
    "Poisons_Chemistry": {
      "columns": ["Precision/Contact", "Sustained/DoT", "High-Output/Volatile", "Overheat/Recoil", "Singularity/Field"],
      "moves": [
        "1. Needle Venom", "2. Irritant Dust", "3. Choke Cloud", "4. Acid Splash", "5. Scent Taint",
        "6. Neuro-Dart", "7. Hemotoxin Seep", "8. Biora Cloud", "9. Tear-Gas Flash", "10. Water-Table Taint",
        "11. Organ-Lock Syringe", "12. Vapor Miasma", "13. Standard Bioga", "14. Phosgene Bloom", "15. Blighted Soil",
        "16. Cellular Dissolver", "17. Mana-Rot Plague", "18. Bioja Cataclysm", "19. Volatile Meltdown", "20. Dead-Zone Mist",
        "21. Genome Unmaker", "22. Eternal Blight", "23. Zettabio", "24. Alchemical Annihilation", "25. Sovereign's Necrosis"
      ],
      "mc_path": [1, 2, 12, 13, 14]
    },
    "Healing_Cura_Salves": {
      "columns": ["Precision/Triage", "Sustained/Salve-Regen", "High-Output/Burst Cure", "Overheat/Stimulant", "Singularity/Elixir"],
      "moves": [
        "1. Clot-Spark", "2. Herbal Poultice", "3. Standard Cure", "4. Adrenaline Pinch", "5. Antidote Draught",
        "6. Bone-Set Knit", "7. Regenera Salve", "8. Standard Cura", "9. Berserker Tonic", "10. Esuna Tincture",
        "11. Organ-Stitch", "12. Stasis Balm", "13. Standard Curaga", "14. Overclock Elixir", "15. Panacea Mist",
        "16. Limb-Graft Matrix", "17. Phoenix Tincture", "18. Curaja Miracle", "19. Cellular Overdrive", "20. Sanctuary Ward",
        "21. Soul-Anchor Rebind", "22. Philosopher's Ichor", "23. Megalixir Surge", "24. Martyr's Transfer", "25. Sovereign's Genesis"
      ],
      "mc_path": [1, 2, 7, 8, 9, 10]
    }
  }
}
`````

### simulation/combat_controller.ts

`````typescript
/**
 * THE PRAGMATIST 3D — Integrated Combat Loop & 4-Step Combo Pipeline
 * Connects: progression_gates.json -> VoxelFluidGrid -> Enemy State -> GLSL Uniforms
 */
import { VoxelFluidGrid, Vec3, BlastEvent } from './voxel_fluid_grid';
import progressionGates from '../config/progression_gates.json';

export interface CombatEntity {
  id: string;
  hp: number;
  maxHp: number;
  position: Vec3;
  armorTempK: number;
  heatedTimerS: number;
  isBrittlePrimed: boolean;
  laserLockProgressS?: number;
}

export interface ShaderUniformState {
  u_temp_k: number;
  u_phi: number;
  u_delta_p: number;
  u_radius_m: number;
  u_freq_hz: number;
  u_amplitude: number;
}

export interface CombatSoundEffects {
  play(name: string): void;
}

export class PragmatistCombatController {
  public grid: VoxelFluidGrid;
  public comboStep = 0;
  public comboWindowTimer = 0;
  public readonly maxComboWindowS = 8.0;
  public readonly maxChainLength = progressionGates.mc_hard_caps.max_chain_length;
  public quickSlashCooldownTimer = 0;
  public readonly quickSlashCooldownS = 0.2;
  public soundEffects?: CombatSoundEffects;
  public mcCurrentMp = progressionGates.mc_hard_caps.disciplined_max_mp; // 14.5 MP disciplined ceiling

  constructor(soundEffects?: CombatSoundEffects) {
    this.soundEffects = soundEffects;
    this.grid = new VoxelFluidGrid({ x: -30, y: -4.5, z: -30 }, { x: 30, y: 45, z: 30 });
  }

  private advanceCombo(): { dmgMult: number; impulseMult: number; aoeBonusM: number } {
    const step = this.comboStep;
    this.grid.setChainStep(step);
    this.comboWindowTimer = this.maxComboWindowS;

    const exact = progressionGates.chain_scaling[step - 1];
    if (exact) {
      this.comboStep = step + 1;
      this.grid.setChainStep(this.comboStep);
      return {
        dmgMult: exact.dmg_mult,
        impulseMult: exact.impulse_mult,
        aoeBonusM: exact.aoe_bonus_m,
      };
    }

    const lastIndex = progressionGates.chain_scaling.length - 1;
    const last = progressionGates.chain_scaling[lastIndex];
    const previous = progressionGates.chain_scaling[lastIndex - 1];
    const extra = step - progressionGates.chain_scaling.length;
    this.comboStep = step + 1;
    this.grid.setChainStep(this.comboStep);
    return {
      dmgMult: last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult),
      impulseMult: last.impulse_mult + extra * (last.impulse_mult - previous.impulse_mult),
      aoeBonusM: last.aoe_bonus_m + extra * (last.aoe_bonus_m - previous.aoe_bonus_m),
    };
  }

  public quick_slash(targetPos: Vec3, enemies: CombatEntity[]): boolean {
    if (this.quickSlashCooldownTimer > 0) return false;

    this.quickSlashCooldownTimer = this.quickSlashCooldownS;
    this.soundEffects?.play('slash');

    for (const enemy of enemies) {
      const dist = Math.hypot(
        enemy.position.x - targetPos.x,
        enemy.position.y - targetPos.y,
        enemy.position.z - targetPos.z
      );
      if (dist <= 2.2) {
        enemy.hp = Math.max(0, enemy.hp - 5);
      }
    }
    return true;
  }

  public executeFourStepCombo(targetPos: Vec3, enemies: CombatEntity[]): void {
    const comboMpCost = 1.25 + 2.0;
    if (this.mcCurrentMp < comboMpCost) return;
    if (this.comboStep + 4 > this.maxChainLength) return;

    this.comboStep = 1;
    this.grid.setChainStep(1);
    // Step 1: Aerosol Oil-Mist Globe (0.0 MP)
    const scale1 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, this.grid.chainRadius(1), {
      fuelConc: 0.85,
      density: 1.24,
      opacity: 0.72,
      polarity: '0-Spin',
      ttl: 18.0,
    });

    // Step 2: CCW+CC Stabilized Shear Wind-Spin (1.25 MP)
    this.mcCurrentMp = Math.max(0, this.mcCurrentMp - 1.25);
    const scale2 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, this.grid.chainRadius(2), {
      deltaP: -580,
      polarity: 'CCW+CC',
      windVel: { x: 0, y: 0.5, z: 0 },
      ttl: 6.0,
    });

    // Step 3: Ember / Friction Spark (0.0 MP) -> 1,920 K Blue Flame Ignition
    const scale3 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, this.grid.chainRadius(3), {
      tempK: 1920,
      polarity: 'CCW+CC',
      ttl: 7.0,
    });

    for (const enemy of enemies) {
      const dist = Math.hypot(
        enemy.position.x - targetPos.x,
        enemy.position.y - targetPos.y,
        enemy.position.z - targetPos.z
      );
      if (dist <= this.grid.chainRadius(3)) {
        enemy.armorTempK = 850;
        enemy.heatedTimerS = 7.0;
      }
    }

    // Step 4: Saltpeter Cold-Fog (2.0 MP combo) + Charged Staff Strike (0.0 MP)
    this.mcCurrentMp = Math.max(0, this.mcCurrentMp - 2.0);
    const scale4 = this.advanceCombo();
    this.grid.injectCatalyst(targetPos, this.grid.chainRadius(4), {
      tempK: 268,
      ttl: 4.0,
    });

    for (const enemy of enemies) {
      const dist = Math.hypot(
        enemy.position.x - targetPos.x,
        enemy.position.y - targetPos.y,
        enemy.position.z - targetPos.z
      );
      if (dist <= this.grid.chainRadius(4)) {
        const baseStaffDmg = 22;
        const shatterBonus = enemy.heatedTimerS > 0 ? 2.5 : 1.0;
        const finalDamage = Math.round(baseStaffDmg * scale4.dmgMult * shatterBonus);
        enemy.hp = Math.max(0, enemy.hp - finalDamage);
        enemy.isBrittlePrimed = false;
        enemy.heatedTimerS = 0;
        enemy.armorTempK = 268;
      }
    }
  }

  public tickFrame(
    dt: number,
    elapsedTime: number,
    activeVortexPos: Vec3,
    mcPos: Vec3,
    enemies: CombatEntity[]
  ): { triggeredBlasts: BlastEvent[]; shaderUniforms: ShaderUniformState } {
    if (this.quickSlashCooldownTimer > 0) {
      this.quickSlashCooldownTimer = Math.max(0, this.quickSlashCooldownTimer - dt);
    }

    if (this.comboWindowTimer > 0) {
      this.comboWindowTimer -= dt;
      if (this.comboWindowTimer <= 0) {
        this.comboStep = 0;
      }
    }

    const triggeredBlasts = this.grid.update(dt, elapsedTime);
    for (const blast of triggeredBlasts) {
      for (const enemy of enemies) {
        const d = Math.hypot(
          enemy.position.x - blast.position.x,
          enemy.position.y - blast.position.y,
          enemy.position.z - blast.position.z
        );
        if (d <= blast.radiusM) {
          enemy.hp = Math.max(0, enemy.hp - Math.round(180 * blast.damageMult));
        }
      }
    }

    for (const enemy of enemies) {
      if (enemy.id === 'overwatch_sniper' && enemy.laserLockProgressS !== undefined) {
        const occluded = this.grid.isRayOccludedByVapor(enemy.position, mcPos, 0.45);
        if (occluded) {
          enemy.laserLockProgressS = Math.max(0, enemy.laserLockProgressS - dt * 1.5);
        } else {
          enemy.laserLockProgressS = Math.min(2.2, enemy.laserLockProgressS + dt);
        }
      }
    }

    const cellSample = this.grid.sampleShaderUniforms(activeVortexPos);
    const shaderUniforms: ShaderUniformState = {
      u_temp_k: cellSample.tempK,
      u_phi: cellSample.phi,
      u_delta_p: cellSample.deltaP,
      u_radius_m: this.grid.chainRadius(this.comboStep),
      u_freq_hz: Math.abs(cellSample.deltaP) > 200 ? 12.0 : 20.0,
      u_amplitude: Math.min(1.0, Math.abs(cellSample.deltaP) / 580.0),
    };

    return { triggeredBlasts, shaderUniforms };
  }
}
`````

### simulation/voxel_fluid_grid.ts

`````typescript
/**
 * THE PRAGMATIST 3D — Voxel-Lite Fluid, Buoyancy, Raycast Occlusion & Chain Graph
 * Engine Unit Standard: 1.0 unit = 1.0 meter (m) [100.0 cm in Unreal Engine 5]
 * Grid Resolution: 1.5m x 1.5m x 1.5m cells | Fluid Tick: 0.1s (10 Hz)
 */

import progressionGates from '../config/progression_gates.json';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export type SpinPolarity =
  | '0-Spin'
  | 'CC'
  | 'CCW'
  | 'CC+CC'
  | 'CCW+CC'
  | 'CCW+CCW'
  | 'CC+CCW';

export interface VoxelCell {
  tempK: number;      // Ambient: 293.0 K (20°C)
  fuelConc: number;   // mol/m³ (Aerosol Oil-Mist)
  poisonConc: number; // mol/m³ (Blight-Ash / Miasma)
  ionConc: number;    // mol/m³ (2.0 M NaCl Ionized Mist)
  metalConc: number;  // kg/m³ (0.65 kg/m³ Cu/Fe shavings)
  density: number;    // kg/m³ (Ambient air = 1.204 kg/m³)
  windVel: Vec3;      // m/s advection vector
  deltaP: number;     // Pascals (Pa) core pressure differential
  polarity: SpinPolarity;
  opacity: number;    // [0.0, 1.0] for Sniper laser raycast occlusion
  ttl: number;        // Remaining cloud life in seconds
}

export interface BlastEvent {
  type: 'OVERPRESSURE_IMPLOSION' | 'BLUE_FLAME_SHEAR' | 'MIASMA_CYCLONE' | 'PLASMA_ARC';
  position: Vec3;
  radiusM: number;
  forceN: number;
  deltaPKPa: number;
  tempK: number;
  chainStep: number;
  damageMult: number;
  impulseMult: number;
  triggerTime: number;
}

export class VoxelFluidGrid {
  public readonly cellSize = 1.5; // 1.5m x 1.5m x 1.5m
  public readonly tickRate = 0.1; // 0.1s physics step
  public readonly ambientTempK = 293.0;
  public readonly ambientDensity = 1.204;

  private nx: number;
  private ny: number;
  private nz: number;
  private origin: Vec3; // Supports sunken basement down to y = -4.5m (-3.6m node)
  private cells: VoxelCell[];
  private scratchCells: VoxelCell[];
  private pendingEvents: BlastEvent[] = [];
  private accumulator = 0;
  private chainStep = 1;
  private visualShellActive = false;
  private triggerCooldownS: number[] = [];

  constructor(worldMin: Vec3, worldMax: Vec3) {
    this.origin = { ...worldMin };
    this.nx = Math.max(1, Math.ceil((worldMax.x - worldMin.x) / this.cellSize));
    this.ny = Math.max(1, Math.ceil((worldMax.y - worldMin.y) / this.cellSize));
    this.nz = Math.max(1, Math.ceil((worldMax.z - worldMin.z) / this.cellSize));

    const total = this.nx * this.ny * this.nz;
    this.cells = Array.from({ length: total }, () => this.createAmbientCell());
    this.scratchCells = Array.from({ length: total }, () => this.createAmbientCell());
    this.triggerCooldownS = Array(total).fill(0);
  }

  private createAmbientCell(): VoxelCell {
    return {
      tempK: this.ambientTempK,
      fuelConc: 0,
      poisonConc: 0,
      ionConc: 0,
      metalConc: 0,
      density: this.ambientDensity,
      windVel: { x: 0, y: 0, z: 0 },
      deltaP: 0,
      polarity: '0-Spin',
      opacity: 0,
      ttl: 0,
    };
  }

  public worldToGrid(pos: Vec3): { ix: number; iy: number; iz: number } | null {
    const ix = Math.floor((pos.x - this.origin.x) / this.cellSize);
    const iy = Math.floor((pos.y - this.origin.y) / this.cellSize);
    const iz = Math.floor((pos.z - this.origin.z) / this.cellSize);
    if (ix < 0 || ix >= this.nx || iy < 0 || iy >= this.ny || iz < 0 || iz >= this.nz) {
      return null;
    }
    return { ix, iy, iz };
  }

  public isVisualVaporColumn(tempK: number): boolean {
    return tempK >= 650;
  }

  public isVisualShellActive(tempK: number): boolean {
    return tempK > 2200;
  }

  public setChainStep(chainStep: number): void {
    this.chainStep = Math.max(1, chainStep);
  }

  public deriveChainScale(): { damageMult: number; impulseMult: number; aoeBonusM: number } {
    const exact = progressionGates.chain_scaling[this.chainStep - 1];
    if (exact) return { damageMult: exact.dmg_mult, impulseMult: exact.impulse_mult, aoeBonusM: exact.aoe_bonus_m };
    const lastIndex = progressionGates.chain_scaling.length - 1;
    const last = progressionGates.chain_scaling[lastIndex];
    const previous = progressionGates.chain_scaling[lastIndex - 1];
    const extra = this.chainStep - progressionGates.chain_scaling.length;
    return {
      damageMult: last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult),
      impulseMult: last.impulse_mult + extra * (last.impulse_mult - previous.impulse_mult),
      aoeBonusM: last.aoe_bonus_m + extra * (last.aoe_bonus_m - previous.aoe_bonus_m),
    };
  }

  public chainRadius(step: number = this.chainStep): number {
    const scale = this.deriveChainScaleForStep(step);
    return 1.4 + step * 0.85 + scale.aoeBonusM;
  }

  private deriveChainScaleForStep(step: number): { damageMult: number; impulseMult: number; aoeBonusM: number } {
    const exact = progressionGates.chain_scaling[step - 1];
    if (exact) return { damageMult: exact.dmg_mult, impulseMult: exact.impulse_mult, aoeBonusM: exact.aoe_bonus_m };
    const lastIndex = progressionGates.chain_scaling.length - 1;
    const last = progressionGates.chain_scaling[lastIndex];
    const previous = progressionGates.chain_scaling[lastIndex - 1];
    const extra = step - progressionGates.chain_scaling.length;
    return {
      damageMult: last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult),
      impulseMult: last.impulse_mult + extra * (last.impulse_mult - previous.impulse_mult),
      aoeBonusM: last.aoe_bonus_m + extra * (last.aoe_bonus_m - previous.aoe_bonus_m),
    };
  }

  public deriveChainTemperature(cell: VoxelCell): number {
    const exact = progressionGates.chain_scaling[this.chainStep - 1];
    let damageMultiplier: number;
    if (exact) {
      damageMultiplier = exact.dmg_mult;
    } else {
      const lastIndex = progressionGates.chain_scaling.length - 1;
      const last = progressionGates.chain_scaling[lastIndex];
      const previous = progressionGates.chain_scaling[lastIndex - 1];
      const extra = this.chainStep - progressionGates.chain_scaling.length;
      damageMultiplier = last.dmg_mult + extra * (last.dmg_mult - previous.dmg_mult);
    }

    const fuelMultiplier = 1 + cell.fuelConc * 0.08;
    const ionMultiplier = 1 + cell.ionConc * 0.12;
    const metalMultiplier = 1 + cell.metalConc * 0.08;
    const elementalMultiplier = fuelMultiplier * ionMultiplier * metalMultiplier;
    return cell.tempK * damageMultiplier * elementalMultiplier;
  }

  private idx(ix: number, iy: number, iz: number): number {
    return ix + this.nx * (iy + this.ny * iz);
  }

  /**
   * Injects a catalyst cloud, wind vortex, or thermal source into spherical radius (m)
   */
  public injectCatalyst(center: Vec3, radiusM: number, payload: Partial<VoxelCell>): void {
    const rCells = Math.ceil(radiusM / this.cellSize);
    const c = this.worldToGrid(center);
    if (!c) return;

    for (let dz = -rCells; dz <= rCells; dz++) {
      for (let dy = -rCells; dy <= rCells; dy++) {
        for (let dx = -rCells; dx <= rCells; dx++) {
          const ix = c.ix + dx;
          const iy = c.iy + dy;
          const iz = c.iz + dz;
          if (ix < 0 || ix >= this.nx || iy < 0 || iy >= this.ny || iz < 0 || iz >= this.nz) continue;

          const distM = Math.hypot(dx, dy, dz) * this.cellSize;
          if (distM > radiusM) continue;

          const falloff = 1.0 - (distM / Math.max(0.001, radiusM)) * 0.35;
          const cell = this.cells[this.idx(ix, iy, iz)];

          if (payload.tempK !== undefined) {
            cell.tempK = payload.tempK < this.ambientTempK
              ? Math.min(cell.tempK, payload.tempK)
              : Math.max(cell.tempK, payload.tempK * falloff);
          }
          if (payload.fuelConc !== undefined) cell.fuelConc += payload.fuelConc * falloff;
          if (payload.poisonConc !== undefined) cell.poisonConc += payload.poisonConc * falloff;
          if (payload.ionConc !== undefined) cell.ionConc += payload.ionConc * falloff;
          if (payload.metalConc !== undefined) cell.metalConc += payload.metalConc * falloff;
          if (payload.density !== undefined) cell.density = payload.density;
          if (payload.windVel !== undefined) cell.windVel = { ...payload.windVel };
          if (payload.deltaP !== undefined) cell.deltaP = payload.deltaP;
          if (payload.polarity !== undefined) cell.polarity = payload.polarity;
          if (payload.opacity !== undefined) cell.opacity = Math.min(1.0, Math.max(cell.opacity, payload.opacity * falloff));
          if (payload.ttl !== undefined) cell.ttl = Math.max(cell.ttl, payload.ttl);
        }
      }
    }
  }

  /**
   * Frame update called from 60fps loop; executes deterministic 0.1s fluid steps
   */
  public update(dt: number, elapsedTime: number): BlastEvent[] {
    this.accumulator += dt;
    while (this.accumulator >= this.tickRate) {
      this.stepFluid(elapsedTime);
      this.accumulator -= this.tickRate;
    }

    const ready: BlastEvent[] = [];
    this.pendingEvents = this.pendingEvents.filter((ev) => {
      if (elapsedTime >= ev.triggerTime) {
        ready.push(ev);
        return false;
      }
      return true;
    });
    return ready;
  }

  private stepFluid(elapsedTime: number): void {
    for (let i = 0; i < this.triggerCooldownS.length; i++) {
      this.triggerCooldownS[i] = Math.max(0, this.triggerCooldownS[i] - this.tickRate);
    }
    for (let i = 0; i < this.scratchCells.length; i++) {
      this.scratchCells[i] = this.createAmbientCell();
    }

    for (let iz = 0; iz < this.nz; iz++) {
      for (let iy = 0; iy < this.ny; iy++) {
        for (let ix = 0; ix < this.nx; ix++) {
          const i = this.idx(ix, iy, iz);
          const cell = this.cells[i];
          if (cell.ttl <= 0 && Math.abs(cell.tempK - this.ambientTempK) <= 1.0) continue;

          // 1. Buoyancy & Sinking Physics
          let vy = cell.windVel.y;
          if (cell.density > 1.25) {
            vy = -1.8; // Heavy poison sinks into -3.6m basement
          } else if (cell.tempK >= 340) {
            const worldY = this.origin.y + iy * this.cellSize;
            vy = worldY < 40.0 ? 18.0 : 0.0; // Buoyant plume rises up to +40m Sniper altitude
          }

          // 2. Semi-Lagrangian Advection along windVel (0.1s tick)
          const targetX = Math.min(this.nx - 1, Math.max(0, Math.round(ix + (cell.windVel.x * this.tickRate) / this.cellSize)));
          const targetY = Math.min(this.ny - 1, Math.max(0, Math.round(iy + (vy * this.tickRate) / this.cellSize)));
          const targetZ = Math.min(this.nz - 1, Math.max(0, Math.round(iz + (cell.windVel.z * this.tickRate) / this.cellSize)));

          const dst = this.scratchCells[this.idx(targetX, targetY, targetZ)];
          const decay = 0.96;

          dst.tempK = this.ambientTempK + (cell.tempK - this.ambientTempK) * 0.92;
          dst.fuelConc += cell.fuelConc * decay;
          dst.poisonConc += cell.poisonConc * decay;
          dst.ionConc += cell.ionConc * decay;
          dst.metalConc += cell.metalConc * decay;
          dst.density = cell.density;
          dst.windVel = { x: cell.windVel.x * 0.9, y: vy * 0.9, z: cell.windVel.z * 0.9 };
          dst.deltaP = cell.deltaP * 0.9;
          dst.polarity = cell.polarity;
          dst.opacity = Math.min(1.0, Math.max(dst.opacity, cell.opacity * decay));
          dst.ttl = Math.max(dst.ttl, cell.ttl - this.tickRate);

          // 3. Coupled Multi-Beat Trigger Graph
          const dstIndex = this.idx(targetX, targetY, targetZ);
          if (dst.tempK > 850 && dst.fuelConc > 0.5 && this.triggerCooldownS[dstIndex] <= 0) {
            const worldPos: Vec3 = {
              x: this.origin.x + (targetX + 0.5) * this.cellSize,
              y: this.origin.y + (targetY + 0.5) * this.cellSize,
              z: this.origin.z + (targetZ + 0.5) * this.cellSize,
            };
            const derivedTempK = this.deriveChainTemperature(dst);
            const chainScale = this.deriveChainScale();
            this.visualShellActive = this.isVisualShellActive(derivedTempK);
            const overlappingEvent = this.pendingEvents.some((event) =>
              Math.hypot(event.position.x - worldPos.x, event.position.y - worldPos.y, event.position.z - worldPos.z) < 7.0
            );
            if (!overlappingEvent) {
              this.pendingEvents.push({
              type: 'OVERPRESSURE_IMPLOSION',
              position: worldPos,
              radiusM: this.chainRadius(this.chainStep),
              forceN: derivedTempK * 1.3 * chainScale.impulseMult,
              deltaPKPa: 45,
              tempK: derivedTempK,
              chainStep: this.chainStep,
              damageMult: chainScale.damageMult,
              impulseMult: chainScale.impulseMult,
              triggerTime: elapsedTime + 0.08,
              });
              this.triggerCooldownS[dstIndex] = 0.1;
            }
            dst.fuelConc = 0;
            dst.tempK = derivedTempK;
          }
        }
      }
    }

    const temp = this.cells;
    this.cells = this.scratchCells;
    this.scratchCells = temp;
  }

  /**
   * Real-Time Raycast Occlusion for AI (Overwatch Sniper 2.2s Laser Lock)
   */
  public isRayOccludedByVapor(start: Vec3, end: Vec3, opacityThreshold = 0.45): boolean {
    const dx = end.x - start.x;
    const dy = end.y - start.y;
    const dz = end.z - start.z;
    const dist = Math.hypot(dx, dy, dz);
    if (dist < 0.001) return false;

    const steps = Math.max(1, Math.ceil(dist / (this.cellSize * 0.5)));
    for (let s = 0; s <= steps; s++) {
      const t = s / steps;
      const samplePos: Vec3 = {
        x: start.x + dx * t,
        y: start.y + dy * t,
        z: start.z + dz * t,
      };
      const g = this.worldToGrid(samplePos);
      if (!g) continue;
      const cell = this.cells[this.idx(g.ix, g.iy, g.iz)];
      if (cell.opacity > opacityThreshold) {
        return true;
      }
    }
    return false;
  }

  /**
   * Samples voxel cell at target position to drive blackbody_stoich.glsl & telemetry_hud.glsl
   */
  public sampleShaderUniforms(pos: Vec3): { tempK: number; phi: number; deltaP: number } {
    const g = this.worldToGrid(pos);
    if (!g) {
      return { tempK: this.ambientTempK, phi: 1.0, deltaP: 0 };
    }
    const cell = this.cells[this.idx(g.ix, g.iy, g.iz)];
    const phi = cell.fuelConc > 0.05 ? Math.min(2.0, 0.8 + cell.fuelConc * 0.8) : 1.0;
    return {
      tempK: cell.tempK,
      phi,
      deltaP: cell.deltaP,
    };
  }
}
`````

### simulation/projectile_collision.ts

`````typescript
export type ProjectileElement =
  | 'wind'
  | 'fire'
  | 'water'
  | 'metal'
  | 'ion'
  | 'neutral'
  | 'blue_flame'
  | 'heated_metal'
  | 'plasma'
  | 'mist'
  | string;

export interface ProjectileFusionLaw {
  elements: [ProjectileElement, ProjectileElement];
  result_element: ProjectileElement;
  scaling: 'additive' | 'multiplicative';
  temperature_offset_k?: number;
  temperature_factor?: number;
  force_factor?: number;
}

export interface ElementProjectile {
  id: string;
  element: ProjectileElement;
  position: { x: number; y: number; z: number };
  velocity: { x: number; y: number; z: number };
  radiusM: number;
  temperatureK: number;
  forceN: number;
  ttlS: number;
  colorHex: string;
}

export interface ProjectileExtinguishLaw {
  elements: [ProjectileElement, ProjectileElement];
  destroy_below_ratio: number;
  survive_at_ratio: number;
  survivor_output_multiplier: number;
}

export interface ProjectileLawRegistry {
  projectile_fusions: ProjectileFusionLaw[];
  projectile_extinguish: ProjectileExtinguishLaw[];
}

export interface FusionResult {
  fused: boolean;
  projectile?: ElementProjectile;
  extinguished: boolean;
  survivors?: ElementProjectile[];
  outcome: 'pass_through' | 'fused' | 'extinguished_both' | 'survivor';
}

export class ProjectileCollisionSystem {
  constructor(private readonly laws: ProjectileLawRegistry) {}

  resolvePairs(projectiles: ElementProjectile[]): ElementProjectile[] {
    const remaining = projectiles.map((projectile) => ({ ...projectile }));

    for (let firstIndex = 0; firstIndex < remaining.length; firstIndex++) {
      const first = remaining[firstIndex];
      for (let secondIndex = firstIndex + 1; secondIndex < remaining.length; secondIndex++) {
        const second = remaining[secondIndex];
        const result = resolveProjectileOverlap(
          first,
          second,
          this.laws,
          `${first.id}+${second.id}`
        );
        if (result.outcome === 'extinguished_both') {
          remaining.splice(secondIndex, 1);
          remaining.splice(firstIndex, 1);
          firstIndex = -1;
          break;
        }
        if (result.outcome === 'survivor' && result.survivors) {
          remaining.splice(secondIndex, 1);
          remaining[firstIndex] = result.survivors[0];
          secondIndex = firstIndex;
          continue;
        }
        if (!result.fused || !result.projectile) continue;

        remaining[firstIndex] = result.projectile;
        remaining.splice(secondIndex, 1);
        secondIndex = firstIndex;
      }
    }

    return remaining;
  }
}

export function getTemperatureColor(temperatureK: number): string {
  if (temperatureK < 2200) {
    return temperatureK >= 1550 ? '#FDE047' : '#F97316';
  }
  if (temperatureK <= 4500) return '#F8FAFC';
  return temperatureK >= 8000 ? '#C084FC' : '#38BDF8';
}

export function getProjectileFusionLaw(
  firstElement: ProjectileElement,
  secondElement: ProjectileElement,
  laws: ProjectileFusionLaw[]
): ProjectileFusionLaw | null {
  for (const law of laws) {
    const [a, b] = law.elements;
    if ((firstElement === a && secondElement === b) ||
        (firstElement === b && secondElement === a)) {
      return law;
    }
  }
  return null;
}

export function resolveProjectileOverlap(
  first: ElementProjectile,
  second: ElementProjectile,
  laws: ProjectileLawRegistry,
  mergedId: string
): FusionResult {
  const distance = Math.hypot(
    first.position.x - second.position.x,
    first.position.y - second.position.y,
    first.position.z - second.position.z
  );
  if (distance > first.radiusM + second.radiusM) {
    return { fused: false, extinguished: false, outcome: 'pass_through' };
  }

  for (const extinguishLaw of laws.projectile_extinguish ?? []) {
    const [a, b] = extinguishLaw.elements;
    const matches = (first.element === a && second.element === b) ||
      (first.element === b && second.element === a);
    if (!matches) continue;

    const weaker = Math.min(first.forceN, second.forceN);
    const stronger = Math.max(first.forceN, second.forceN);
    const ratio = weaker > 0 ? stronger / weaker : (stronger > 0 ? Infinity : 1);

    if (ratio < extinguishLaw.destroy_below_ratio) {
      return { fused: false, extinguished: true, outcome: 'extinguished_both' };
    }
    if (ratio >= extinguishLaw.survive_at_ratio) {
      const survivor = stronger === first.forceN ? first : second;
      return {
        fused: false,
        extinguished: true,
        outcome: 'survivor',
        survivors: [{
          ...survivor,
          forceN: survivor.forceN * extinguishLaw.survivor_output_multiplier,
        }],
      };
    }
    return { fused: false, extinguished: false, outcome: 'pass_through' };
  }

  const law = getProjectileFusionLaw(first.element, second.element, laws.projectile_fusions);
  if (!law) return { fused: false, extinguished: false, outcome: 'pass_through' };

  const offset = law.temperature_offset_k ?? 0;
  const factor = law.temperature_factor ?? 1;
  let temperatureK: number;
  if (law.scaling === 'multiplicative') {
    temperatureK = Math.sqrt(first.temperatureK * second.temperatureK) * factor + offset;
  } else {
    temperatureK = first.temperatureK + second.temperatureK + offset;
  }

  const forceFactor = law.force_factor ?? 1;
  const position = {
    x: (first.position.x + second.position.x) * 0.5,
    y: (first.position.y + second.position.y) * 0.5,
    z: (first.position.z + second.position.z) * 0.5,
  };
  const velocity = {
    x: (first.velocity.x + second.velocity.x) * 0.5,
    y: (first.velocity.y + second.velocity.y) * 0.5,
    z: (first.velocity.z + second.velocity.z) * 0.5,
  };

  return {
    fused: true,
    extinguished: false,
    outcome: 'fused',
    projectile: {
      id: mergedId,
      element: law.result_element,
      position,
      velocity,
      radiusM: Math.max(first.radiusM, second.radiusM),
      temperatureK,
      forceN: (first.forceN + second.forceN) * forceFactor,
      ttlS: Math.max(first.ttlS, second.ttlS),
      colorHex: getTemperatureColor(temperatureK),
    },
  };
}
`````

### simulation/qgp_endgame_routine.ts

`````typescript
/**
 * THE PRAGMATIST 3D — 4-Phase Quark-Gluon Plasma (QGP) Synchronized Event
 * Enforces MC progression cap (no solo QGP) and Partner Circuit-Breaker load sharing.
 */
import { Vec3 } from './voxel_fluid_grid';

export type QGPPhase =
  | 'IDLE'
  | 'PHASE_1_HEAVY_ION_INJECTION'
  | 'PHASE_2_MAGNETIC_IONIZATION'
  | 'PHASE_3_RELATIVISTIC_DRIVE'
  | 'PHASE_4_DECONFINEMENT_JET'
  | 'ABORTED_OVERLOAD';

export interface QGPParticipant {
  entityId: string;
  role: 'CASTER_MC' | 'THERMAL_INJECTOR' | 'CONFINEMENT_ANCHOR' | 'CIRCUIT_BREAKER';
  currentMp: number;
  maxHp: number;
  currentHp: number;
  isDisrupted: boolean;
}

export interface QGPOutputEffect {
  jetOrigin: Vec3;
  jetDirection: Vec3;
  energyDensityGeVFm3: number; // Target: 0.5 GeV/fm³ deconfinement threshold
  lorentzGamma: number;        // Relativistic compression factor (0.99999c -> 223.6)
  circuitBreakerDamage: number;
  shaderColorHex: string[];
}

export class QGPEndgameRoutine {
  public phase: QGPPhase = 'IDLE';
  public phaseTimer = 0;

  private readonly phaseDurations: Record<
    Exclude<QGPPhase, 'IDLE' | 'ABORTED_OVERLOAD'>,
    number
  > = {
    PHASE_1_HEAVY_ION_INJECTION: 0.45, // Vaporizes Au-197 (Z=79) / Pb-208 (Z=82)
    PHASE_2_MAGNETIC_IONIZATION: 0.40, // Strips electrons -> Au 79+ inside Lorentz cage
    PHASE_3_RELATIVISTIC_DRIVE: 0.50,  // Counter-rotating lightning accelerates to 0.99999c
    PHASE_4_DECONFINEMENT_JET: 0.25,   // 0.5 GeV/fm³ collision -> Zero-viscosity jet + Hadron flash
  };

  /**
   * Validates that 3–4 coordinated entities are present (MC cannot solo-cast QGP)
   */
  public canInitiate(participants: QGPParticipant[]): { ok: boolean; reason?: string } {
    const hasMC = participants.some((p) => p.role === 'CASTER_MC' && !p.isDisrupted);
    const hasThermal = participants.some((p) => p.role === 'THERMAL_INJECTOR' && !p.isDisrupted);
    const hasBreaker = participants.some((p) => p.role === 'CIRCUIT_BREAKER' && !p.isDisrupted);

    if (!hasMC || !hasThermal) {
      return { ok: false, reason: 'Requires synchronized team roles (MC + Thermal/Magnetic allies).' };
    }
    if (!hasBreaker) {
      return { ok: false, reason: 'Missing Partner Circuit-Breaker: lethal self-ionization risk.' };
    }
    return { ok: true };
  }

  public start(participants: QGPParticipant[]): boolean {
    if (!this.canInitiate(participants).ok) return false;
    this.phase = 'PHASE_1_HEAVY_ION_INJECTION';
    this.phaseTimer = 0;
    return true;
  }

  public update(
    dt: number,
    participants: QGPParticipant[],
    origin: Vec3,
    direction: Vec3
  ): QGPOutputEffect | null {
    if (this.phase === 'IDLE' || this.phase === 'ABORTED_OVERLOAD') return null;

    if (participants.some((p) => p.isDisrupted)) {
      this.phase = 'ABORTED_OVERLOAD';
      return null;
    }

    this.phaseTimer += dt;
    const targetDuration = this.phaseDurations[this.phase];
    if (this.phaseTimer < targetDuration) return null;

    this.phaseTimer = 0;
    switch (this.phase) {
      case 'PHASE_1_HEAVY_ION_INJECTION':
        this.phase = 'PHASE_2_MAGNETIC_IONIZATION';
        return null;
      case 'PHASE_2_MAGNETIC_IONIZATION':
        this.phase = 'PHASE_3_RELATIVISTIC_DRIVE';
        return null;
      case 'PHASE_3_RELATIVISTIC_DRIVE':
        this.phase = 'PHASE_4_DECONFINEMENT_JET';
        return null;
      case 'PHASE_4_DECONFINEMENT_JET': {
        this.phase = 'IDLE';
        const breaker = participants.find((p) => p.role === 'CIRCUIT_BREAKER');
        const inductionStrain = breaker ? Math.round(breaker.maxHp * 0.35) : 0;
        if (breaker) {
          breaker.currentHp = Math.max(1, breaker.currentHp - inductionStrain);
        }
        return {
          jetOrigin: { ...origin },
          jetDirection: { ...direction },
          energyDensityGeVFm3: 0.5,
          lorentzGamma: 223.6,
          circuitBreakerDamage: inductionStrain,
          shaderColorHex: ['#F8FAFC', '#C084FC', '#38BDF8'],
        };
      }
    }
  }
}
`````

### simulation/pragmatist_engine.py

`````python
"""
THE PRAGMATIST 3D ENGINE — Unified Python Permutation, Validation & AI Counter-Behavior Engine
Reads directly from canonical JSON configs in ../config/ and ../entities/ to guarantee
100% parameter consistency across Python, TypeScript, GLSL, UE5 DataTables, and 3D WebGL.
"""

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent


def load_json(rel_path: str) -> Dict[str, Any]:
    with open(REPO_ROOT / rel_path, "r", encoding="utf-8") as f:
        return json.load(f)


WORLD_CONSTANTS = load_json("config/world_constants.json")
SPIN_MATRIX = load_json("config/spin_polarity_matrix.json")["spin_polarities"]
PROGRESSION_GATES = load_json("config/progression_gates.json")
KINEMATICS = load_json("entities/kinematics.json")["entities"]
WEAPONS_CATALYSTS = load_json("entities/weapons_catalysts.json")
LAWS = load_json("config/laws.json")

TERRAIN_RULES: Dict[str, Dict[str, Any]] = WORLD_CONSTANTS["terrain_rules"]
CHAIN_CURVE: Dict[int, Dict[str, Any]] = {
    item["step"]: item for item in PROGRESSION_GATES["chain_scaling"]
}


def _build_action_pool() -> Dict[str, Dict[str, Any]]:
    pool: Dict[str, Dict[str, Any]] = {}
    for w in WEAPONS_CATALYSTS["weapons_0mp"]:
        pool[w["key"]] = {
            "id": w["id"],
            "name": w["name"],
            "mp": w["mp"],
            "force_N": w["force_n"],
            "temp_K": w.get("temp_k", 293.0),
            "db": w["db"],
            "spin": w["spin"],
            "agent": w["is_chemical_agent"],
            "tags": w["tags"],
        }
    for c in WEAPONS_CATALYSTS["base_catalysts"]:
        pool[c["key"]] = {
            "id": c["id"],
            "name": c["name"],
            "mp": c["mp"],
            "force_N": c.get("force_n", 0),
            "temp_K": c.get("temp_k", 293.0),
            "db": c["db"],
            "spin": c["spin"],
            "agent": c["is_chemical_agent"],
            "tags": c["tags"],
        }
    for ac in WEAPONS_CATALYSTS["amplified_combos"]:
        pool[ac["key"]] = {
            "id": ac["id"],
            "name": ac["name"],
            "mp": ac["mp"],
            "force_N": ac["force_n"],
            "temp_K": ac["temp_k"],
            "db": ac["db"],
            "spin": ac["spin"],
            "agent": ac["is_chemical_agent"],
            "tags": [ac["status"]],
        }
    return pool


ACTION_POOL: Dict[str, Dict[str, Any]] = _build_action_pool()


@dataclass
class ElementProjectile:
    projectile_id: str
    element: str
    x: float
    y: float
    z: float
    radius_m: float
    temperature_k: float
    force_n: float


def resolve_projectile_collision(
    first: ElementProjectile,
    second: ElementProjectile,
) -> Optional[Dict[str, Any]]:
    distance = (first.x - second.x) ** 2 + (first.y - second.y) ** 2 + (first.z - second.z) ** 2
    if distance > (first.radius_m + second.radius_m) ** 2:
        return None

    for extinguish in LAWS.get("projectile_extinguish", []):
        elements = extinguish.get("elements", [])
        if set(elements) != {first.element, second.element}:
            continue

        weaker = min(first.force_n, second.force_n)
        stronger = max(first.force_n, second.force_n)
        ratio = stronger / weaker if weaker > 0 else (float("inf") if stronger > 0 else 1.0)

        if ratio < float(extinguish.get("destroy_below_ratio", 1.5)):
            return {"outcome": "extinguished_both", "projectiles": []}
        if ratio >= float(extinguish.get("survive_at_ratio", 2.0)):
            survivor = first if first.force_n >= second.force_n else second
            survivor_output = survivor.force_n * float(extinguish.get("survivor_output_multiplier", 0.8))
            return {
                "outcome": "survivor",
                "projectiles": [{
                    "projectile_id": survivor.projectile_id,
                    "element": survivor.element,
                    "x": survivor.x,
                    "y": survivor.y,
                    "z": survivor.z,
                    "radius_m": survivor.radius_m,
                    "temperature_k": survivor.temperature_k,
                    "force_n": survivor_output,
                    "color_hex": "#F97316" if survivor.element == "fire" else "#38BDF8",
                }],
            }
        return {"outcome": "pass_through", "projectiles": [first.projectile_id, second.projectile_id]}

    for law in LAWS.get("projectile_fusions", []):
        elements = law.get("elements", [])
        if set(elements) != {first.element, second.element}:
            continue

        if law.get("scaling") == "multiplicative":
            temperature = (
                (first.temperature_k * second.temperature_k) ** 0.5
                * float(law.get("temperature_factor", 1.0))
            )
        else:
            temperature = first.temperature_k + second.temperature_k
        temperature += float(law.get("temperature_offset_k", 0.0))

        if temperature < 2200:
            color = "#FDE047" if temperature >= 1550 else "#F97316"
        elif temperature <= 4500:
            color = "#F8FAFC"
        elif temperature >= 8000:
            color = "#C084FC"
        else:
            color = "#38BDF8"

        return {
            "projectile_id": f"{first.projectile_id}+{second.projectile_id}",
            "element": law["result_element"],
            "x": (first.x + second.x) * 0.5,
            "y": (first.y + second.y) * 0.5,
            "z": (first.z + second.z) * 0.5,
            "radius_m": max(first.radius_m, second.radius_m),
            "temperature_k": temperature,
            "force_n": (first.force_n + second.force_n) * float(law.get("force_factor", 1.0)),
            "color_hex": color,
        }
    return None


@dataclass
class ActionStep:
    action_id: str
    timestamp_s: float
    voxel_coord: Tuple[int, int, int]  # (x, y, z) in 1.5m grid units
    spin_polarity: str
    mp_cost: float
    base_force_N: float
    temp_K: float
    db: int
    is_chemical_agent: bool = False


def evaluate_permutation(
    steps: List[ActionStep],
    max_mp: float = PROGRESSION_GATES["mc_hard_caps"]["disciplined_max_mp"],
    terrain: str = "open_courtyard",
) -> Dict[str, Any]:
    if not steps:
        return {
            "valid_disciplined_sequence": False,
            "agent_stacking_triggered": False,
            "total_mp_spent": 0.0,
            "remaining_mp": round(max_mp, 2),
            "window_duration_s": 0.0,
            "chain_tier": "None",
            "damage_multiplier": 1.0,
            "peak_force_N": 0.0,
            "peak_temp_K": WORLD_CONSTANTS["engine_standards"]["ambient_temp_k"],
            "peak_acoustic_db": 52,
            "violations": ["EMPTY_SEQUENCE: At least 1 action step is required."],
        }

    env = TERRAIN_RULES.get(terrain, TERRAIN_RULES["open_courtyard"])
    total_mp = sum(s.mp_cost for s in steps)
    duration_s = steps[-1].timestamp_s - steps[0].timestamp_s if len(steps) > 1 else 0.0

    # Check for Agent-Stacking: >1 chemical agent deployed in same voxel within <0.25s
    agent_voxels: Dict[Tuple[int, int, int], List[float]] = {}
    agent_stacking_detected = False
    violation_thresh = WORLD_CONSTANTS["engine_standards"]["agent_stacking_violation_threshold_s"]
    for s in steps:
        if s.is_chemical_agent:
            times = agent_voxels.setdefault(s.voxel_coord, [])
            if any(abs(s.timestamp_s - t) < violation_thresh for t in times):
                agent_stacking_detected = True
            times.append(s.timestamp_s)

    violations: List[str] = []
    max_chain_length = PROGRESSION_GATES["mc_hard_caps"]["max_chain_length"]
    if len(steps) > max_chain_length:
        violations.append(
            f"CHAIN_LENGTH_EXCEEDED: {len(steps)} steps exceeds player limit {max_chain_length}."
        )

    dmg_mult = 1.0
    impulse_mult = 1.0
    for index, step in enumerate(steps):
        if index == 0:
            first_curve = CHAIN_CURVE.get(1, CHAIN_CURVE[1])
            dmg_mult = first_curve["dmg_mult"]
            impulse_mult = first_curve["impulse_mult"]
            continue

        step_curve = CHAIN_CURVE.get(index + 1)
        if step_curve is None:
            last_step = max(CHAIN_CURVE)
            last = CHAIN_CURVE[last_step]
            previous = CHAIN_CURVE[last_step - 1]
            extra = index + 1 - last_step
            step_curve = {
                "dmg_mult": last["dmg_mult"] + extra * (last["dmg_mult"] - previous["dmg_mult"]),
                "impulse_mult": last["impulse_mult"] + extra * (last["impulse_mult"] - previous["impulse_mult"]),
            }

        previous_spin = steps[index - 1].spin_polarity
        current_spin = step.spin_polarity
        if previous_spin != "0-Spin" and current_spin != "0-Spin":
            dmg_mult *= step_curve["dmg_mult"]
            impulse_mult *= step_curve["impulse_mult"]
        else:
            dmg_mult += step_curve["dmg_mult"] - 1.0
            impulse_mult += step_curve["impulse_mult"] - 1.0

    dmg_mult *= 1.95 if agent_stacking_detected else 1.0

    peak_db = max(s.db for s in steps) + (55 if agent_stacking_detected else 0)
    peak_temp_K = max(s.temp_K for s in steps)
    peak_force_N = max(s.base_force_N for s in steps) * impulse_mult

    if total_mp > max_mp:
        violations.append(
            f"MP_BURNOUT: Cost {total_mp:.2f} MP exceeds {max_mp:.2f} MP ceiling."
        )
    combo_window = WORLD_CONSTANTS["engine_standards"]["combo_window_s"]
    if duration_s > combo_window:
        violations.append(
            f"COMBO_WINDOW_EXPIRED: {duration_s:.2f}s exceeds {combo_window:.1f}s sequential window."
        )
    if agent_stacking_detected:
        violations.append(
            "AGENT_STACKING_VIOLATION: Simultaneous multi-agent voxel overlap triggers unpinned supersonic overload."
        )
    collapse_db = WORLD_CONSTANTS["engine_standards"]["acoustic_caps_db"]["supersonic_collapse_threshold"]
    if peak_db >= collapse_db:
        violations.append(
            f"STRUCTURAL_COLLAPSE_RISK (85%): {peak_db} dB supersonic shockwave threatens y=-3.6m basement."
        )
    elif peak_db > env["max_safe_db"]:
        violations.append(
            f"TERRAIN_ACOUSTIC_EXCEEDED: {peak_db} dB exceeds {terrain} safe cap ({env['max_safe_db']} dB)."
        )

    return {
        "valid_disciplined_sequence": len(violations) == 0,
        "agent_stacking_triggered": agent_stacking_detected,
        "total_mp_spent": round(total_mp, 2),
        "remaining_mp": round(max_mp - total_mp, 2),
        "window_duration_s": round(duration_s, 2),
        "chain_tier": CHAIN_CURVE.get(len(steps), CHAIN_CURVE[max(CHAIN_CURVE)])["tier"] if len(steps) <= len(CHAIN_CURVE) else "Extended Chain",
        "damage_multiplier": round(dmg_mult, 2),
        "peak_force_N": round(peak_force_N, 1),
        "peak_temp_K": peak_temp_K,
        "peak_acoustic_db": peak_db,
        "violations": violations,
    }


def generate_tactical_permutation(
    target_archetype: str,
    terrain: str = "open_courtyard",
    available_mp: float = 14.5,
    desired_steps: int = 5,
) -> Dict[str, Any]:
    """
    Synthesizes a legal, physics-compliant permutation tailored to enemy archetype,
    terrain acoustic limits, and remaining MP budget.
    """
    env = TERRAIN_RULES.get(terrain, TERRAIN_RULES["open_courtyard"])
    blueprints = {
        "Blitz_Samurai": ["W3_KNIFE", "C4_OIL_MIST", "C1_WIND", "AC5_HELM_POP", "W1_STAFF"],
        "Overwatch_Sniper": ["C4_OIL_MIST", "AC9_RUPERT", "W5_SLING", "C3_POISON", "C1_WIND"],
        "Aerial_Arch_Mage": ["AC9_RUPERT", "C9_HORN", "C5_ION_MIST", "C2_SPARK", "W1_STAFF"],
        "Stationary_Mage": ["C3_POISON", "C1_WIND", "C4_OIL_MIST", "AC5_HELM_POP", "W2_MACE"],
        "Armored_Vanguard": ["C1_WIND", "AC1_BLUE_FLAME", "W5_SLING", "W1_STAFF", "W2_MACE"],
        "Kariya_Pierrot_Boss": [
            "W3_KNIFE",
            "C6_SHAVINGS",
            "C5_ION_MIST",
            "C1_WIND",
            "AC1_BLUE_FLAME",
            "C2_SPARK",
            "AC8_PLASMA",
        ],
    }

    max_chain_length = PROGRESSION_GATES["mc_hard_caps"]["max_chain_length"]
    raw_keys = blueprints.get(target_archetype, blueprints["Armored_Vanguard"])[: max(1, min(max_chain_length, desired_steps))]
    sequence: List[Dict[str, Any]] = []
    action_steps: List[ActionStep] = []
    spent_mp = 0.0
    current_time = 0.0
    last_agent_time = -1.0
    min_spacing = WORLD_CONSTANTS["engine_standards"]["agent_stacking_min_spacing_s"]

    for idx, key in enumerate(raw_keys, start=1):
        action = ACTION_POOL[key].copy()

        # Terrain acoustic safety override (prevents basement/corridor collapse)
        if action["db"] > env["max_safe_db"]:
            action = ACTION_POOL["AC5_HELM_POP"].copy()

        # MP budget clamp: downgrade to 0 MP physical follow-up if budget is low
        if spent_mp + action["mp"] > available_mp:
            action = ACTION_POOL["W2_MACE"].copy() if idx % 2 == 0 else ACTION_POOL["W1_STAFF"].copy()

        # Enforce >= 0.35s spacing between chemical agents to prevent Agent-Stacking
        if action["agent"]:
            if last_agent_time >= 0 and (current_time - last_agent_time) < min_spacing:
                current_time = round(last_agent_time + 0.40, 2)
            last_agent_time = current_time

        step_dict = {
            "step": idx,
            "timestamp_s": round(current_time, 2),
            "action_id": action["id"],
            "name": action["name"],
            "mp_cost": action["mp"],
            "spin_polarity": action["spin"],
            "force_N": action["force_N"],
            "temp_K": action["temp_K"],
            "db": action["db"],
            "is_chemical_agent": action["agent"],
        }
        sequence.append(step_dict)
        action_steps.append(
            ActionStep(
                action_id=action["id"],
                timestamp_s=step_dict["timestamp_s"],
                voxel_coord=(0, 0, 0),
                spin_polarity=action["spin"],
                mp_cost=action["mp"],
                base_force_N=action["force_N"],
                temp_K=action["temp_K"],
                db=action["db"],
                is_chemical_agent=action["agent"],
            )
        )
        spent_mp += action["mp"]
        current_time += 0.95  # Keeps even a 7-step chain (~5.7s) inside the 8.0s window

    validation = evaluate_permutation(action_steps, max_mp=available_mp, terrain=terrain)
    return {
        "target_archetype": target_archetype,
        "terrain": terrain,
        "max_safe_db": env["max_safe_db"],
        "total_mp_spent": validation["total_mp_spent"],
        "remaining_mp": validation["remaining_mp"],
        "total_duration_s": validation["window_duration_s"],
        "step_count": len(sequence),
        "chain_tier": validation["chain_tier"],
        "damage_multiplier": validation["damage_multiplier"],
        "peak_force_N": validation["peak_force_N"],
        "peak_temp_K": validation["peak_temp_K"],
        "peak_acoustic_db": validation["peak_acoustic_db"],
        "valid_disciplined_sequence": validation["valid_disciplined_sequence"],
        "agent_stacking_violation": validation["agent_stacking_triggered"],
        "violations": validation["violations"],
        "generated_steps": sequence,
    }


@dataclass
class VoxelState:
    temp_K: float = 293.0
    opacity: float = 0.0  # 0.0 to 1.0
    poison_mol_m3: float = 0.0
    acoustic_db: int = 50
    acoustic_hz: int = 0
    is_brittle_chilled: bool = False
    has_rupert_trap: bool = False
    elevation_y_m: float = 0.0


def evaluate_ai_counter_state(
    archetype: str, voxel: VoxelState, hit_combo_count: int = 0
) -> Dict[str, Any]:
    """Evaluates enemy AI state transitions based on current 1.5m^3 voxel telemetry."""
    if archetype == "Overwatch_Sniper":
        if voxel.opacity > WORLD_CONSTANTS["engine_standards"]["sniper_laser_occlusion_opacity"]:
            return {
                "state": "LASER_LOCK_BROKEN",
                "action": "Drain 2.2s lock meter; reposition along +4.4m balcony",
                "threat_level": "NEUTRALIZED",
            }
        return {
            "state": "ACQUIRING_TARGET",
            "action": "2.2s continuous LoS raycast for 56 DMG / 1,900 N slug",
            "threat_level": "HIGH",
        }

    if archetype in ("Aerial_Arch_Mage", "Dragoon_Jumper"):
        if 180 <= voxel.acoustic_hz <= 260 and voxel.acoustic_db >= 115:
            return {
                "state": "HOVER_DISRUPTED_FREEFALL",
                "action": "30.0s ceiling broken; 1.2x-1.6x g snap-off freefall into drop zone",
                "trap_triggered": voxel.has_rupert_trap,
                "trap_effect": (
                    "3,100 N Mach 4.2 shatter + 2.6s adhesive gel root"
                    if voxel.has_rupert_trap
                    else "None"
                ),
                "threat_level": "CRITICAL_VULNERABLE" if voxel.has_rupert_trap else "LOW",
            }
        if voxel.opacity > 0.45 and voxel.elevation_y_m >= 20.0:
            return {
                "state": "VISION_CONES_SEVERED",
                "action": "Buoyancy plume blinds aerial targeting; forced vertical descent",
                "threat_level": "LOW",
            }
        return {
            "state": "AERIAL_SUPERIORITY",
            "action": "Maintain 14-40m altitude; execute Air-Kick Pulse / ranged volley",
            "threat_level": "HIGH",
        }

    if archetype == "Stationary_Mage":
        if voxel.poison_mol_m3 >= 0.85 and voxel.elevation_y_m <= -3.0:
            return {
                "state": "LEYLINE_RING_CONTAMINATED",
                "action": "Heavy poison sank into -3.6m basement node; casting interrupted",
                "threat_level": "NEUTRALIZED",
            }
        return {
            "state": "CASTING_BARRIER",
            "action": "Maintain 5.2m anchored ring (110 HP Rune Barrier)",
            "threat_level": "MEDIUM",
        }

    if archetype == "Armored_Vanguard":
        if voxel.is_brittle_chilled:
            return {
                "state": "BRITTLE_SHATTER_PRIMED",
                "action": "1.40 GPa thermal shock active; vulnerable to 2.5x Charged Staff shatter",
                "threat_level": "CRITICAL_VULNERABLE",
            }
        if voxel.temp_K >= 850.0:
            return {
                "state": "ARMOR_SUPERHEATED",
                "action": "850 K heated state active (7.0s); ready for 268 K KNO3 quench",
                "threat_level": "MEDIUM",
            }
        return {
            "state": "ADVANCE",
            "action": "293 K plate armor intact; advancing",
            "threat_level": "HIGH",
        }

    if archetype == "Blitz_Samurai":
        if hit_combo_count >= 4:
            return {
                "state": "CRIT_THRESHOLD_REACHED",
                "action": "4-hit Iai Flush Lunge crit ready (26.7 m/s, 1,150 N)",
                "threat_level": "CRITICAL",
            }
        return {
            "state": "RUSHING",
            "action": f"Closing distance ({hit_combo_count}/4 hits)",
            "threat_level": "HIGH",
        }

    return {
        "state": "STRAFE",
        "action": "Slide-Flank 14.0 m/s active",
        "threat_level": "MEDIUM",
    }


def export_ue5_datatables(out_dir: Optional[Path] = None) -> List[Path]:
    """Exports Unreal Engine 5 DataTable CSVs with cm-scaled spatial dimensions."""
    target_dir = out_dir or (REPO_ROOT / "unreal_engine")
    target_dir.mkdir(parents=True, exist_ok=True)
    cm_scale = WORLD_CONSTANTS["engine_standards"]["ue5_cm_per_m"]
    written: List[Path] = []

    # 1. DT_EntitiesKinematics.csv
    ent_path = target_dir / "DT_EntitiesKinematics.csv"
    with open(ent_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Name", "DisplayName", "Role", "CapsuleHalfHeight_cm", "CapsuleRadius_cm",
            "Mass_kg", "WalkSpeed_cm_s", "SprintSpeed_cm_s", "ElevationY_cm",
        ])
        for key, ent in KINEMATICS.items():
            writer.writerow([
                key,
                ent["name"],
                ent["role"],
                round(ent["capsule_h_m"] * 0.5 * cm_scale, 1),
                round(ent["capsule_r_m"] * cm_scale, 1),
                ent["mass_kg"],
                round(ent["walk_m_s"] * cm_scale, 1),
                round(ent.get("sprint_m_s", 0.0) * cm_scale, 1),
                round(ent.get("elevation_y_m", 0.0) * cm_scale, 1),
            ])
    written.append(ent_path)

    # 2. DT_SpinPolarities.csv
    spin_path = target_dir / "DT_SpinPolarities.csv"
    with open(spin_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Name", "DisplayName", "Omega_rad_s", "TangentialSpeed_cm_s",
            "DeltaP_Pa", "KarmanFreq_Hz", "PrimaryHex", "Effect",
        ])
        for key, sp in SPIN_MATRIX.items():
            dp = sp["delta_p_pa"]
            dp_val = dp[0] if isinstance(dp, list) else dp
            writer.writerow([
                key,
                sp["name"],
                "|".join(str(x) for x in sp["omega_rad_s"]),
                round(sp["v_theta_m_s"] * cm_scale, 1),
                dp_val,
                sp["karman_freq_hz"],
                sp["hex"][0],
                sp["effect"],
            ])
    written.append(spin_path)

    # 3. DT_WeaponsCatalysts.csv
    wc_path = target_dir / "DT_WeaponsCatalysts.csv"
    with open(wc_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Name", "ID", "Category", "DisplayName", "MP_Cost", "Force_N",
            "Temp_K", "Acoustic_dB", "SpinPolarity", "IsChemicalAgent",
        ])
        for w in WEAPONS_CATALYSTS["weapons_0mp"]:
            writer.writerow([
                w["key"], w["id"], "Weapon_0MP", w["name"], w["mp"], w["force_n"],
                w.get("temp_k", 293.0), w["db"], w["spin"], w["is_chemical_agent"],
            ])
        for c in WEAPONS_CATALYSTS["base_catalysts"]:
            writer.writerow([
                c["key"], c["id"], "Base_Catalyst", c["name"], c["mp"], c.get("force_n", 0),
                c.get("temp_k", 293.0), c["db"], c["spin"], c["is_chemical_agent"],
            ])
        for ac in WEAPONS_CATALYSTS["amplified_combos"]:
            writer.writerow([
                ac["key"], ac["id"], "Amplified_Combo", ac["name"], ac["mp"], ac["force_n"],
                ac["temp_k"], ac["db"], ac["spin"], ac["is_chemical_agent"],
            ])
    written.append(wc_path)

    return written


if __name__ == "__main__":
    exported = export_ue5_datatables()
    print(f"Exported {len(exported)} UE5 DataTables.")
    sample = generate_tactical_permutation("Armored_Vanguard", terrain="basement_y_neg3_6", available_mp=14.5, desired_steps=5)
    print(json.dumps(sample, indent=2))
`````

### godot_addon/addons/pragmatist_3d/core/pragmatist_core.gd

`````gdscript
extends Node
## Autoload singleton exposing canonical Pragmatist 3D parameters in Godot 4.
## Unit convention: 1.0 Godot unit = 1.0 meter (identical to canonical SI JSON).

const DATA_DIR := "res://addons/pragmatist_3d/data/"

var world_constants: Dictionary = {}
var spin_polarities: Dictionary = {}
var progression_gates: Dictionary = {}
var kinematics: Dictionary = {}
var weapons_catalysts: Dictionary = {}
var action_pool: Dictionary = {}
var chain_curve: Dictionary = {}
var html_pages: Array[Dictionary] = []
var html_visible_text: Array[Dictionary] = []
var html_links: Array[Dictionary] = []
var html_tables: Array[Dictionary] = []
var html_contradictions: Array[Dictionary] = []
var projectile_laws: Dictionary = {}


func _ready() -> void:
	reload_all()


func reload_all() -> void:
	world_constants = _load_json("world_constants.json")
	var spin_doc := _load_json("spin_polarity_matrix.json")
	spin_polarities = spin_doc.get("spin_polarities", {})
	progression_gates = _load_json("progression_gates.json")
	var kin_doc := _load_json("kinematics.json")
	kinematics = kin_doc.get("entities", {})
	weapons_catalysts = _load_json("weapons_catalysts.json")
	projectile_laws = _load_json("laws.json")
	_build_lookup_tables()
	_load_html_data()


func _load_json(filename: String) -> Dictionary:
	var path := DATA_DIR + filename
	if not FileAccess.file_exists(path):
		push_error("PragmatistCore: Missing canonical JSON file: " + path)
		return {}
	var raw := FileAccess.get_file_as_string(path)
	var parsed = JSON.parse_string(raw)
	if typeof(parsed) != TYPE_DICTIONARY:
		push_error("PragmatistCore: Invalid JSON dictionary in " + path)
		return {}
	return parsed


func _load_html_data() -> void:
	html_pages.clear()
	html_visible_text.clear()
	html_links.clear()
	html_tables.clear()
	html_contradictions.clear()

	var path := DATA_DIR + "data.json"
	if not FileAccess.file_exists(path):
		push_warning("PragmatistCore: Optional HTML data file missing: " + path)
		return

	var raw := FileAccess.get_file_as_string(path)
	var parsed = JSON.parse_string(raw)
	if typeof(parsed) != TYPE_DICTIONARY:
		push_error("PragmatistCore: Invalid HTML data dictionary in " + path)
		return

	var document: Dictionary = parsed
	var pages: Dictionary = document.get("pages", {})
	for filename in pages:
		var page: Dictionary = pages[filename]
		html_pages.append({
			"file": filename,
			"title": str(page.get("title", "")),
			"headings": page.get("headings", []),
			"links": page.get("links", []),
			"tables": page.get("tables", []),
			"visible_text": page.get("visible_text", []),
		})

		for text in page.get("visible_text", []):
			html_visible_text.append({"file": filename, "text": str(text)})
		for link in page.get("links", []):
			var link_data: Dictionary = link
			html_links.append({"file": filename, "text": str(link_data.get("text", "")), "href": str(link_data.get("href", ""))})
		for table in page.get("tables", []):
			var table_data: Dictionary = table
			html_tables.append({"file": filename, "table": table_data})

	for contradiction in document.get("contradictions", []):
		if typeof(contradiction) == TYPE_DICTIONARY:
			html_contradictions.append(contradiction)


func _build_lookup_tables() -> void:
	action_pool.clear()
	for group_key in ["weapons_0mp", "base_catalysts", "amplified_combos"]:
		for item in weapons_catalysts.get(group_key, []):
			if item.has("key"):
				action_pool[item["key"]] = item
	chain_curve.clear()
	for entry in progression_gates.get("chain_scaling", []):
		chain_curve[int(entry.get("step", 0))] = entry


func get_spin_polarity(polarity_key: String) -> Dictionary:
	return spin_polarities.get(polarity_key, spin_polarities.get("0-Spin", {}))


func get_entity_kinematics(entity_id: String) -> Dictionary:
	return kinematics.get(entity_id, {})


func get_action(action_key: String) -> Dictionary:
	return action_pool.get(action_key, {})


func get_projectile_extinguish(first_element: String, second_element: String) -> Dictionary:
	for law in projectile_laws.get("projectile_extinguish", []):
		var elements: Array = law.get("elements", [])
		if elements.size() == 2 and (
			(elements[0] == first_element and elements[1] == second_element)
			or (elements[0] == second_element and elements[1] == first_element)
		):
			return law
	return {}


func get_projectile_fusion(first_element: String, second_element: String) -> Dictionary:
	for law in projectile_laws.get("projectile_fusions", []):
		var elements: Array = law.get("elements", [])
		if elements.size() == 2 and (
			(elements[0] == first_element and elements[1] == second_element)
			or (elements[0] == second_element and elements[1] == first_element)
		):
			return law
	return {}


func chain_radius(step: int) -> float:
	var scale := get_chain_multiplier(step)
	return 1.4 + float(step) * 0.85 + float(scale.get("aoe_bonus_m", 0.0))


func get_chain_multiplier(step: int) -> Dictionary:
	if step <= 0:
		return {"step": step, "dmg_mult": 1.0, "impulse_mult": 1.0, "aoe_bonus_m": 0.0}
	if chain_curve.has(step):
		return chain_curve[step]

	var highest_step := 0
	for curve_step in chain_curve:
		highest_step = maxi(highest_step, int(curve_step))
	if highest_step <= 0:
		return {"step": step, "dmg_mult": 1.0, "impulse_mult": 1.0, "aoe_bonus_m": 0.0}

	var highest: Dictionary = chain_curve[highest_step]
	var previous: Dictionary = chain_curve.get(maxi(1, highest_step - 1), highest)
	var extra_steps := step - highest_step
	return {
		"step": step,
		"dmg_mult": float(highest.get("dmg_mult", 1.0)) + extra_steps * (float(highest.get("dmg_mult", 1.0)) - float(previous.get("dmg_mult", 1.0))),
		"impulse_mult": float(highest.get("impulse_mult", 1.0)) + extra_steps * (float(highest.get("impulse_mult", 1.0)) - float(previous.get("impulse_mult", 1.0))),
		"aoe_bonus_m": float(highest.get("aoe_bonus_m", 0.0)) + extra_steps * (float(highest.get("aoe_bonus_m", 0.0)) - float(previous.get("aoe_bonus_m", 0.0))),
	}


func evaluate_chain_scaling(action_keys: Array[String]) -> Dictionary:
	var dmg_mult := 1.0
	var impulse_mult := 1.0
	var aoe_bonus_m := 0.0

	for index in range(action_keys.size()):
		var step_scale := get_chain_multiplier(index + 1)
		if index == 0:
			dmg_mult = float(step_scale.get("dmg_mult", 1.0))
			impulse_mult = float(step_scale.get("impulse_mult", 1.0))
			continue

		var previous_action: Dictionary = get_action(action_keys[index - 1])
		var current_action: Dictionary = get_action(action_keys[index])
		var previous_spin := str(previous_action.get("spin", "0-Spin"))
		var current_spin := str(current_action.get("spin", "0-Spin"))
		var synergistic_pair := previous_spin != "0-Spin" and current_spin != "0-Spin"

		if synergistic_pair:
			dmg_mult *= float(step_scale.get("dmg_mult", 1.0))
			impulse_mult *= float(step_scale.get("impulse_mult", 1.0))
			aoe_bonus_m *= 1.0 + float(step_scale.get("aoe_bonus_m", 0.0))
		else:
			dmg_mult += float(step_scale.get("dmg_mult", 1.0)) - 1.0
			impulse_mult += float(step_scale.get("impulse_mult", 1.0)) - 1.0
			aoe_bonus_m += float(step_scale.get("aoe_bonus_m", 0.0))

	return {
		"dmg_mult": dmg_mult,
		"impulse_mult": impulse_mult,
		"aoe_bonus_m": aoe_bonus_m,
	}


func get_terrain_acoustic_cap(terrain_key: String) -> float:
	var terrain_rules: Dictionary = world_constants.get("terrain_rules", {})
	var rule: Dictionary = terrain_rules.get(terrain_key, {})
	return float(rule.get("max_safe_db", 135.0))


func evaluate_sequence(action_keys: Array[String], terrain_key: String = "open_courtyard", max_mp: float = 14.5) -> Dictionary:
	var total_mp := 0.0
	var peak_db := 0.0
	var violations: Array[String] = []
	var cap_db := get_terrain_acoustic_cap(terrain_key)

	for key in action_keys:
		var act := get_action(key)
		if act.is_empty():
			violations.append("Unknown action key: " + key)
			continue
		total_mp += float(act.get("mp", 0.0))
		peak_db = maxf(peak_db, float(act.get("db", 0.0)))

	if total_mp > max_mp:
		violations.append("MP cap exceeded: %.2f > %.2f" % [total_mp, max_mp])
	if peak_db > cap_db:
		violations.append("Acoustic cap exceeded for %s: %.1f dB > %.1f dB" % [terrain_key, peak_db, cap_db])

	var max_chain_length := int(progression_gates.get("mc_hard_caps", {}).get("max_chain_length", 7))
	var reported_chain_step := 1 if action_keys.is_empty() else clampi(action_keys.size(), 1, max_chain_length)
	if action_keys.size() > max_chain_length:
		violations.append("Chain length exceeded: %d > %d" % [action_keys.size(), max_chain_length])

	var chain_keys := action_keys
	if chain_keys.is_empty():
		chain_keys = [""]
	var chain := evaluate_chain_scaling(chain_keys)
	return {
		"valid": violations.is_empty(),
		"total_mp": total_mp,
		"peak_db": peak_db,
		"terrain_cap_db": cap_db,
		"chain_step": reported_chain_step,
		"dmg_mult": float(chain.get("dmg_mult", 1.0)),
		"impulse_mult": float(chain.get("impulse_mult", 1.0)),
		"aoe_bonus_m": float(chain.get("aoe_bonus_m", 0.0)),
		"violations": violations,
	}
`````

### godot_addon/addons/pragmatist_3d/nodes/pragmatist_voxel_grid_3d.gd

`````gdscript
class_name PragmatistVoxelGrid3D
extends Node3D
## Voxel-Lite 1.5m3 Fluid Grid running on the canonical 0.1s simulation tick.

const VOXEL_SIZE_M := 1.5
const FLUID_TICK_S := 0.1
const HEAVY_VAPOR_SINK_M_S := -1.8
const SNIPER_OCCLUSION_THRESHOLD := 0.45
const HEAVY_DENSITY_KG_M3 := 1.25
const BUOYANCY_PHYSICS_THRESHOLD_K := 340.0
const VAPOR_COLUMN_VISUAL_THRESHOLD_K := 650.0
const VISUAL_SHELL_THRESHOLD_K := 2200.0

@export_enum("open_courtyard", "corridor_corner", "basement_y_neg3_6")
var terrain_key: String = "open_courtyard"

var _accum_s: float = 0.0
var cells: Dictionary = {} # Vector3i -> Dictionary
var visual_shell_active: bool = false


func world_to_cell(world_pos: Vector3) -> Vector3i:
	var local_pos := to_local(world_pos)
	return Vector3i(
		floori(local_pos.x / VOXEL_SIZE_M),
		floori(local_pos.y / VOXEL_SIZE_M),
		floori(local_pos.z / VOXEL_SIZE_M)
	)


func is_visual_vapor_column(temp_k: float) -> bool:
	return temp_k >= VAPOR_COLUMN_VISUAL_THRESHOLD_K


func is_visual_shell_active(temp_k: float) -> bool:
	return temp_k > VISUAL_SHELL_THRESHOLD_K


func inject_vapor(world_pos: Vector3, opacity: float, temp_k: float = 293.0, density_kg_m3: float = 1.204) -> void:
	var key := world_to_cell(world_pos)
	var cell: Dictionary = cells.get(key, {"opacity": 0.0, "temp_k": 293.0, "poison": 0.0})
	cell["opacity"] = clampf(float(cell["opacity"]) + opacity, 0.0, 1.0)
	cell["temp_k"] = maxf(float(cell["temp_k"]), temp_k)
	cell["density"] = density_kg_m3
	cells[key] = cell


func _physics_process(delta: float) -> void:
	_accum_s += delta
	while _accum_s >= FLUID_TICK_S:
		_accum_s -= FLUID_TICK_S
		_step_fluid_tick()


func _step_fluid_tick() -> void:
	var next_cells: Dictionary = {}
	for key in cells.keys():
		var cell: Dictionary = cells[key]
		var new_opacity := float(cell["opacity"]) * 0.94
		var new_temp := lerpf(float(cell["temp_k"]), 293.0, 0.08)
		var new_poison := float(cell["poison"]) * 0.96
		visual_shell_active = is_visual_shell_active(new_temp)
		if new_opacity < 0.01 and new_poison < 0.01:
			continue
		var target_key: Vector3i = key
		var density := float(cell.get("density", 1.204))
		if density > HEAVY_DENSITY_KG_M3 and new_temp < BUOYANCY_PHYSICS_THRESHOLD_K:
			# Heavy cold vapor sinks toward basement elevation
			target_key = key + Vector3i(0, -1, 0)
		elif new_temp >= BUOYANCY_PHYSICS_THRESHOLD_K:
			# Buoyant thermal plume rises
			target_key = key + Vector3i(0, 1, 0)
		next_cells[target_key] = {
			"opacity": new_opacity,
			"temp_k": new_temp,
			"poison": new_poison,
			"density": density,
		}
	cells = next_cells


func is_sniper_laser_occluded(world_pos: Vector3) -> bool:
	var cell: Dictionary = cells.get(world_to_cell(world_pos), {})
	return float(cell.get("opacity", 0.0)) >= SNIPER_OCCLUSION_THRESHOLD
`````

### godot_addon/addons/pragmatist_3d/nodes/pragmatist_spin_vortex_3d.gd

`````gdscript
@tool
class_name PragmatistSpinVortex3D
extends Node3D
## 3D Spin Polarity Vortex emitter synced to config/spin_polarity_matrix.json.

@export_enum("0-Spin", "CC", "CCW", "CC+CC", "CCW+CC", "CCW+CCW", "CC+CCW")
var polarity_key: String = "CCW+CC":
	set(value):
		polarity_key = value
		_sync_from_core()

@export_range(0.5, 15.0, 0.1) var radius_m: float = 2.4
@export_range(250.0, 15000.0, 10.0) var temp_k: float = 1920.0
@export_range(0.2, 2.0, 0.05) var equivalence_ratio_phi: float = 1.0
@export var target_material: ShaderMaterial

var omega_rad_s: float = 28.0
var tangential_speed_m_s: float = 31.0
var delta_p_pa: float = -580.0
var karman_freq_hz: float = 20.0
var _elapsed_s: float = 0.0


func _ready() -> void:
	_sync_from_core()


func _sync_from_core() -> void:
	if Engine.is_editor_hint() or not has_node("/root/PragmatistCore"):
		return
	var core := get_node("/root/PragmatistCore")
	var sp: Dictionary = core.get_spin_polarity(polarity_key)
	if sp.is_empty():
		return
	var omegas = sp.get("omega_rad_s", [0.0])
	omega_rad_s = float(omegas[0]) if omegas is Array and not omegas.is_empty() else float(omegas)
	tangential_speed_m_s = float(sp.get("v_theta_m_s", 0.0))
	var dp = sp.get("delta_p_pa", 0.0)
	delta_p_pa = float(dp[0]) if dp is Array and not dp.is_empty() else float(dp)
	karman_freq_hz = float(sp.get("karman_freq_hz", 6.0))


func _process(delta: float) -> void:
	_elapsed_s += delta
	rotate_y(omega_rad_s * delta * 0.15)
	if target_material != null:
		target_material.set_shader_parameter("u_temp_k", temp_k)
		target_material.set_shader_parameter("u_phi", equivalence_ratio_phi)
		target_material.set_shader_parameter("u_delta_p", delta_p_pa)
		target_material.set_shader_parameter("u_karman_hz", karman_freq_hz)


func sample_force_at_point(world_pos: Vector3) -> Vector3:
	var offset := world_pos - global_position
	var dist := offset.length()
	if dist <= 0.001 or dist > radius_m:
		return Vector3.ZERO
	var radial := offset / dist
	var tangent := Vector3(-radial.z, 0.0, radial.x).normalized()
	var falloff := 1.0 - (dist / radius_m)
	var radial_sign := -1.0 if delta_p_pa < 0.0 else 1.0
	return (tangent * tangential_speed_m_s + radial * (absf(delta_p_pa) * 0.02 * radial_sign)) * falloff
`````

### godot_addon/addons/pragmatist_3d/nodes/projectile_collision.gd

`````gdscript
class_name PragmatistProjectileCollision
extends Node

const HEAD_ON_DEGREES := 30.0
const OBBLIQUE_MAX_DEGREES := 90.0

static func angle_degrees(first_velocity: Vector3, second_velocity: Vector3) -> float:
	if first_velocity.length_squared() <= 0.001 or second_velocity.length_squared() <= 0.001:
		return 0.0
	var direction_a := first_velocity.normalized()
	var direction_b := second_velocity.normalized()
	return rad_to_deg(acos(clampf(direction_a.dot(direction_b), -1.0, 1.0)))


static func temperature_color(temperature_k: float) -> String:
	if temperature_k < 2200.0:
		return "#FDE047" if temperature_k >= 1550.0 else "#F97316"
	if temperature_k <= 4500.0:
		return "#F8FAFC"
	return "#C084FC" if temperature_k > 8000.0 else "#38BDF8"


static func resolve(first: Dictionary, second: Dictionary, laws: Dictionary) -> Dictionary:
	var first_position := first.get("position", Vector3.ZERO)
	var second_position := second.get("position", Vector3.ZERO)
	var combined_radius := float(first.get("radius_m", 0.0)) + float(second.get("radius_m", 0.0))
	if first_position.distance_to(second_position) > combined_radius:
		return {"outcome": "pass_through", "projectiles": [first, second]}

	var first_velocity := first.get("velocity", Vector3.ZERO)
	var second_velocity := second.get("velocity", Vector3.ZERO)
	var angle := angle_degrees(first_velocity, second_velocity)
	var first_output := float(first.get("temperature_k", 293.0)) * float(first.get("mass_kg", 1.0))
	var second_output := float(second.get("temperature_k", 293.0)) * float(second.get("mass_kg", 1.0))
	var weaker_output := minf(first_output, second_output)
	var stronger_output := maxf(first_output, second_output)
	var ratio := stronger_output / weaker_output if weaker_output > 0.001 else 999.0

	if angle <= HEAD_ON_DEGREES:
		if ratio < 1.5:
			return {"outcome": "destroyed", "projectiles": []}
		if ratio >= 2.0:
			var survivor: Dictionary = first if first_output >= second_output else second
			survivor["output"] = float(survivor.get("output", survivor.get("force_n", 1.0))) * 0.8
			return {"outcome": "survivor", "projectiles": [survivor]}
		return {"outcome": "pass_through", "projectiles": [first, second]}

	if angle > OBBLIQUE_MAX_DEGREES:
		return {"outcome": "pass_through", "projectiles": [first, second]}

	var first_element := str(first.get("element", "neutral"))
	var second_element := str(second.get("element", "neutral"))
	for law in laws.get("projectile_fusions", []):
		var elements: Array = law.get("elements", [])
		if elements.size() == 2 and (
			(elements[0] == first_element and elements[1] == second_element)
			or (elements[0] == second_element and elements[1] == first_element)
		):
			var temperature: float
			if law.get("scaling", "additive") == "multiplicative":
				temperature = sqrt(first_output * second_output) * float(law.get("temperature_factor", 1.0))
			else:
				temperature = float(first.get("temperature_k", 293.0)) + float(second.get("temperature_k", 293.0))
			temperature += float(law.get("temperature_offset_k", 0.0))
			var merged := {
				"element": str(law.get("result_element", "neutral")),
				"position": (first_position + second_position) * 0.5,
				"velocity": (first_velocity + second_velocity) * 0.5,
				"temperature_k": temperature,
				"mass_kg": float(first.get("mass_kg", 1.0)) + float(second.get("mass_kg", 1.0)),
				"radius_m": maxf(float(first.get("radius_m", 0.0)), float(second.get("radius_m", 0.0))),
				"color_hex": temperature_color(temperature),
			}
			return {"outcome": "fused", "projectiles": [merged]}

	var deflected_first := first.duplicate(true)
	var deflected_second := second.duplicate(true)
	deflected_first["velocity"] = first_velocity.rotated(Vector3.UP, deg_to_rad(45.0))
	deflected_second["velocity"] = second_velocity.rotated(Vector3.UP, deg_to_rad(-45.0))
	return {"outcome": "deflected", "projectiles": [deflected_first, deflected_second]}
`````

### simulations/pragmatist_3d_studio.html

`````html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>THE PRAGMATIST 3D — Volumetric Physics, QGP &amp; Parameter Studio</title>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    :root {
      --bg: #040710;
      --panel: rgba(10, 16, 30, 0.92);
      --card: rgba(15, 23, 42, 0.88);
      --border: rgba(56, 189, 248, 0.22);
      --text: #e2e8f0;
      --muted: #94a3b8;
      --cyan: #38bdf8;
      --amber: #f97316;
      --purple: #c084fc;
      --red: #fb7185;
      --green: #4ade80;
    }
    html, body {
      width: 100%; height: 100%;
      background: var(--bg); color: var(--text);
      font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
      overflow: hidden;
    }
    #app { display: flex; width: 100%; height: 100vh; height: 100dvh; }
    #viewport-wrap {
      flex: 1; position: relative; min-width: 0;
      background: radial-gradient(circle at 50% 45%, #0c1428 0%, #040710 75%);
      overflow: hidden;
    }
    #three-canvas { width: 100%; height: 100%; display: block; cursor: grab; }
    #three-canvas:active { cursor: grabbing; }

    /* Top Telemetry HUD */
    #top-hud {
      position: absolute; top: 12px; left: 12px; right: 12px;
      display: flex; justify-content: space-between; align-items: flex-start;
      gap: 8px; pointer-events: none; flex-wrap: wrap;
    }
    .hud-group { display: flex; gap: 8px; flex-wrap: wrap; }
    .hud-card {
      pointer-events: auto;
      background: var(--panel); border: 1px solid var(--border);
      border-radius: 8px; padding: 7px 11px; backdrop-filter: blur(8px);
      min-width: 122px;
    }
    .hud-label { font-size: 9px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }
    .hud-val { font-size: 14px; font-weight: 700; color: var(--cyan); margin-top: 2px; font-variant-numeric: tabular-nums; }
    .hud-sub { font-size: 10px; color: #cbd5e1; margin-top: 1px; }

    .top-actions { display: flex; gap: 6px; pointer-events: auto; flex-wrap: wrap; }
    .pill-btn {
      background: var(--panel); border: 1px solid var(--border); color: var(--text);
      border-radius: 999px; padding: 6px 11px; font-size: 11px; font-weight: 600;
      cursor: pointer; backdrop-filter: blur(8px); transition: all 0.15s ease;
    }
    .pill-btn:hover { border-color: var(--cyan); background: rgba(20, 32, 58, 0.96); }
    .pill-btn.active { border-color: var(--cyan); background: rgba(56, 189, 248, 0.2); color: #f8fafc; }

    /* Bottom Oscilloscope & Stage Bar */
    #bottom-overlay {
      position: absolute; bottom: 12px; left: 12px; right: 12px;
      display: flex; justify-content: space-between; align-items: flex-end;
      gap: 10px; pointer-events: none;
    }
    .scope-card {
      pointer-events: auto; width: 200px; height: 84px;
      background: rgba(7, 12, 24, 0.86); border: 1px solid var(--border);
      border-radius: 8px; padding: 6px 8px; backdrop-filter: blur(8px);
      display: flex; flex-direction: column; gap: 4px;
    }
    .scope-head { display: flex; justify-content: space-between; font-size: 9.5px; font-weight: 600; color: var(--muted); }
    .scope-canvas { width: 100%; flex: 1; display: block; }
    .center-readout {
      pointer-events: auto; background: rgba(7, 12, 24, 0.88);
      border: 1px solid var(--border); border-radius: 999px;
      padding: 6px 14px; font-size: 11px; font-family: ui-monospace, monospace;
      color: #cbd5e1; text-align: center; backdrop-filter: blur(8px);
    }

    /* Right Studio Sidebar */
    #sidebar {
      width: 410px; max-width: 100%; background: #0a101e;
      border-left: 1px solid var(--border);
      display: flex; flex-direction: column; overflow: hidden;
    }
    .studio-header {
      padding: 12px 14px 10px; border-bottom: 1px solid var(--border);
      display: flex; justify-content: space-between; align-items: center;
    }
    .studio-header h1 { font-size: 12px; letter-spacing: 0.09em; text-transform: uppercase; color: var(--cyan); }
    .studio-header span { font-size: 10px; color: var(--green); font-weight: 600; }

    .tab-bar {
      display: grid; grid-template-columns: repeat(4, 1fr);
      border-bottom: 1px solid var(--border); background: #070b14;
    }
    .tab-btn {
      background: transparent; border: none; border-bottom: 2px solid transparent;
      color: var(--muted); padding: 9px 4px; font-size: 11px; font-weight: 600;
      cursor: pointer; transition: all 0.15s;
    }
    .tab-btn:hover { color: var(--text); }
    .tab-btn.active { color: var(--cyan); border-bottom-color: var(--cyan); background: rgba(56, 189, 248, 0.08); }

    .tab-content { flex: 1; overflow-y: auto; padding: 12px 14px; display: none; flex-direction: column; gap: 12px; }
    .tab-content.active { display: flex; }

    .sec-title {
      font-size: 10px; letter-spacing: 0.08em; text-transform: uppercase;
      color: var(--muted); border-bottom: 1px solid rgba(148, 163, 184, 0.16);
      padding-bottom: 4px; display: flex; justify-content: space-between;
    }
    .btn-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
    .btn {
      background: #131c31; color: var(--text); border: 1px solid #26344f;
      border-radius: 6px; padding: 7px 9px; font-size: 11px; font-weight: 600;
      cursor: pointer; text-align: left; transition: all 0.12s;
    }
    .btn:hover { border-color: var(--cyan); background: #1a2744; }
    .btn.full { grid-column: span 2; }
    .btn.active { border-color: var(--cyan); background: rgba(56, 189, 248, 0.18); color: #f8fafc; }
    .btn.danger { border-left: 3px solid var(--red); color: #fecaca; }
    .btn.danger:hover { background: #3b0d18; border-color: var(--red); }
    .btn.primary { background: linear-gradient(90deg, #1d4ed8, #0284c7); border-color: var(--cyan); text-align: center; color: #fff; }
    .btn.export { background: #064e3b; border-color: #10b981; color: #a7f3d0; text-align: center; }

    .ctrl-group { display: flex; flex-direction: column; gap: 4px; }
    .ctrl-label { display: flex; justify-content: space-between; font-size: 11px; color: var(--muted); }
    .ctrl-label strong { color: var(--text); font-variant-numeric: tabular-nums; }
    input[type="range"] { width: 100%; accent-color: var(--cyan); cursor: pointer; }
    select {
      width: 100%; background: #131c31; color: var(--text);
      border: 1px solid #26344f; border-radius: 6px; padding: 6px 8px;
      font-size: 11px; cursor: pointer;
    }

    .ai-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
    .ai-box {
      background: #131c31; border-radius: 6px; padding: 7px 8px;
      border-left: 3px solid #64748b; font-size: 10px; line-height: 1.35;
    }
    .ai-head { display: flex; justify-content: space-between; font-weight: 700; margin-bottom: 2px; }
    .badge { padding: 1px 5px; border-radius: 3px; font-size: 8.5px; font-weight: 700; }
    .badge-ok { background: #064e3b; color: #34d399; }
    .badge-warn { background: #78350f; color: #fbbf24; }
    .badge-crit { background: #7f1d1d; color: #fca5a5; }

    .log-box {
      background: #050914; border: 1px solid #1e293b; border-radius: 6px;
      padding: 8px; font-size: 10px; font-family: ui-monospace, monospace;
      color: var(--muted); max-height: 150px; overflow-y: auto; line-height: 1.45;
    }
    .log-line { border-bottom: 1px dashed #0f172a; padding: 2px 0; }

    .validator-card {
      background: #0d1526; border: 1px solid #26344f; border-radius: 6px;
      padding: 9px; font-size: 11px; display: flex; flex-direction: column; gap: 4px;
    }
    .data-table { width: 100%; border-collapse: collapse; font-size: 10px; }
    .data-table th, .data-table td { padding: 5px 6px; border-bottom: 1px solid #1e293b; text-align: left; }
    .data-table th { color: var(--cyan); font-weight: 600; }

    /* Modal */
    #modal {
      display: none; position: fixed; inset: 0; background: rgba(2, 6, 23, 0.85);
      z-index: 50; align-items: center; justify-content: center; padding: 20px;
    }
    #modal-card {
      background: #0f172a; border: 1px solid var(--cyan); border-radius: 10px;
      width: 720px; max-width: 95vw; max-height: 85vh;
      display: flex; flex-direction: column; padding: 16px; gap: 10px;
    }
    #modal-text {
      flex: 1; min-height: 320px; background: #020617; color: var(--cyan);
      border: 1px solid #1e293b; border-radius: 6px; padding: 10px;
      font-family: ui-monospace, monospace; font-size: 11px; resize: none;
    }

    @media (max-width: 900px) {
      #app { flex-direction: column; }
      #viewport-wrap { height: 52vh; }
      #sidebar { width: 100%; height: 48vh; border-left: none; border-top: 1px solid var(--border); }
      .scope-card { display: none; }
    }
  </style>
</head>
<body>
<div id="app">
  <div id="viewport-wrap">
    <canvas id="three-canvas"></canvas>

    <div id="top-hud">
      <div class="hud-group">
        <div class="hud-card">
          <div class="hud-label">MC Mana Pool (Cap 14.5)</div>
          <div class="hud-val" id="hud-mp">14.50 / 14.5 MP</div>
          <div class="hud-sub" id="hud-mp-sub">Disciplined Mode</div>
        </div>
        <div class="hud-card">
          <div class="hud-label">4-7 Step Chain (8.0s)</div>
          <div class="hud-val" id="hud-chain">Step 0 (1.00x)</div>
          <div class="hud-sub" id="hud-chain-sub">Window: 0.00s</div>
        </div>
        <div class="hud-card">
          <div class="hud-label">Core Thermodynamics</div>
          <div class="hud-val" id="hud-temp">1,920 K</div>
          <div class="hud-sub" id="hud-db">Acoustic: 52 dB (Safe)</div>
        </div>
        <div class="hud-card">
          <div class="hud-label">Spin Polarity</div>
          <div class="hud-val" id="hud-spin">CCW+CC</div>
          <div class="hud-sub" id="hud-dp">ΔP: -580 Pa | Φ 1.00</div>
        </div>
      </div>

      <div class="top-actions">
        <button type="button" class="pill-btn active" id="btn-scale">Metric Scale: ON</button>
        <button type="button" class="pill-btn" id="btn-audio">Synth Audio: OFF</button>
        <button type="button" class="pill-btn" id="btn-reset">Reset 3D Stage</button>
      </div>
    </div>

    <div id="bottom-overlay">
      <div class="scope-card">
        <div class="scope-head"><span>KARMAN FLUTTER</span><span id="freq-left" style="color:#f97316">20 Hz</span></div>
        <canvas class="scope-canvas" id="scope-left"></canvas>
      </div>
      <div class="center-readout" id="center-readout">
        STOICHIOMETRIC COBALT BLUE | 1,920 K | Φ 1.00 | ΔP -580 Pa | 1.0u = 1.0m (100 UE5 cm)
      </div>
      <div class="scope-card">
        <div class="scope-head"><span>HARMONIC / RIJKE</span><span id="freq-right" style="color:#38bdf8">30 Hz</span></div>
        <canvas class="scope-canvas" id="scope-right"></canvas>
      </div>
    </div>
  </div>

  <aside id="sidebar">
    <div class="studio-header">
      <h1>Pragmatist 3D Studio</h1>
      <span>UE5 SCALE • VOLUMETRIC</span>
    </div>

    <div class="tab-bar">
      <button type="button" class="tab-btn active" data-tab="tab-sim">Volumetric</button>
      <button type="button" class="tab-btn" data-tab="tab-combat">Physics</button>
      <button type="button" class="tab-btn" data-tab="tab-synth">Synthesizer</button>
      <button type="button" class="tab-btn" data-tab="tab-repo">Repo / UE5</button>
    </div>

    <!-- TAB 1: VOLUMETRIC & BLACKBODY SIMULATION -->
    <div class="tab-content active" id="tab-sim">
      <div class="sec-title"><span>1. Arena &amp; Acoustic Ceiling</span><span id="arena-cap-lbl">135 dB Max</span></div>
      <div class="btn-grid">
        <button type="button" class="btn active" data-arena="open_courtyard">Open Courtyard (45m)</button>
        <button type="button" class="btn" data-arena="corridor_corner">90° Corridor (4.2m)</button>
        <button type="button" class="btn full" data-arena="basement_y_neg3_6">Sunken Basement (-3.6m / 108 dB Cap)</button>
      </div>

      <div class="sec-title"><span>2. Blackbody &amp; QGP Stages</span><button type="button" class="pill-btn" id="btn-autocycle" style="padding:2px 8px;font-size:9px;">Auto-Cycle: ON</button></div>
      <div class="btn-grid">
        <button type="button" class="btn" data-stage="0">1. Smoke / Aerosol (380 K)</button>
        <button type="button" class="btn" data-stage="1">2. Fuel-Rich (1,220 K)</button>
        <button type="button" class="btn active" data-stage="2">3. Cobalt Blue (1,920 K)</button>
        <button type="button" class="btn" data-stage="3">4. Rijke / Arc (8,500 K)</button>
        <button type="button" class="btn full" data-stage="4">5. 4-Phase QGP Singularity (11,500 K • γ=223.6)</button>
      </div>

      <div class="sec-title"><span>3. Live Thermodynamic &amp; Spin Controls</span></div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Core Temperature</span><strong id="lbl-temp">1,920 K</strong></div>
        <input type="range" id="sl-temp" min="293" max="11500" step="10" value="1920" />
      </div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Equivalence Ratio (Φ)</span><strong id="lbl-phi">1.00</strong></div>
        <input type="range" id="sl-phi" min="0.2" max="2.0" step="0.05" value="1.0" />
      </div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Core Pressure (ΔP)</span><strong id="lbl-dp">-580 Pa</strong></div>
        <input type="range" id="sl-dp" min="-900" max="500" step="10" value="-580" />
      </div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>6-Spin Polarity</span><strong id="lbl-spin-fx">CCW+CC</strong></div>
        <select id="sel-polarity">
          <option value="0-Spin">0-Spin (Neutral Sink)</option>
          <option value="CC">1. CC (Inward -126 Pa)</option>
          <option value="CCW">2. CCW (Outward +126 Pa)</option>
          <option value="CC+CC">3. CC+CC (Ranque-Hilsch Split)</option>
          <option value="CCW+CC" selected>4. CCW+CC (Stabilized Shear -580 Pa)</option>
          <option value="CCW+CCW">5. CCW+CCW (Expansion +347 Pa)</option>
          <option value="CC+CCW">6. CC+CCW (12 Hz Karman Flutter)</option>
        </select>
      </div>
    </div>

    <!-- TAB 2: PHYSICS PERMUTATIONS & AI COUNTER-BEHAVIOR -->
    <div class="tab-content" id="tab-combat">
      <div class="sec-title"><span>1. Automated Tactical Permutations</span></div>
      <div class="btn-grid">
        <button type="button" class="btn full" data-preset="VANGUARD">PERM 01: Vanguard Brittle-Shatter (3.25 MP)</button>
        <button type="button" class="btn full" data-preset="SNIPER_BASEMENT">PERM 02: Sniper Blind + Basement Sink (2.25 MP)</button>
        <button type="button" class="btn full" data-preset="AERIAL_TRAP">PERM 03: Aerial Ground-Out + Rupert Trap (1.00 MP)</button>
        <button type="button" class="btn full" data-preset="PLASMA_APEX">PERM 04: 7-Step Baked Plasma Apex KO (6.75 MP)</button>
        <button type="button" class="btn danger full" data-preset="AGENT_STACK_ILLEGAL">TEST ILLEGAL AGENT-STACKING OVERLOAD (16.0 MP / 175 dB)</button>
      </div>

      <div class="sec-title"><span>2. Manual 0-MP &amp; Low-MP Primitives</span></div>
      <div class="btn-grid">
        <button type="button" class="btn" data-action="C4_OIL_MIST">C4: Oil-Mist (0 MP)</button>
        <button type="button" class="btn" data-action="C3_POISON">C3: Blight-Ash (0 MP)</button>
        <button type="button" class="btn" data-action="C1_WIND">C1: CCW+CC Wind (1.25)</button>
        <button type="button" class="btn" data-action="C2_SPARK">C2: Friction Spark (0 MP)</button>
        <button type="button" class="btn" data-action="C5_ION_MIST">C5: Ionized Mist (1.0)</button>
        <button type="button" class="btn" data-action="C9_HORN">C9: 120 dB Horn (1.0)</button>
        <button type="button" class="btn" data-action="W5_SLING">W5: KNO3 Sling (0 MP)</button>
        <button type="button" class="btn" data-action="W1_STAFF">W1: Staff Shatter (0 MP)</button>
      </div>

      <div class="sec-title"><span>3. Live 6-Archetype AI Counter-States</span></div>
      <div class="ai-grid" id="ai-grid"></div>

      <div class="sec-title"><span>4. Physics Event Telemetry Log</span></div>
      <div class="log-box" id="log-box"></div>
    </div>

    <!-- TAB 3: DYNAMIC PERMUTATION SYNTHESIZER -->
    <div class="tab-content" id="tab-synth">
      <div class="sec-title"><span>1. Dynamic Permutation Synthesizer</span></div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Target Archetype</span></div>
        <select id="synth-archetype">
          <option value="Armored_Vanguard">Armored Vanguard</option>
          <option value="Overwatch_Sniper">Overwatch Sniper (+4.4m)</option>
          <option value="Aerial_Arch_Mage">Aerial Arch-Mage (+14m)</option>
          <option value="Stationary_Mage">Stationary Mage (-3.6m)</option>
          <option value="Blitz_Samurai">Blitz Samurai (26.7 m/s)</option>
          <option value="Kariya_Pierrot_Boss">Kariya Pierrot Boss (7-Step)</option>
        </select>
      </div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Terrain Acoustic Cap</span></div>
        <select id="synth-terrain">
          <option value="open_courtyard">Open Courtyard (135 dB)</option>
          <option value="corridor_corner">90° Corridor (118 dB)</option>
          <option value="basement_y_neg3_6">Sunken Basement (-3.6m / 108 dB)</option>
        </select>
      </div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Available MP Budget</span><strong id="lbl-synth-mp">14.5 MP</strong></div>
        <input type="range" id="synth-mp" min="0" max="14.5" step="0.5" value="14.5" />
      </div>
      <div class="ctrl-group">
        <div class="ctrl-label"><span>Desired Chain Steps</span><strong id="lbl-synth-steps">5</strong></div>
        <input type="range" id="synth-steps" min="1" max="7" step="1" value="5" />
      </div>
      <button type="button" class="btn primary full" id="btn-run-synth">Synthesize Legal Sequence &amp; Play in 3D</button>

      <div class="sec-title"><span>2. Live Physics &amp; Agent-Stacking Validator</span></div>
      <div class="validator-card" id="validator-card">
        <div><strong>Status:</strong> <span style="color:var(--green)">DISCIPLINED &amp; LEGAL</span></div>
        <div>Click Synthesize above to generate a terrain-compliant sequence.</div>
      </div>
      <div class="log-box" id="synth-steps-box" style="max-height:220px;"></div>
    </div>

    <!-- TAB 4: REPOSITORY & UE5 EXPORT -->
    <div class="tab-content" id="tab-repo">
      <div class="sec-title"><span>1. Export Repository &amp; Telemetry</span></div>
      <div class="btn-grid">
        <button type="button" class="btn export full" id="btn-export-json">Export Validated Sequence + Repository JSON</button>
      </div>
      <div class="sec-title"><span>2. UE5 Scale &amp; Material Specs (1.0m = 100 cm)</span></div>
      <table class="data-table">
        <thead><tr><th>Parameter</th><th>SI Value</th><th>UE5 Value</th></tr></thead>
        <tbody>
          <tr><td>Voxel Cell Size</td><td>1.5 m³</td><td>150.0 cm³</td></tr>
          <tr><td>Basement Node</td><td>y = -3.6 m</td><td>Z = -360.0 cm</td></tr>
          <tr><td>Sniper Balcony</td><td>y = +4.4 m</td><td>Z = +440.0 cm</td></tr>
          <tr><td>Aerial Ceiling</td><td>y = +40.0 m</td><td>Z = +4000.0 cm</td></tr>
          <tr><td>MC Capsule</td><td>1.80m × 0.36m</td><td>HalfH 90cm / R 36cm</td></tr>
        </tbody>
      </table>
      <div class="sec-title"><span>3. Canonical 6-Spin Polarity Matrix</span></div>
      <table class="data-table" id="spin-table">
        <thead><tr><th>Polarity</th><th>v_θ</th><th>ΔP (Pa)</th><th>Effect</th></tr></thead>
        <tbody></tbody>
      </table>
    </div>
  </aside>
</div>

<div id="modal">
  <div id="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:center;">
      <strong style="color:var(--cyan);font-size:13px;">Pragmatist 3D — Validated Repository &amp; Sequence JSON</strong>
      <button type="button" class="pill-btn" id="btn-close-modal">Close</button>
    </div>
    <textarea id="modal-text" readonly></textarea>
    <div style="display:flex;gap:8px;justify-content:flex-end;">
      <button type="button" class="btn" id="btn-copy-json">Copy to Clipboard</button>
      <button type="button" class="btn export" id="btn-download-json">Download .json</button>
    </div>
  </div>
</div>

<script>
(function () {
  // =========================================================================
  // 1. CANONICAL REPOSITORY DATA (Synced with config/*.json & entities/*.json)
  // =========================================================================
  const TERRAIN_RULES = {
    open_courtyard: { label: 'Open Courtyard', max_safe_db: 135, ceiling_m: 45.0, floor_y: 0.0 },
    corridor_corner: { label: '90° Corridor', max_safe_db: 118, ceiling_m: 4.2, floor_y: 0.0 },
    basement_y_neg3_6: { label: 'Sunken Basement (-3.6m)', max_safe_db: 108, ceiling_m: 3.6, floor_y: -3.6 }
  };

  const SPIN_MATRIX = {
    '0-Spin': { vTheta: 0.0, dp: 0, freq: 6, hex: '#94A3B8', effect: 'Gravity drop (-1.8 m/s sink)' },
    'CC': { vTheta: 14.5, dp: -126, freq: 14, hex: '#F59E0B', effect: 'Inward suction (1.4m core)' },
    'CCW': { vTheta: 14.5, dp: 126, freq: 14, hex: '#34D399', effect: 'Radial outward push (4.5-6.5m)' },
    'CC+CC': { vTheta: 26.0, dp: -407, freq: 18, hex: '#FB923C', effect: 'Ranque-Hilsch Split (+150C/-40C)' },
    'CCW+CC': { vTheta: 31.0, dp: -580, freq: 20, hex: '#38BDF8', effect: 'Stabilized Shear (Blue Flame)' },
    'CCW+CCW': { vTheta: 24.0, dp: 347, freq: 16, hex: '#4ADE80', effect: 'Double Outward Expansion' },
    'CC+CCW': { vTheta: 22.0, dp: 240, freq: 12, hex: '#C084FC', effect: '12 Hz Karman Flutter' }
  };

  const ACTION_POOL = {
    W1_STAFF: { id: 'W1', name: 'Metal-Banded Charged Staff', mp: 0.0, forceN: 2150, tempK: 293, db: 86, spin: '0-Spin', agent: false },
    W2_MACE: { id: 'W2', name: 'Smooth Blunt Iron Mace', mp: 0.0, forceN: 2150, tempK: 293, db: 88, spin: '0-Spin', agent: false },
    W3_KNIFE: { id: 'W3', name: 'Throwing Knives (x5)', mp: 0.0, forceN: 380, tempK: 293, db: 65, spin: '0-Spin', agent: false },
    W5_SLING: { id: 'W5', name: 'Alchemical Sling (KNO3)', mp: 0.0, forceN: 640, tempK: 268, db: 90, spin: 'CC', agent: true },
    C1_WIND: { id: 'C1', name: 'Step-2 Wind-Spin Seed', mp: 1.25, forceN: 680, tempK: 293, db: 74, spin: 'CCW+CC', agent: false },
    C2_SPARK: { id: 'C2', name: 'Quartz-Iron Friction Spark', mp: 0.0, forceN: 140, tempK: 1173, db: 72, spin: '0-Spin', agent: false },
    C3_POISON: { id: 'C3', name: 'Poison / Blight-Ash Vial', mp: 0.0, forceN: 110, tempK: 295, db: 72, spin: '0-Spin', agent: true },
    C4_OIL_MIST: { id: 'C4', name: 'Aerosol Oil-Mist Globe', mp: 0.0, forceN: 120, tempK: 293, db: 70, spin: '0-Spin', agent: true },
    C5_ION_MIST: { id: 'C5', name: 'Ionized Water-Mist (2.0M)', mp: 1.0, forceN: 150, tempK: 288, db: 72, spin: 'CCW', agent: true },
    C6_SHAVINGS: { id: 'C6', name: 'Metal Shavings (Cu/Fe)', mp: 0.0, forceN: 90, tempK: 293, db: 60, spin: 'CCW', agent: true },
    C9_HORN: { id: 'C9', name: '120 dB Rijke Pulse-Jet Horn', mp: 1.0, forceN: 850, tempK: 620, db: 120, spin: '0-Spin', agent: false },
    AC1_BLUE_FLAME: { id: 'AC1', name: 'CCW+CW Blue Flame Shear', mp: 2.0, forceN: 1100, tempK: 1920, db: 95, spin: 'CCW+CC', agent: false },
    AC5_HELM_POP: { id: 'AC5', name: '88 dB Closed-Helm Pop', mp: 1.5, forceN: 1250, tempK: 1350, db: 88, spin: '0-Spin', agent: false },
    AC8_PLASMA: { id: 'AC8', name: 'Baked Plasma Sky-Discharge', mp: 2.5, forceN: 3800, tempK: 11500, db: 135, spin: 'CCW+CC', agent: false },
    AC9_RUPERT: { id: 'AC9', name: 'Buoyancy Plume + Rupert Trap', mp: 1.0, forceN: 3100, tempK: 345, db: 92, spin: '0-Spin', agent: false }
  };

  const MAX_CHAIN_LENGTH = 7;

  function getChainScale(step) {
    const exact = CHAIN_CURVE[step - 1];
    if (exact) return exact;
    const lastIndex = CHAIN_CURVE.length - 1;
    const last = CHAIN_CURVE[lastIndex];
    const previous = CHAIN_CURVE[lastIndex - 1];
    const extra = step - CHAIN_CURVE.length;
    return {
      step,
      tier: 'Extended Chain',
      dmg: last.dmg + extra * (last.dmg - previous.dmg),
      impulse: last.impulse + extra * (last.impulse - previous.impulse)
    };
  }

  const CHAIN_CURVE = [
    { step: 1, dmg: 1.12, impulse: 1.15, tier: 'Primer Setup' },
    { step: 2, dmg: 1.24, impulse: 1.15, tier: 'Primer Setup' },
    { step: 3, dmg: 1.36, impulse: 1.15, tier: 'Primer Setup' },
    { step: 4, dmg: 1.60, impulse: 1.50, tier: 'Threshold Break' },
    { step: 5, dmg: 1.92, impulse: 1.80, tier: 'Resonance Spike' },
    { step: 6, dmg: 2.25, impulse: 2.10, tier: 'Over-Pressure Peak' },
    { step: 7, dmg: 2.55, impulse: 2.50, tier: 'Apex Synthesis' }
  ];

  const STAGES = [
    { name: 'STEAM / AEROSOL OIL-MIST', tempK: 380, phi: 0.45, dp: -40, freq: 6, polarity: '0-Spin', energyGeV: 0.0 },
    { name: 'FUEL-RICH COMBUSTION CORE', tempK: 1220, phi: 1.55, dp: -260, freq: 14, polarity: 'CC', energyGeV: 0.02 },
    { name: 'STOICHIOMETRIC COBALT BLUE', tempK: 1920, phi: 1.00, dp: -580, freq: 20, polarity: 'CCW+CC', energyGeV: 0.08 },
    { name: 'RIJKE 120 dB & THUNDER-ARC', tempK: 8500, phi: 1.00, dp: -720, freq: 220, polarity: 'CC+CCW', energyGeV: 0.24 },
    { name: '4-PHASE QGP SINGULARITY', tempK: 11500, phi: 1.00, dp: -900, freq: 260, polarity: 'CCW+CC', energyGeV: 0.50 }
  ];

  // =========================================================================
  // 2. SIMULATION STATE
  // =========================================================================
  const sim = {
    arena: 'open_courtyard',
    autoCycle: true,
    stageIdx: 2,
    stageTimer: 0,
    tempK: 1920, targetTempK: 1920,
    phi: 1.0, targetPhi: 1.0,
    dp: -580, targetDp: -580,
    freqHz: 20, targetFreqHz: 20,
    polarity: 'CCW+CC',
    energyGeV: 0.08, targetEnergyGeV: 0.08,
    mp: 14.5,
    chainStep: 0,
    comboTimer: 0,
    acousticDb: 52,
    opacity: 0.0,
    poisonMol: 0.0,
    rupertTrap: false,
    brittleChilled: false,
    recordedSteps: [],
    showScale: true
  };

  function getBlackbodyColor(T, phi) {
    if (T < 650) return { r: 148, g: 163, b: 184, hex: '#94A3B8', label: 'STEAM / AEROSOL' };
    if (T < 1550) return { r: 249, g: 115, b: 22, hex: '#F97316', label: 'FUEL-RICH ORANGE FLAME' };
    if (T < 4500) {
      const stoich = Math.max(0, 1 - Math.abs(phi - 1.0) * 1.8);
      const r = Math.round(249 * (1 - stoich) + 56 * stoich);
      const g = Math.round(115 * (1 - stoich) + 189 * stoich);
      const b = Math.round(22 * (1 - stoich) + 248 * stoich);
      return { r, g, b, hex: stoich > 0.5 ? '#38BDF8' : '#F97316', label: stoich > 0.5 ? 'STOICHIOMETRIC COBALT BLUE' : 'RICH THERMAL SHEAR' };
    }
    const qgpMix = Math.min(1, (T - 4500) / 7000);
    return {
      r: Math.round(192 + 56 * qgpMix),
      g: Math.round(132 + 118 * qgpMix),
      b: 252,
      hex: '#C084FC',
      label: T > 9500 ? 'QGP VIOLET-WHITE SINGULARITY' : 'IONIZED PLASMA CORE'
    };
  }

  // =========================================================================
  // 3. THREE.JS UNREAL-AESTHETIC 3D VOLUMETRIC SCENE (No Minecraft/2D Sprites)
  // =========================================================================
  const wrap = document.getElementById('viewport-wrap');
  const canvas = document.getElementById('three-canvas');
  const renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.25;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x040710);
  scene.fog = new THREE.FogExp2(0x050914, 0.024);

  const camera = new THREE.PerspectiveCamera(48, 1, 0.1, 180);
  let camYaw = 0.65, camPitch = 0.34, camDist = 14.5;
  const camTarget = new THREE.Vector3(0, 1.4, 0);

  function updateCameraPosition() {
    camera.position.x = camTarget.x + camDist * Math.cos(camPitch) * Math.sin(camYaw);
    camera.position.y = camTarget.y + camDist * Math.sin(camPitch);
    camera.position.z = camTarget.z + camDist * Math.cos(camPitch) * Math.cos(camYaw);
    camera.lookAt(camTarget);
  }
  updateCameraPosition();

  // Pointer Orbit & Wheel Zoom
  let dragging = false, lastX = 0, lastY = 0;
  canvas.addEventListener('pointerdown', (e) => { dragging = true; lastX = e.clientX; lastY = e.clientY; });
  window.addEventListener('pointerup', () => { dragging = false; });
  window.addEventListener('pointermove', (e) => {
    if (!dragging) return;
    camYaw -= (e.clientX - lastX) * 0.007;
    camPitch = Math.max(-0.35, Math.min(1.25, camPitch + (e.clientY - lastY) * 0.007));
    lastX = e.clientX; lastY = e.clientY;
    updateCameraPosition();
  });
  canvas.addEventListener('wheel', (e) => {
    e.preventDefault();
    camDist = Math.max(5.0, Math.min(42.0, camDist + e.deltaY * 0.012));
    updateCameraPosition();
  }, { passive: false });

  // Lighting (Unreal Path-Traced Mood)
  const ambientLight = new THREE.AmbientLight(0x1e293b, 0.85);
  scene.add(ambientLight);
  const moonLight = new THREE.DirectionalLight(0x94a3b8, 0.9);
  moonLight.position.set(12, 24, 10);
  scene.add(moonLight);
  const coreLight = new THREE.PointLight(0x38bdf8, 4.5, 28, 1.5);
  coreLight.position.set(0, 1.5, 0);
  scene.add(coreLight);

  // PBR Wet Stone Architecture
  const stoneMat = new THREE.MeshStandardMaterial({ color: 0x111827, roughness: 0.25, metalness: 0.15 });
  const pillarMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.45, metalness: 0.2 });

  const floorMesh = new THREE.Mesh(new THREE.CircleGeometry(28, 64), stoneMat);
  floorMesh.rotation.x = -Math.PI / 2;
  scene.add(floorMesh);

  // Gothic Stone Pillars + Balcony (+4.4m) + Basement Pit (-3.6m)
  const arenaGroup = new THREE.Group();
  scene.add(arenaGroup);
  for (let i = 0; i < 8; i++) {
    const ang = (i / 8) * Math.PI * 2;
    const pillar = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.55, 8.5, 16), pillarMat);
    pillar.position.set(Math.cos(ang) * 11.5, 4.25, Math.sin(ang) * 11.5);
    arenaGroup.add(pillar);
  }
  const balcony = new THREE.Mesh(new THREE.BoxGeometry(8, 0.4, 3), pillarMat);
  balcony.position.set(0, 4.4, -12);
  arenaGroup.add(balcony);

  const basementRing = new THREE.Mesh(
    new THREE.RingGeometry(2.8, 3.3, 48),
    new THREE.MeshBasicMaterial({ color: 0x4ade80, side: THREE.DoubleSide, transparent: true, opacity: 0.22 })
  );
  basementRing.rotation.x = -Math.PI / 2;
  basementRing.position.y = -3.6;
  arenaGroup.add(basementRing);

  // Metric Scale & Measurement Overlays (1.5m Grid + Elevation Rings)
  const scaleGroup = new THREE.Group();
  const metricGrid = new THREE.GridHelper(30, 20, 0x38bdf8, 0x1e293b); // 30m / 20 = 1.5m cells
  metricGrid.position.y = 0.02;
  metricGrid.material.transparent = true;
  metricGrid.material.opacity = 0.35;
  scaleGroup.add(metricGrid);

  [4.4, 14.0].forEach((elev, idx) => {
    const ring = new THREE.Mesh(
      new THREE.RingGeometry(5.8, 5.95, 64),
      new THREE.MeshBasicMaterial({ color: idx === 0 ? 0xfb7185 : 0xc084fc, side: THREE.DoubleSide, transparent: true, opacity: 0.35 })
    );
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = elev;
    scaleGroup.add(ring);
  });
  scene.add(scaleGroup);

  // Smooth Volumetric Plasma Core + Outer Containment Shell + Magnetic Rings
  const coreGeo = new THREE.SphereGeometry(1.15, 48, 48);
  const coreMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.92 });
  const coreSphere = new THREE.Mesh(coreGeo, coreMat);
  coreSphere.position.set(0, 1.5, 0);
  scene.add(coreSphere);

  const haloMat = new THREE.MeshBasicMaterial({
    color: 0x38bdf8, transparent: true, opacity: 0.24, blending: THREE.AdditiveBlending, depthWrite: false
  });
  const haloSphere = new THREE.Mesh(new THREE.SphereGeometry(2.1, 48, 48), haloMat);
  coreSphere.add(haloSphere);

  const rings = [];
  for (let i = 0; i < 3; i++) {
    const rGeo = new THREE.TorusGeometry(2.1 + i * 0.55, 0.035, 16, 96);
    const rMat = new THREE.MeshBasicMaterial({
      color: 0x38bdf8, transparent: true, opacity: 0.65, blending: THREE.AdditiveBlending
    });
    const ring = new THREE.Mesh(rGeo, rMat);
    ring.rotation.x = Math.PI * (0.35 + i * 0.22);
    coreSphere.add(ring);
    rings.push(ring);
  }

  // Smooth Volumetric Particle Advection Field (360 particles)
  const pCount = 360;
  const pPositions = new Float32Array(pCount * 3);
  const pColors = new Float32Array(pCount * 3);
  const pMeta = Array.from({ length: pCount }, (_, i) => ({
    angle: Math.random() * Math.PI * 2,
    radius: 0.8 + Math.random() * 3.8,
    y: 0.4 + Math.random() * 2.4,
    speed: (0.7 + Math.random() * 1.8) * (i % 2 === 0 ? 1 : -1),
    mode: 'orbit' // 'orbit' | 'rise' | 'sink'
  }));
  const pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute('position', new THREE.BufferAttribute(pPositions, 3));
  pGeo.setAttribute('color', new THREE.BufferAttribute(pColors, 3));
  const pMat = new THREE.PointsMaterial({
    size: 0.16, vertexColors: true, transparent: true, opacity: 0.85,
    blending: THREE.AdditiveBlending, depthWrite: false
  });
  const particleSystem = new THREE.Points(pGeo, pMat);
  scene.add(particleSystem);

  function spawnTransientBurst(colorHex, mode) {
    const c = new THREE.Color(colorHex);
    for (let i = 0; i < pCount; i++) {
      pMeta[i].mode = mode;
      if (mode === 'rise') {
        pMeta[i].y = 1.0 + Math.random() * 4.0;
        pMeta[i].radius = 0.5 + Math.random() * 2.2;
      } else if (mode === 'sink') {
        pMeta[i].y = 0.5 + Math.random() * 1.5;
        pMeta[i].radius = 0.6 + Math.random() * 2.8;
      } else {
        pMeta[i].y = 0.5 + Math.random() * 2.2;
        pMeta[i].radius = 0.8 + Math.random() * 3.5;
      }
      pColors[i * 3] = c.r; pColors[i * 3 + 1] = c.g; pColors[i * 3 + 2] = c.b;
    }
    pGeo.attributes.color.needsUpdate = true;
  }

  // =========================================================================
  // 4. OSCILLOSCOPE & WEB AUDIO SYNTH
  // =========================================================================
  let audioCtx = null, osc1 = null, osc2 = null, gainNode = null, audioOn = false;
  function toggleAudio() {
    const btn = document.getElementById('btn-audio');
    if (!audioOn) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      audioCtx = audioCtx || new Ctx();
      if (audioCtx.state === 'suspended') audioCtx.resume().catch(() => {});
      osc1 = audioCtx.createOscillator();
      osc2 = audioCtx.createOscillator();
      gainNode = audioCtx.createGain();
      osc1.type = 'sine'; osc2.type = 'triangle';
      osc1.frequency.value = 65; osc2.frequency.value = 130;
      gainNode.gain.value = 0.04;
      osc1.connect(gainNode); osc2.connect(gainNode);
      gainNode.connect(audioCtx.destination);
      osc1.start(); osc2.start();
      audioOn = true;
      btn.textContent = 'Synth Audio: ON';
      btn.classList.add('active');
    } else {
      if (osc1) { try { osc1.stop(); } catch (e) {} osc1 = null; }
      if (osc2) { try { osc2.stop(); } catch (e) {} osc2 = null; }
      audioOn = false;
      btn.textContent = 'Synth Audio: OFF';
      btn.classList.remove('active');
    }
  }

  function drawScope(canvasId, freqHz, amp, color, t, phase) {
    const c = document.getElementById(canvasId);
    if (!c) return;
    const ctx = c.getContext('2d');
    const w = c.width = c.clientWidth || 184;
    const h = c.height = c.clientHeight || 54;
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.14)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, h / 2); ctx.lineTo(w, h / 2); ctx.stroke();

    const visFreq = Math.max(2, Math.min(18, freqHz * 0.14));
    ctx.strokeStyle = color;
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    for (let x = 0; x <= w; x += 2) {
      const u = x / w;
      const y = h / 2 + Math.sin(u * visFreq * Math.PI * 2 - t * 7.5 + phase) * (h * 0.36 * amp);
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }

  // =========================================================================
  // 5. UI, PERMUTATIONS, SYNTHESIZER & AI COUNTER-STATES
  // =========================================================================
  function logMsg(msg) {
    const box = document.getElementById('log-box');
    const div = document.createElement('div');
    div.className = 'log-line';
    div.textContent = `[${new Date().toLocaleTimeString()}] ${msg}`;
    box.prepend(div);
    while (box.children.length > 30) box.removeChild(box.lastChild);
  }

  function refreshAIStates() {
    const sniperOccluded = sim.opacity > 0.45;
    const aerialBroken = (sim.freqHz >= 180 && sim.freqHz <= 260 && sim.acousticDb >= 115) || (sim.opacity > 0.45);
    const mageSunk = sim.poisonMol >= 0.85;
    const vanguardBrittle = sim.brittleChilled;

    const cards = [
      {
        name: 'Sniper (+4.4m)',
        badge: sniperOccluded ? 'LOCK BROKEN' : 'LOCKING',
        cls: sniperOccluded ? 'badge-ok' : 'badge-crit',
        desc: sniperOccluded ? 'Opacity > 0.45; 2.2s lock drained.' : 'LoS clear; acquiring 1,900 N shot.'
      },
      {
        name: 'Mage (-3.6m)',
        badge: mageSunk ? 'CONTAMINATED' : 'CASTING',
        cls: mageSunk ? 'badge-ok' : 'badge-crit',
        desc: mageSunk ? 'Heavy poison sank to -3.6m.' : '110 HP Rune Barrier active.'
      },
      {
        name: 'Arch-Mage (+14m)',
        badge: aerialBroken ? 'FREEFALL' : 'HOVER',
        cls: aerialBroken ? 'badge-ok' : 'badge-warn',
        desc: sim.rupertTrap ? '3,100 N Rupert Trap triggered!' : '30.0s aerial ceiling active.'
      },
      {
        name: 'Vanguard Boss',
        badge: vanguardBrittle ? 'BRITTLE 2.5x' : (sim.tempK >= 850 ? 'HEATED' : 'ADVANCE'),
        cls: vanguardBrittle ? 'badge-ok' : 'badge-warn',
        desc: vanguardBrittle ? '1.40 GPa shock primed.' : `${Math.round(sim.tempK)} K plate state.`
      }
    ];
    document.getElementById('ai-grid').innerHTML = cards.map(c => `
      <div class="ai-box">
        <div class="ai-head"><span>${c.name}</span><span class="badge ${c.cls}">${c.badge}</span></div>
        <div>${c.desc}</div>
      </div>
    `).join('');
  }

  function applyStage(idx, userClicked) {
    sim.stageIdx = idx;
    sim.stageTimer = 0;
    const s = STAGES[idx];
    sim.targetTempK = s.tempK;
    sim.targetPhi = s.phi;
    sim.targetDp = s.dp;
    sim.targetFreqHz = s.freq;
    sim.targetEnergyGeV = s.energyGeV;
    sim.polarity = s.polarity;
    if (userClicked) {
      sim.autoCycle = false;
      document.getElementById('btn-autocycle').textContent = 'Auto-Cycle: OFF';
    }
    document.getElementById('sl-temp').value = s.tempK;
    document.getElementById('sl-phi').value = s.phi;
    document.getElementById('sl-dp').value = s.dp;
    document.getElementById('sel-polarity').value = s.polarity;
    document.querySelectorAll('[data-stage]').forEach((b, i) => b.classList.toggle('active', i === idx));
    const col = getBlackbodyColor(s.tempK, s.phi);
    spawnTransientBurst(col.hex, 'orbit');
  }

  function executeAction(key, forceStackViolation) {
    if (key === 'AC8_PLASMA') {
      logMsg('QGP execution blocked: solo QGP is forbidden by progression gates.');
      return;
    }
    if (sim.chainStep >= MAX_CHAIN_LENGTH) return;
    const a = ACTION_POOL[key];
    if (!a) return;
    sim.autoCycle = false;
    document.getElementById('btn-autocycle').textContent = 'Auto-Cycle: OFF';

    sim.mp = Math.max(0, +(sim.mp - a.mp).toFixed(2));
    sim.chainStep += 1;
    sim.comboTimer = 8.0;
    sim.targetTempK = a.tempK;
    sim.polarity = a.spin;
    sim.acousticDb = forceStackViolation ? 175 : a.db;
    const sp = SPIN_MATRIX[a.spin] || SPIN_MATRIX['0-Spin'];
    sim.targetDp = sp.dp;
    sim.targetFreqHz = a.id === 'C9' ? 220 : sp.freq;

    if (key === 'C4_OIL_MIST') { sim.opacity = 0.72; spawnTransientBurst('#FBBF24', 'rise'); }
    else if (key === 'C3_POISON') { sim.poisonMol = 0.85; spawnTransientBurst('#4ADE80', 'sink'); }
    else if (key === 'W5_SLING') { sim.brittleChilled = true; spawnTransientBurst('#7DD3FC', 'orbit'); }
    else if (key === 'AC9_RUPERT') { sim.rupertTrap = true; sim.opacity = 0.65; spawnTransientBurst('#4ADE80', 'rise'); }
    else if (key === 'AC8_PLASMA') { sim.targetEnergyGeV = 0.50; spawnTransientBurst('#C084FC', 'orbit'); }
    else { spawnTransientBurst(sp.hex, 'orbit'); }

    sim.recordedSteps.push({ step: sim.chainStep, id: a.id, name: a.name, mp: a.mp, tempK: a.tempK, db: sim.acousticDb, spin: a.spin });
    logMsg(`${a.id} (${a.name}) | ${a.mp} MP | ${a.tempK} K | ${sim.acousticDb} dB`);
    refreshAIStates();
  }

  function runPreset(name) {
    sim.mp = 14.5; sim.chainStep = 0; sim.opacity = 0; sim.poisonMol = 0; sim.rupertTrap = false; sim.brittleChilled = false;
    if (name === 'VANGUARD') {
      ['C1_WIND', 'AC1_BLUE_FLAME', 'W5_SLING', 'W1_STAFF'].forEach(k => executeAction(k, false));
      logMsg('PERM 01 Complete: 1,920 K -> 268 K KNO3 -> 2.5x Brittle Shatter');
    } else if (name === 'SNIPER_BASEMENT') {
      ['C4_OIL_MIST', 'AC9_RUPERT', 'C3_POISON'].forEach(k => executeAction(k, false));
      logMsg('PERM 02 Complete: Sniper Blind (+40m) + Basement Sink (-3.6m)');
    } else if (name === 'AERIAL_TRAP') {
      ['AC9_RUPERT', 'C9_HORN'].forEach(k => executeAction(k, false));
      logMsg('PERM 03 Complete: 220 Hz Rijke Ground-Out -> 3,100 N Rupert Shatter');
    } else if (name === 'PLASMA_APEX') {
      ['W3_KNIFE', 'C6_SHAVINGS', 'C5_ION_MIST', 'C1_WIND', 'AC1_BLUE_FLAME', 'C2_SPARK', 'AC8_PLASMA'].forEach(k => executeAction(k, false));
      logMsg('PERM 04 Complete: 7-Step Baked Plasma Apex KO (11,500 K)');
    } else if (name === 'AGENT_STACK_ILLEGAL') {
      executeAction('C4_OIL_MIST', true);
      executeAction('C3_POISON', true);
      executeAction('AC8_PLASMA', true);
      sim.mp = 0.0;
      logMsg('VIOLATION: Agent-Stacking Overload (175 dB Collapse Risk & MP Burnout)');
    }
  }

  function synthesizePermutation() {
    const arch = document.getElementById('synth-archetype').value;
    const terrain = document.getElementById('synth-terrain').value;
    const budget = parseFloat(document.getElementById('synth-mp').value);
    const stepsN = parseInt(document.getElementById('synth-steps').value, 10);
    const env = TERRAIN_RULES[terrain];

    const blueprints = {
      Blitz_Samurai: ['W3_KNIFE', 'C4_OIL_MIST', 'C1_WIND', 'AC5_HELM_POP', 'W1_STAFF'],
      Overwatch_Sniper: ['C4_OIL_MIST', 'AC9_RUPERT', 'W5_SLING', 'C3_POISON', 'C1_WIND'],
      Aerial_Arch_Mage: ['AC9_RUPERT', 'C9_HORN', 'C5_ION_MIST', 'C2_SPARK', 'W1_STAFF'],
      Stationary_Mage: ['C3_POISON', 'C1_WIND', 'C4_OIL_MIST', 'AC5_HELM_POP', 'W2_MACE'],
      Armored_Vanguard: ['C1_WIND', 'AC1_BLUE_FLAME', 'W5_SLING', 'W1_STAFF', 'W2_MACE'],
      Kariya_Pierrot_Boss: ['W3_KNIFE', 'C6_SHAVINGS', 'C5_ION_MIST', 'C1_WIND', 'AC1_BLUE_FLAME', 'C2_SPARK', 'AC8_PLASMA']
    };

    const raw = (blueprints[arch] || blueprints.Armored_Vanguard).slice(0, stepsN);
    let spent = 0, t = 0, lastAgent = -1, peakDb = 52, peakTemp = 293, peakForce = 0;
    const seq = [];
    raw.forEach((k, idx) => {
      let actKey = k;
      let a = ACTION_POOL[actKey];
      if (a.db > env.max_safe_db) { actKey = 'AC5_HELM_POP'; a = ACTION_POOL[actKey]; }
      if (spent + a.mp > budget) { actKey = (idx % 2 === 1) ? 'W2_MACE' : 'W1_STAFF'; a = ACTION_POOL[actKey]; }
      if (a.agent && lastAgent >= 0 && (t - lastAgent) < 0.35) { t = +(lastAgent + 0.40).toFixed(2); }
      if (a.agent) lastAgent = t;
      seq.push({ step: idx + 1, t: +t.toFixed(2), key: actKey, ...a });
      spent += a.mp; peakDb = Math.max(peakDb, a.db); peakTemp = Math.max(peakTemp, a.tempK); peakForce = Math.max(peakForce, a.forceN);
      t += 0.95;
    });

    const curve = CHAIN_CURVE[seq.length - 1] || (() => {
      const lastIndex = CHAIN_CURVE.length - 1;
      const last = CHAIN_CURVE[lastIndex];
      const previous = CHAIN_CURVE[lastIndex - 1];
      const extra = seq.length - CHAIN_CURVE.length;
      return {
        tier: 'Extended Chain',
        dmg: last.dmg + extra * (last.dmg - previous.dmg),
        impulse: last.impulse + extra * (last.impulse - previous.impulse)
      };
    })();
    document.getElementById('validator-card').innerHTML = `
      <div><strong>Status:</strong> <span style="color:var(--green)">DISCIPLINED &amp; LEGAL</span></div>
      <div><strong>Chain Tier:</strong> ${curve.tier} (${curve.dmg.toFixed(2)}x DMG)</div>
      <div><strong>MP Spent / Rem:</strong> ${spent.toFixed(2)} / ${(budget - spent).toFixed(2)} MP</div>
      <div><strong>Peak Telemetry:</strong> ${Math.round(peakForce * curve.impulse)} N | ${peakTemp} K | ${peakDb} dB (Cap ${env.max_safe_db} dB)</div>
    `;
    document.getElementById('synth-steps-box').innerHTML = seq.map(s =>
      `<div class="log-line">[t=${s.t.toFixed(2)}s] Step ${s.step}: ${s.id} ${s.name} (${s.mp} MP, ${s.db} dB, ${s.spin})</div>`
    ).join('');

    sim.mp = budget; sim.chainStep = 0;
    seq.forEach(s => executeAction(s.key, false));
  }

  // =========================================================================
  // 6. EVENT BINDINGS & INIT
  // =========================================================================
  document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById(btn.dataset.tab).classList.add('active');
    });
  });

  document.querySelectorAll('[data-arena]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-arena]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      sim.arena = btn.dataset.arena;
      const env = TERRAIN_RULES[sim.arena];
      document.getElementById('arena-cap-lbl').textContent = `${env.max_safe_db} dB Max`;
      logMsg(`Arena switched to ${env.label} (Acoustic Cap: ${env.max_safe_db} dB)`);
    });
  });

  document.querySelectorAll('[data-stage]').forEach(btn => {
    btn.addEventListener('click', () => applyStage(parseInt(btn.dataset.stage, 10), true));
  });
  document.querySelectorAll('[data-preset]').forEach(btn => {
    btn.addEventListener('click', () => runPreset(btn.dataset.preset));
  });
  document.querySelectorAll('[data-action]').forEach(btn => {
    btn.addEventListener('click', () => executeAction(btn.dataset.action, false));
  });

  document.getElementById('btn-autocycle').addEventListener('click', () => {
    sim.autoCycle = !sim.autoCycle;
    document.getElementById('btn-autocycle').textContent = `Auto-Cycle: ${sim.autoCycle ? 'ON' : 'OFF'}`;
  });
  document.getElementById('btn-scale').addEventListener('click', (e) => {
    sim.showScale = !sim.showScale;
    scaleGroup.visible = sim.showScale;
    e.target.textContent = `Metric Scale: ${sim.showScale ? 'ON' : 'OFF'}`;
    e.target.classList.toggle('active', sim.showScale);
  });
  document.getElementById('btn-audio').addEventListener('click', toggleAudio);
  document.getElementById('btn-reset').addEventListener('click', () => {
    sim.mp = 14.5; sim.chainStep = 0; sim.comboTimer = 0; sim.acousticDb = 52;
    sim.opacity = 0; sim.poisonMol = 0; sim.rupertTrap = false; sim.brittleChilled = false;
    sim.recordedSteps = [];
    applyStage(2, false);
    refreshAIStates();
    logMsg('3D Stage & Physics Telemetry Reset.');
  });

  document.getElementById('sl-temp').addEventListener('input', (e) => {
    sim.autoCycle = false; sim.targetTempK = parseFloat(e.target.value);
    sim.targetEnergyGeV = sim.targetTempK > 8000 ? ((sim.targetTempK - 8000) / 3500) * 0.5 : 0.05;
  });
  document.getElementById('sl-phi').addEventListener('input', (e) => {
    sim.autoCycle = false; sim.targetPhi = parseFloat(e.target.value);
  });
  document.getElementById('sl-dp').addEventListener('input', (e) => {
    sim.autoCycle = false; sim.targetDp = parseFloat(e.target.value);
  });
  document.getElementById('sel-polarity').addEventListener('change', (e) => {
    sim.autoCycle = false; sim.polarity = e.target.value;
    const sp = SPIN_MATRIX[sim.polarity];
    sim.targetDp = sp.dp; sim.targetFreqHz = sp.freq;
  });

  document.getElementById('synth-mp').addEventListener('input', (e) => {
    document.getElementById('lbl-synth-mp').textContent = `${parseFloat(e.target.value).toFixed(1)} MP`;
  });
  document.getElementById('synth-steps').addEventListener('input', (e) => {
    document.getElementById('lbl-synth-steps').textContent = e.target.value;
  });
  document.getElementById('btn-run-synth').addEventListener('click', synthesizePermutation);

  // Modal Export
  document.getElementById('btn-export-json').addEventListener('click', () => {
    const payload = {
      project: 'THE_PRAGMATIST_3D_ENGINE',
      ue5_cm_per_m: 100.0,
      arena: sim.arena,
      current_state: { tempK: Math.round(sim.tempK), phi: +sim.phi.toFixed(2), deltaP_Pa: Math.round(sim.dp), polarity: sim.polarity },
      recorded_steps: sim.recordedSteps,
      spin_polarities: SPIN_MATRIX
    };
    document.getElementById('modal-text').value = JSON.stringify(payload, null, 2);
    document.getElementById('modal').style.display = 'flex';
  });
  document.getElementById('btn-close-modal').addEventListener('click', () => {
    document.getElementById('modal').style.display = 'none';
  });
  document.getElementById('btn-copy-json').addEventListener('click', () => {
    const el = document.getElementById('modal-text');
    el.select();
    document.execCommand('copy');
  });
  document.getElementById('btn-download-json').addEventListener('click', () => {
    const blob = new Blob([document.getElementById('modal-text').value], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `pragmatist_3d_export_${Date.now()}.json`;
    a.click();
  });

  // Populate Repo Spin Table
  document.querySelector('#spin-table tbody').innerHTML = Object.entries(SPIN_MATRIX).map(([k, v]) =>
    `<tr><td style="color:${v.hex};font-weight:700">${k}</td><td>${v.vTheta} m/s</td><td>${v.dp}</td><td>${v.effect}</td></tr>`
  ).join('');
  refreshAIStates();
  spawnTransientBurst('#38BDF8', 'orbit');
  logMsg('Pragmatist 3D Volumetric Studio initialized (UE5 Scale: 1.0m = 100cm).');

  // =========================================================================
  // 7. MAIN 60FPS ANIMATION LOOP
  // =========================================================================
  function resize() {
    const w = wrap.clientWidth, h = wrap.clientHeight;
    if (w > 0 && h > 0) {
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h, false);
    }
  }
  window.addEventListener('resize', resize);
  resize();

  let lastTs = performance.now();
  function animate(now) {
    requestAnimationFrame(animate);
    const dt = Math.min(0.05, Math.max(0.001, (now - lastTs) / 1000));
    lastTs = now;
    const t = now / 1000;

    if (sim.autoCycle) {
      sim.stageTimer += dt;
      if (sim.stageTimer >= 5.0) applyStage((sim.stageIdx + 1) % STAGES.length, false);
    }
    if (sim.comboTimer > 0) {
      sim.comboTimer = Math.max(0, sim.comboTimer - dt);
      if (sim.comboTimer === 0) sim.chainStep = 0;
    }

    const lerp = Math.min(1, dt * 4.0);
    sim.tempK += (sim.targetTempK - sim.tempK) * lerp;
    sim.phi += (sim.targetPhi - sim.phi) * lerp;
    sim.dp += (sim.targetDp - sim.dp) * lerp;
    sim.freqHz += (sim.targetFreqHz - sim.freqHz) * lerp;
    sim.energyGeV += (sim.targetEnergyGeV - sim.energyGeV) * lerp;

    const col = getBlackbodyColor(sim.tempK, sim.phi);
    const energyNorm = Math.min(1, Math.max(0.15, (sim.tempK - 293) / 11000));
    const ampNorm = Math.min(1, Math.max(0.18, Math.abs(sim.dp) / 580));
    const spinDir = sim.dp < 0 ? -1 : 1;

    // Update 3D Volumetric Core & Magnetic Rings
    const threeCol = new THREE.Color(col.hex);
    coreMat.color.copy(threeCol);
    haloMat.color.copy(threeCol);
    coreLight.color.copy(threeCol);
    coreLight.intensity = 2.5 + energyNorm * 6.0;

    const pulse = 1.0 + Math.sin(t * 5.0) * 0.06 * energyNorm;
    coreSphere.scale.setScalar(pulse * (0.8 + energyNorm * 0.6));
    rings.forEach((r, i) => {
      r.material.color.copy(threeCol);
      r.rotation.z += dt * (1.2 + i * 0.7 + energyNorm * 2.5) * (i % 2 === 0 ? spinDir : -spinDir);
      r.rotation.y += dt * 0.6 * spinDir;
    });

    // Advect 3D Particles
    for (let i = 0; i < pCount; i++) {
      const m = pMeta[i];
      m.angle += dt * m.speed * (0.8 + energyNorm * 2.0) * spinDir;
      if (m.mode === 'rise') {
        m.y += dt * 4.5;
        if (m.y > 14.0) m.y = 0.8;
      } else if (m.mode === 'sink') {
        m.y -= dt * 1.8;
        if (m.y < -3.6) m.y = 1.2;
      }
      pPositions[i * 3] = Math.cos(m.angle) * m.radius;
      pPositions[i * 3 + 1] = m.y + Math.sin(t * 2 + i) * 0.08;
      pPositions[i * 3 + 2] = Math.sin(m.angle) * m.radius;
    }
    pGeo.attributes.position.needsUpdate = true;

    // Update Audio Synth
    if (audioOn && osc1 && osc2) {
      const bf = 52 + (sim.tempK / 11500) * 140;
      osc1.frequency.setTargetAtTime(bf, audioCtx.currentTime, 0.08);
      osc2.frequency.setTargetAtTime(bf * 2 + sim.freqHz * 0.25, audioCtx.currentTime, 0.08);
    }

    // Update HUD & Oscilloscopes
    document.getElementById('hud-mp').textContent = `${sim.mp.toFixed(2)} / 14.5 MP`;
    const mult = sim.chainStep > 0 ? getChainScale(sim.chainStep).dmg.toFixed(2) : '1.00';
    document.getElementById('hud-chain').textContent = `Step ${sim.chainStep} (${mult}x)`;
    document.getElementById('hud-chain-sub').textContent = `Window: ${sim.comboTimer.toFixed(2)}s`;
    document.getElementById('hud-temp').textContent = `${Math.round(sim.tempK).toLocaleString()} K`;
    document.getElementById('hud-temp').style.color = col.hex;
    document.getElementById('hud-db').textContent = `Acoustic: ${sim.acousticDb} dB`;
    document.getElementById('hud-spin').textContent = sim.polarity;
    document.getElementById('hud-dp').textContent = `ΔP: ${Math.round(sim.dp)} Pa | Φ ${sim.phi.toFixed(2)}`;

    document.getElementById('lbl-temp').textContent = `${Math.round(sim.tempK).toLocaleString()} K`;
    document.getElementById('lbl-phi').textContent = sim.phi.toFixed(2);
    document.getElementById('lbl-dp').textContent = `${Math.round(sim.dp)} Pa`;
    document.getElementById('lbl-spin-fx').textContent = sim.polarity;
    document.getElementById('freq-left').textContent = `${Math.round(sim.freqHz)} Hz`;
    document.getElementById('freq-right').textContent = `${Math.round(sim.freqHz * 1.5)} Hz`;
    document.getElementById('center-readout').textContent =
      `${col.label} | ${Math.round(sim.tempK)} K | Φ ${sim.phi.toFixed(2)} | ΔP ${Math.round(sim.dp)} Pa | ${sim.energyGeV.toFixed(2)} GeV/fm³`;

    drawScope('scope-left', sim.freqHz, ampNorm, '#f97316', t, 0);
    drawScope('scope-right', sim.freqHz * 1.5, ampNorm, col.hex, t, 1.8);

    renderer.render(scene, camera);
  }
  requestAnimationFrame(animate);
})();
</script>
</body>
</html>
`````

### simulations/sector_01_courtyard_3d.html

`````html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Sector 01: Courtyard 3D Topology &amp; Spin Physics</title>
  <style>
    :root {
      --bg: #0b1120;
      --panel: #111827;
      --panel-2: #1e293b;
      --border: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --ok: #34d399;
      --warn: #f59e0b;
      --high: #c084fc;
      --danger: #f87171;
    }
    * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
    body { margin: 0; background: var(--bg); color: var(--text); padding: 12px; }
    .wrap { max-width: 960px; margin: 0 auto; }
    header { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px; flex-wrap: wrap; }
    h1 { margin: 0; font-size: 1.05rem; letter-spacing: 0.03em; }
    .clock { font-family: monospace; font-size: 0.85rem; color: var(--accent); background: var(--panel); padding: 4px 8px; border-radius: 6px; border: 1px solid var(--border); }
    .tabs { display: flex; gap: 6px; margin-bottom: 10px; }
    .tab { flex: 1; padding: 9px 6px; background: var(--panel); border: 1px solid var(--border); color: var(--text); border-radius: 8px; font-weight: 600; font-size: 0.84rem; cursor: pointer; }
    .tab.active { background: var(--accent); color: #0b1120; border-color: var(--accent); }
    .view { display: none; }
    .view.active { display: block; }
    canvas { width: 100%; height: 320px; background: radial-gradient(circle at 50% 35%, #162033 0%, #090d16 100%); border: 1px solid var(--border); border-radius: 10px; display: block; touch-action: none; margin-bottom: 10px; }
    .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 12px; margin-bottom: 10px; }
    .hint { font-size: 0.78rem; color: var(--muted); margin-bottom: 8px; }
    .row { margin: 8px 0; font-size: 0.85rem; }
    select, input[type=range] { width: 100%; margin-top: 4px; }
    select { padding: 7px; background: var(--panel-2); color: var(--text); border: 1px solid var(--border); border-radius: 6px; }
    .controls { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px; }
    button.action { padding: 10px; border: none; border-radius: 8px; font-weight: 700; background: var(--accent); color: #0b1120; cursor: pointer; }
    button.action.secondary { background: var(--panel-2); color: var(--text); border: 1px solid var(--border); }
    button.action:disabled { opacity: 0.45; cursor: not-allowed; }
    .log { font-family: monospace; font-size: 0.78rem; color: var(--ok); background: #090d16; border: 1px solid var(--border); border-radius: 8px; padding: 8px; height: 92px; overflow-y: auto; }
    .badge { display: inline-block; font-size: 0.72rem; font-weight: 700; padding: 2px 7px; border-radius: 999px; }
    .badge-blocked { background: rgba(245, 158, 11, 0.2); color: var(--warn); }
    .badge-open { background: rgba(52, 211, 153, 0.2); color: var(--ok); }
    .progress-bar { height: 8px; background: #090d16; border-radius: 4px; overflow: hidden; margin-top: 8px; }
    .progress-fill { height: 100%; background: var(--warn); width: 0%; transition: width 0.08s linear; }
    table { width: 100%; border-collapse: collapse; font-size: 0.8rem; }
    th, td { text-align: left; padding: 6px; border-bottom: 1px solid var(--border); }
    th { color: var(--accent); }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>SECTOR 01: COURTYARD 3D TOPOLOGY (SI METERS)</h1>
      <span id="simClock" class="clock">T+0.0s</span>
    </header>

    <div class="tabs">
      <button class="tab active" onclick="switchTab('sim', this)">1. 3D Physics</button>
      <button class="tab" onclick="switchTab('exits', this)">2. Exits &amp; States</button>
      <button class="tab" onclick="switchTab('codex', this)">3. Zone Codex</button>
    </div>

    <div id="sim" class="view active">
      <canvas id="canvas3d"></canvas>
      <div class="hint">Drag to orbit 3D camera &middot; Scroll or pinch to zoom &middot; Elevations synced to SI engine (+4.4m / 0.0m / -3.6m)</div>
      <div class="card">
        <div class="row">
          <label>Launch Zone: <strong id="zoneLabel">Balcony (+4.4 m | Wood Deck)</strong></label>
          <select id="launchZone" onchange="updateLaunchZone()">
            <option value="balcony">Balcony (+4.4 m | Wood Deck | &mu;=0.35, e=0.65)</option>
            <option value="courtyard">Open Courtyard (0.0 m | Cobblestone | &mu;=0.55, e=0.75)</option>
            <option value="basement">Basement (-3.6 m | Damp Concrete | &mu;=0.80, e=0.40)</option>
          </select>
        </div>
        <div class="row">
          <label>Spin / Torque Rate (&omega;): <strong id="spinVal">18</strong> rad/s</label>
          <input type="range" id="spinInput" min="-40" max="40" value="18" oninput="document.getElementById('spinVal').textContent=this.value" />
        </div>
        <div class="row">
          <label>Launch Impulse: <strong id="forceVal">65</strong> N&middot;s</label>
          <input type="range" id="forceInput" min="20" max="110" value="65" oninput="document.getElementById('forceVal').textContent=this.value" />
        </div>
        <div class="controls">
          <button class="action" onclick="launchProjectile()">Launch 3D Projectile</button>
          <button class="action secondary" onclick="resetBall()">Reset</button>
        </div>
      </div>
      <div id="simLog" class="log">[SYSTEM] 3D Sector 01 ready. Elevations: Balcony +4.4m, Courtyard 0.0m, Basement -3.6m.</div>
    </div>

    <div id="exits" class="view">
      <div class="card">
        <strong>Left Alleyway Exit (Narrow, 1.8m)</strong>
        <span id="leftStatus" class="badge badge-blocked">BLOCKED BY TRASH</span>
        <p style="font-size:0.84rem; color:var(--muted); margin:6px 0;">Requires 8.0s continuous effort to clear debris. Exposed to Courtyard &amp; Balcony line-of-sight.</p>
        <button class="action" id="btnLeft" onclick="startClearing('left')">Clear Left Trash (8s)</button>
        <div class="progress-bar"><div id="progLeft" class="progress-fill"></div></div>
      </div>
      <div class="card">
        <strong>Right Alleyway Exit (Narrow, 1.8m)</strong>
        <span id="rightStatus" class="badge badge-blocked">BLOCKED BY TRASH</span>
        <p style="font-size:0.84rem; color:var(--muted); margin:6px 0;">Compacted waste. Requires 12.0s to open passage. Exposed to Courtyard &amp; Balcony line-of-sight.</p>
        <button class="action" id="btnRight" onclick="startClearing('right')">Clear Right Trash (12s)</button>
        <div class="progress-bar"><div id="progRight" class="progress-fill"></div></div>
      </div>
      <div class="card">
        <strong>Central Stairwell Connector</strong>
        <span class="badge badge-open">OPEN TRANSITION</span>
        <p style="font-size:0.84rem; color:var(--muted); margin:6px 0;">Links Basement (-3.6m) &harr; Courtyard (0.0m) &harr; Balcony (+4.4m). Narrow stone steps (&mu;=0.70, e=0.30, 118 dB cap).</p>
      </div>
    </div>

    <div id="codex" class="view">
      <div class="card">
        <table>
          <thead>
            <tr><th>Zone</th><th>Elevation</th><th>Terrain</th><th>&mu; / e</th><th>Acoustic Cap</th></tr>
          </thead>
          <tbody id="codexBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    const WORLD_DATA = {
      zones: [
        { id: "balcony", name: "Balcony", y: 4.4, xMin: -8.0, xMax: -1.5, zMin: -4.0, zMax: 4.0, terrain: "Wood Deck", friction: 0.35, bounce: 0.65, capDb: 135, color: "#c084fc" },
        { id: "courtyard", name: "Open Courtyard", y: 0.0, xMin: -6.0, xMax: 6.0, zMin: -6.0, zMax: 6.0, terrain: "Cobblestone", friction: 0.55, bounce: 0.75, capDb: 135, color: "#34d399" },
        { id: "basement", name: "Basement", y: -3.6, xMin: 0.5, xMax: 8.5, zMin: -4.5, zMax: 4.5, terrain: "Damp Concrete", friction: 0.80, bounce: 0.40, capDb: 108, color: "#38bdf8" },
        { id: "stairwell", name: "Stairwell", y: 0.0, xMin: -8.5, xMax: -5.5, zMin: -2.0, zMax: 2.0, terrain: "Narrow Steps", friction: 0.70, bounce: 0.30, capDb: 118, color: "#94a3b8" }
      ],
      exits: {
        left: { clearTime: 8.0, progress: 0, open: false, clearing: false, x: -6.0, z: 0.0 },
        right: { clearTime: 12.0, progress: 0, open: false, clearing: false, x: 6.0, z: 0.0 }
      }
    };

    document.getElementById("codexBody").innerHTML = WORLD_DATA.zones.map(z => `
      <tr>
        <td><strong>${z.name}</strong></td>
        <td>${z.id === "stairwell" ? "-3.6m to +4.4m" : (z.y > 0 ? "+" : "") + z.y.toFixed(1) + " m"}</td>
        <td>${z.terrain}</td>
        <td>${z.friction.toFixed(2)} / ${z.bounce.toFixed(2)}</td>
        <td>${z.capDb} dB</td>
      </tr>
    `).join("");

    const canvas = document.getElementById("canvas3d");
    const ctx = canvas.getContext("2d");
    let simTime = 0;
    let yaw = 0.55, pitch = 0.42, camDist = 24;
    let dragging = false, lastX = 0, lastY = 0;

    const ball = { x: -6.5, y: 4.75, z: 0.0, vx: 0, vy: 0, vz: 0, spin: 0, angle: 0, r: 0.35, active: false, trail: [] };

    function resize() {
      const dpr = window.devicePixelRatio || 1;
      canvas.width = canvas.clientWidth * dpr;
      canvas.height = canvas.clientHeight * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener("resize", resize);
    resize();

    canvas.addEventListener("pointerdown", e => { dragging = true; lastX = e.clientX; lastY = e.clientY; });
    window.addEventListener("pointerup", () => { dragging = false; });
    window.addEventListener("pointermove", e => {
      if (!dragging) return;
      yaw += (e.clientX - lastX) * 0.008;
      pitch = Math.max(-0.2, Math.min(1.25, pitch + (e.clientY - lastY) * 0.008));
      lastX = e.clientX; lastY = e.clientY;
    });
    canvas.addEventListener("wheel", e => {
      e.preventDefault();
      camDist = Math.max(12, Math.min(42, camDist + e.deltaY * 0.02));
    }, { passive: false });

    function project(x, y, z) {
      const cy = Math.cos(yaw), sy = Math.sin(yaw);
      const cp = Math.cos(pitch), sp = Math.sin(pitch);
      const rx = x * cy - z * sy;
      const rz = x * sy + z * cy;
      const ry = y * cp - rz * sp;
      const dz = y * sp + rz * cp + camDist;
      const scale = (Math.min(canvas.clientWidth, canvas.clientHeight) * 1.15) / Math.max(2.0, dz);
      return { sx: canvas.clientWidth * 0.5 + rx * scale, sy: canvas.clientHeight * 0.55 - ry * scale, scale, dz };
    }

    function drawBox(x0, x1, y0, y1, z0, z1, fill, stroke) {
      const pts = [
        [x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1],
        [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]
      ].map(p => project(p[0], p[1], p[2]));
      const faces = [[0,1,2,3], [4,5,6,7], [0,1,5,4], [1,2,6,5], [2,3,7,6], [3,0,4,7]];
      faces.forEach((f, idx) => {
        ctx.beginPath();
        f.forEach((pi, i) => i === 0 ? ctx.moveTo(pts[pi].sx, pts[pi].sy) : ctx.lineTo(pts[pi].sx, pts[pi].sy));
        ctx.closePath();
        ctx.fillStyle = fill;
        ctx.globalAlpha = idx === 0 ? 0.36 : 0.16;
        ctx.fill();
        ctx.globalAlpha = 0.85;
        ctx.strokeStyle = stroke;
        ctx.lineWidth = 1.2;
        ctx.stroke();
      });
      ctx.globalAlpha = 1.0;
    }

    function logMsg(msg) {
      const log = document.getElementById("simLog");
      log.innerHTML += `<div>[T+${simTime.toFixed(1)}s] ${msg}</div>`;
      log.scrollTop = log.scrollHeight;
    }

    function updateLaunchZone() {
      const z = WORLD_DATA.zones.find(item => item.id === document.getElementById("launchZone").value);
      document.getElementById("zoneLabel").textContent = `${z.name} (${z.y > 0 ? "+" : ""}${z.y.toFixed(1)} m | ${z.terrain})`;
      resetBall();
    }

    function resetBall() {
      const z = WORLD_DATA.zones.find(item => item.id === document.getElementById("launchZone").value);
      ball.x = z.xMin + 1.2;
      ball.y = z.y + ball.r;
      ball.z = 0.0;
      ball.vx = 0; ball.vy = 0; ball.vz = 0;
      ball.spin = 0; ball.angle = 0; ball.active = false; ball.trail = [];
    }

    function launchProjectile() {
      resetBall();
      const force = parseFloat(document.getElementById("forceInput").value);
      const spin = parseFloat(document.getElementById("spinInput").value);
      ball.vx = force * 0.14;
      ball.vy = force * 0.085;
      ball.vz = (spin * 0.02);
      ball.spin = spin;
      ball.active = true;
      logMsg(`Launched from ${document.getElementById("launchZone").value.toUpperCase()} | Impulse=${force} N*s | Spin=${spin} rad/s`);
    }

    function startClearing(side) {
      const ex = WORLD_DATA.exits[side];
      if (ex.open || ex.clearing) return;
      ex.clearing = true;
      document.getElementById(side === "left" ? "btnLeft" : "btnRight").disabled = true;
      logMsg(`Clearing ${side.toUpperCase()} alleyway trash (${ex.clearTime.toFixed(0)}s)...`);
    }

    function switchTab(id, btn) {
      document.querySelectorAll(".tab").forEach(t => t.classList.remove("active"));
      document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById(id).classList.add("active");
      if (id === "sim") resize();
    }

    function step() {
      const dt = 0.016;
      simTime += dt;
      document.getElementById("simClock").textContent = `T+${simTime.toFixed(1)}s`;

      ["left", "right"].forEach(side => {
        const ex = WORLD_DATA.exits[side];
        if (ex.clearing && !ex.open) {
          ex.progress += dt;
          const pct = Math.min(100, (ex.progress / ex.clearTime) * 100);
          document.getElementById(side === "left" ? "progLeft" : "progRight").style.width = pct + "%";
          if (ex.progress >= ex.clearTime) {
            ex.open = true;
            ex.clearing = false;
            const badge = document.getElementById(side === "left" ? "leftStatus" : "rightStatus");
            badge.textContent = "OPEN EXIT";
            badge.className = "badge badge-open";
            logMsg(`${side.toUpperCase()} alleyway cleared — exit is now OPEN.`);
          }
        }
      });

      if (ball.active) {
        const magnusAy = ball.spin * ball.vx * 0.012;
        ball.vy += (-9.81 + magnusAy) * dt;
        ball.x += ball.vx * dt;
        ball.y += ball.vy * dt;
        ball.z += ball.vz * dt;
        ball.angle += ball.spin * dt;
        ball.trail.push([ball.x, ball.y, ball.z]);
        if (ball.trail.length > 60) ball.trail.shift();

        WORLD_DATA.zones.forEach(z => {
          if (z.id === "stairwell") return;
          if (ball.x >= z.xMin && ball.x <= z.xMax && ball.z >= z.zMin && ball.z <= z.zMax) {
            if (ball.y - ball.r <= z.y && ball.y + ball.r > z.y - 0.8 && ball.vy < 0) {
              ball.y = z.y + ball.r;
              ball.vy = -ball.vy * z.bounce;
              ball.vx = ball.vx * (1 - z.friction * 0.3) + (ball.spin * z.friction * 0.08);
              ball.spin *= (1 - z.friction * 0.45);
              if (Math.abs(ball.vy) > 0.7) {
                logMsg(`Impact ${z.name} (${z.terrain}) | Spin=${ball.spin.toFixed(1)} rad/s`);
              }
            }
          }
        });

        if (ball.y < -6.0) {
          ball.active = false;
          logMsg("Projectile fell below sector bounds.");
        }
      }

      draw();
      requestAnimationFrame(step);
    }

    function draw() {
      ctx.clearRect(0, 0, canvas.clientWidth, canvas.clientHeight);
      // Stairwell vertical shaft
      drawBox(-8.5, -5.5, -3.6, 4.4, -2.0, 2.0, "#334155", "#64748b");
      // Basement (-3.6m), Courtyard (0.0m), Balcony (+4.4m)
      WORLD_DATA.zones.filter(z => z.id !== "stairwell").forEach(z => {
        drawBox(z.xMin, z.xMax, z.y - 0.35, z.y, z.zMin, z.zMax, z.color, z.color);
        const lbl = project((z.xMin + z.xMax) * 0.5, z.y + 0.3, z.zMin);
        ctx.fillStyle = z.color;
        ctx.font = "bold 11px sans-serif";
        ctx.fillText(`${z.name} (${z.y > 0 ? "+" : ""}${z.y.toFixed(1)}m)`, lbl.sx - 45, lbl.sy);
      });

      // Trash blockers on Left & Right Courtyard Exits
      ["left", "right"].forEach(side => {
        const ex = WORLD_DATA.exits[side];
        const col = ex.open ? "#34d399" : "#f59e0b";
        drawBox(ex.x - 0.45, ex.x + 0.45, 0.0, ex.open ? 0.2 : 1.4, -0.9, 0.9, col, col);
      });

      // Trajectory trail
      if (ball.trail.length > 1) {
        ctx.beginPath();
        ball.trail.forEach((pt, idx) => {
          const p = project(pt[0], pt[1], pt[2]);
          idx === 0 ? ctx.moveTo(p.sx, p.sy) : ctx.lineTo(p.sx, p.sy);
        });
        ctx.strokeStyle = "rgba(56, 189, 248, 0.7)";
        ctx.lineWidth = 2;
        ctx.stroke();
      }

      // Spinning 3D projectile
      const bp = project(ball.x, ball.y, ball.z);
      const pr = Math.max(5, ball.r * bp.scale);
      ctx.save();
      ctx.translate(bp.sx, bp.sy);
      ctx.rotate(ball.angle);
      ctx.beginPath();
      ctx.arc(0, 0, pr, 0, Math.PI * 2);
      ctx.fillStyle = "#f8fafc";
      ctx.fill();
      ctx.strokeStyle = "#f87171";
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(-pr, 0);
      ctx.lineTo(pr, 0);
      ctx.stroke();
      ctx.restore();
    }

    resetBall();
    step();
  </script>
</body>
</html>
`````

### shaders/blackbody_stoich.glsl

`````glsl
#version 300 es
precision highp float;

in vec2 v_uv;
in float v_world_radius;
out vec4 fragColor;

uniform float u_time;
uniform float u_temp_k;   // 293 K to 11,500 K
uniform float u_phi;      // Equivalence Ratio (0.2 to 2.0, ~1.0 = Stoichiometric)
uniform float u_delta_p;  // Core pressure differential (-900 to +500 Pa)

void main() {
    vec2 p = v_uv;
    float r = length(p);
    if (r > 1.0) discard;

    float angle = atan(p.y, p.x);
    float spinSign = u_delta_p < 0.0 ? -1.0 : 1.0;
    float swirl = sin(angle * 6.0 + u_time * 7.0 * spinSign - r * 8.0) * 0.5 + 0.5;

    vec3 steamCol = vec3(0.580, 0.639, 0.722);
    vec3 orangeCol = vec3(0.976, 0.451, 0.086);
    vec3 cobaltCol = vec3(0.220, 0.741, 0.973);
    vec3 deepBlueCol = vec3(0.114, 0.306, 0.847);
    vec3 qgpViolet = vec3(0.753, 0.518, 0.988);
    vec3 qgpWhite = vec3(0.973, 0.980, 0.988);

    vec3 col = steamCol;
    if (u_temp_k < 650.0) {
        col = steamCol;
    } else if (u_temp_k < 1550.0) {
        col = mix(steamCol, orangeCol, clamp((u_temp_k - 650.0) / 900.0, 0.0, 1.0));
    } else if (u_temp_k < 4500.0) {
        float stoich = clamp(1.0 - abs(u_phi - 1.0) * 1.8, 0.0, 1.0);
        vec3 blueCore = mix(deepBlueCol, cobaltCol, clamp((u_temp_k - 1550.0) / 1000.0, 0.0, 1.0));
        col = mix(orangeCol, blueCore, stoich);
    } else {
        float qgpMix = clamp((u_temp_k - 4500.0) / 7000.0, 0.0, 1.0);
        col = mix(qgpViolet, qgpWhite, qgpMix);
    }

    float falloff = smoothstep(1.0, 0.08, r);
    float alpha = clamp(falloff * (0.6 + 0.4 * swirl), 0.0, 1.0);
    fragColor = vec4(col * (0.85 + 0.65 * falloff), alpha);
}
`````

### shaders/blackbody_stoich.vert

`````glsl
#version 300 es
precision highp float;

layout(location = 0) in vec3 a_position; // Quad vertices [-1.0, 1.0]
layout(location = 1) in vec2 a_uv;       // UV coordinates [-1.0, 1.0]

uniform mat4 u_model;
uniform mat4 u_view;
uniform mat4 u_projection;
uniform float u_radius_m;  // Physical AoE radius in meters (e.g., 1.4m core to 13.4m Chain 7)
uniform bool u_billboard;  // True for spherical cores/vortices, False for flat ground/wall wards

out vec2 v_uv;
out float v_world_radius;

void main() {
    v_uv = a_uv;
    v_world_radius = u_radius_m;

    vec3 scaledPos = a_position * u_radius_m;

    if (u_billboard) {
        mat4 modelView = u_view * u_model;
        modelView[0][0] = u_radius_m; modelView[0][1] = 0.0; modelView[0][2] = 0.0;
        modelView[1][0] = 0.0; modelView[1][1] = u_radius_m; modelView[1][2] = 0.0;
        modelView[2][0] = 0.0; modelView[2][1] = 0.0; modelView[2][2] = u_radius_m;
        gl_Position = u_projection * modelView * vec4(a_position, 1.0);
    } else {
        gl_Position = u_projection * u_view * u_model * vec4(scaledPos, 1.0);
    }
}
`````

### shaders/telemetry_hud.glsl

`````glsl
#version 300 es
precision highp float;

in vec2 v_uv; // [0.0, 1.0] across telemetry panel
out vec4 fragColor;

uniform float u_time;
uniform float u_freq_hz;    // Driven by Karman flutter (12 Hz) or Rijke Horn (180-260 Hz)
uniform float u_amplitude;  // Normalized pressure amplitude (abs(deltaP) / 580.0)
uniform vec3 u_wave_color;  // Match active Spin Polarity hex

void main() {
    float y = v_uv.y - 0.5;
    float visualFreq = clamp(u_freq_hz * 0.5, 2.0, 30.0);
    float wave = sin(v_uv.x * visualFreq * 6.28318 - u_time * 8.0) * (0.35 * u_amplitude);
    wave += cos(v_uv.x * visualFreq * 12.566 + u_time * 5.0) * (0.08 * u_amplitude);

    float dist = abs(y - wave);
    float beam = smoothstep(0.025, 0.004, dist);
    float glow = smoothstep(0.12, 0.0, dist) * 0.35;

    float grid = step(0.96, fract(v_uv.x * 10.0)) + step(0.96, fract(v_uv.y * 4.0));
    vec3 col = u_wave_color * (beam + glow) + vec3(0.15, 0.25, 0.35) * grid * 0.25;

    fragColor = vec4(col, clamp(beam + glow + grid * 0.15, 0.0, 1.0));
}
`````

### godot_addon/addons/pragmatist_3d/shaders/blackbody_stoich.gdshader

`````glsl
shader_type spatial;
render_mode blend_add, unshaded, cull_disabled;

// Godot 4 equivalent of shaders/blackbody_stoich.glsl and unreal_engine/M_BlackbodyStoich_HLSL.hlsl
uniform float u_temp_k : hint_range(293.0, 15000.0) = 1920.0;
uniform float u_phi : hint_range(0.2, 2.0) = 1.0;
uniform float u_delta_p : hint_range(-900.0, 500.0) = -580.0;
uniform float u_karman_hz : hint_range(1.0, 40.0) = 20.0;

void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float r = length(p);
	if (r > 1.0) {
		discard;
	}

	float angle = atan(p.y, p.x);
	float spin_sign = u_delta_p < 0.0 ? -1.0 : 1.0;
	float swirl = sin(angle * 6.0 + TIME * 7.0 * spin_sign - r * 8.0) * 0.5 + 0.5;
	float flutter = 0.92 + 0.08 * sin(TIME * u_karman_hz * 0.5);

	vec3 steam_col = vec3(0.580, 0.639, 0.722);
	vec3 orange_col = vec3(0.976, 0.451, 0.086);
	vec3 cobalt_col = vec3(0.220, 0.741, 0.973);
	vec3 deep_blue_col = vec3(0.114, 0.306, 0.847);
	vec3 qgp_violet = vec3(0.753, 0.518, 0.988);
	vec3 qgp_white = vec3(0.973, 0.980, 0.988);

	vec3 col = steam_col;
	float boost = 1.0;

	if (u_temp_k < 650.0) {
		col = steam_col;
		boost = 0.55;
	} else if (u_temp_k < 1550.0) {
		float t = clamp((u_temp_k - 650.0) / 900.0, 0.0, 1.0);
		col = mix(steam_col, orange_col, t);
		boost = 1.8;
	} else if (u_temp_k < 4500.0) {
		float stoich = clamp(1.0 - abs(u_phi - 1.0) * 1.8, 0.0, 1.0);
		vec3 blue_core = mix(deep_blue_col, cobalt_col, clamp((u_temp_k - 1550.0) / 2950.0, 0.0, 1.0));
		col = mix(orange_col, blue_core, stoich);
		boost = 2.8;
	} else {
		float t = clamp((u_temp_k - 4500.0) / 7000.0, 0.0, 1.0);
		col = mix(qgp_violet, qgp_white, t);
		boost = 4.2;
	}

	float edge_fade = smoothstep(1.0, 0.15, r);
	ALBEDO = col * (0.75 + 0.35 * swirl) * boost * flutter;
	ALPHA = edge_fade * clamp(0.45 + 0.55 * swirl, 0.0, 1.0);
}
`````

### tests/test_engine.py

`````python
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "simulation"))

import pragmatist_engine as pe


class TestPragmatistEngine(unittest.TestCase):
    def test_all_json_files_valid(self):
        json_files = [
            "config/world_constants.json",
            "config/spin_polarity_matrix.json",
            "config/progression_gates.json",
            "entities/kinematics.json",
            "entities/weapons_catalysts.json",
            "prompts/vfx_pipeline_config.json",
            "config/laws.json",
        ]
        for rel in json_files:
            path = REPO_ROOT / rel
            self.assertTrue(path.exists(), f"Missing {rel}")
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.assertIsInstance(data, dict)

    def test_projectile_fusion_collisions(self):
        wind = pe.ElementProjectile("wind-1", "wind", 0.0, 0.0, 0.0, 1.0, 500.0, 100.0)
        fire = pe.ElementProjectile("fire-1", "fire", 0.5, 0.0, 0.0, 1.0, 1920.0, 200.0)
        fused = pe.resolve_projectile_collision(wind, fire)
        self.assertIsNotNone(fused)
        self.assertEqual(fused["element"], "blue_flame")
        self.assertEqual(fused["temperature_k"], 2420.0)
        self.assertEqual(fused["color_hex"], "#F8FAFC")

        ion = pe.ElementProjectile("ion-1", "ion", 0.0, 0.0, 0.0, 1.0, 8000.0, 100.0)
        blue = pe.resolve_projectile_collision(fire, ion)
        self.assertIsNotNone(blue)
        self.assertGreater(blue["temperature_k"], 4500)
        self.assertLess(blue["temperature_k"], 8000)
        self.assertEqual(blue["color_hex"], "#38BDF8")

        far_earth = pe.ElementProjectile("earth-1", "earth", 20.0, 0.0, 0.0, 1.0, 500.0, 100.0)
        self.assertIsNone(pe.resolve_projectile_collision(wind, far_earth))
        earth = pe.ElementProjectile("earth-1", "earth", 0.0, 0.0, 0.0, 1.0, 500.0, 100.0)
        self.assertIsNone(pe.resolve_projectile_collision(wind, earth))

    def test_projectile_extinguish_outputs(self):
        weak_fire = pe.ElementProjectile("fire-weak", "fire", 0.0, 0.0, 0.0, 1.0, 700.0, 100.0)
        weak_water = pe.ElementProjectile("water-weak", "water", 0.2, 0.0, 0.0, 1.0, 700.0, 120.0)
        destroyed = pe.resolve_projectile_collision(weak_fire, weak_water)
        self.assertEqual(destroyed["outcome"], "extinguished_both")

        strong_fire = pe.ElementProjectile("fire-strong", "fire", 0.0, 0.0, 0.0, 1.0, 2200.0, 400.0)
        weak_water = pe.ElementProjectile("water-weak", "water", 0.2, 0.0, 0.0, 1.0, 700.0, 100.0)
        survived = pe.resolve_projectile_collision(strong_fire, weak_water)
        self.assertEqual(survived["outcome"], "survivor")
        self.assertEqual(survived["projectiles"][0]["force_n"], 320.0)

    def test_legal_vanguard_permutation_in_basement(self):
        res = pe.generate_tactical_permutation(
            "Armored_Vanguard", terrain="basement_y_neg3_6", available_mp=14.5, desired_steps=5
        )
        self.assertTrue(res["valid_disciplined_sequence"], res["violations"])
        self.assertLessEqual(res["peak_acoustic_db"], 108)
        self.assertLessEqual(res["total_mp_spent"], 14.5)
        self.assertFalse(res["agent_stacking_violation"])

    def test_illegal_agent_stacking_detection(self):
        steps = [
            pe.ActionStep("C4", 0.0, (0, 0, 0), "0-Spin", 0.0, 120, 293, 70, True),
            pe.ActionStep("C3", 0.1, (0, 0, 0), "0-Spin", 0.0, 110, 295, 72, True),
            pe.ActionStep("AC8", 0.2, (0, 0, 0), "CCW+CC", 2.5, 3800, 11500, 135, False),
        ]
        res = pe.evaluate_permutation(steps, max_mp=14.5, terrain="open_courtyard")
        self.assertFalse(res["valid_disciplined_sequence"])
        self.assertTrue(res["agent_stacking_triggered"])
        self.assertGreaterEqual(res["peak_acoustic_db"], 165)

    def test_chain_pair_scaling_and_length_limit(self):
        neutral_steps = [
            pe.ActionStep("C4", 0.0, (0, 0, 0), "0-Spin", 0.0, 120, 293, 70, False),
            pe.ActionStep("C3", 0.1, (0, 0, 0), "0-Spin", 0.0, 110, 295, 72, False),
        ]
        neutral = pe.evaluate_permutation(neutral_steps, max_mp=14.5)
        self.assertGreater(neutral["damage_multiplier"], 1.0)

        synergistic_steps = [
            pe.ActionStep("C1", 0.0, (0, 0, 0), "CCW+CC", 1.25, 680, 293, 74, False),
            pe.ActionStep("AC1", 0.1, (0, 0, 0), "CCW+CC", 2.0, 1100, 1920, 95, False),
        ]
        synergistic = pe.evaluate_permutation(synergistic_steps, max_mp=14.5)
        self.assertGreater(synergistic["damage_multiplier"], neutral["damage_multiplier"])

        over_limit = [
            pe.ActionStep(str(index), float(index), (0, 0, 0), "0-Spin", 0.0, 100, 293, 50, False)
            for index in range(8)
        ]
        result = pe.evaluate_permutation(over_limit, max_mp=14.5)
        self.assertTrue(any("CHAIN_LENGTH_EXCEEDED" in violation for violation in result["violations"]))

    def test_ai_counter_states(self):
        sniper_blind = pe.evaluate_ai_counter_state(
            "Overwatch_Sniper", pe.VoxelState(opacity=0.72, elevation_y_m=4.4)
        )
        self.assertEqual(sniper_blind["state"], "LASER_LOCK_BROKEN")

        mage_sunk = pe.evaluate_ai_counter_state(
            "Stationary_Mage", pe.VoxelState(poison_mol_m3=0.85, elevation_y_m=-3.6)
        )
        self.assertEqual(mage_sunk["state"], "LEYLINE_RING_CONTAMINATED")

        aerial_down = pe.evaluate_ai_counter_state(
            "Aerial_Arch_Mage",
            pe.VoxelState(acoustic_hz=220, acoustic_db=120, has_rupert_trap=True),
        )
        self.assertEqual(aerial_down["state"], "HOVER_DISRUPTED_FREEFALL")
        self.assertTrue(aerial_down["trap_triggered"])

    def test_ue5_csv_export(self):
        paths = pe.export_ue5_datatables()
        self.assertEqual(len(paths), 3)
        for p in paths:
            self.assertTrue(p.exists())
            self.assertGreater(p.stat().st_size, 100)



    def test_godot_addon_structure_and_sync(self):
        addon = REPO_ROOT / "godot_addon" / "addons" / "pragmatist_3d"
        required = [
            REPO_ROOT / "godot_addon" / "project.godot",
            addon / "plugin.cfg",
            addon / "plugin.gd",
            addon / "core" / "pragmatist_core.gd",
            addon / "nodes" / "pragmatist_spin_vortex_3d.gd",
            addon / "nodes" / "pragmatist_voxel_grid_3d.gd",
            addon / "shaders" / "blackbody_stoich.gdshader",
            addon / "README_GODOT_IMPORT.md",
        ]
        for p in required:
            self.assertTrue(p.exists(), f"Missing Godot file: {p}")

        cfg_text = (addon / "plugin.cfg").read_text(encoding="utf-8")
        self.assertIn('script="plugin.gd"', cfg_text)

        # Verify byte-for-byte JSON parity between canonical configs and Godot addon data/
        pairs = [
            ("config/world_constants.json", "world_constants.json"),
            ("config/spin_polarity_matrix.json", "spin_polarity_matrix.json"),
            ("config/progression_gates.json", "progression_gates.json"),
            ("entities/kinematics.json", "kinematics.json"),
            ("entities/weapons_catalysts.json", "weapons_catalysts.json"),
            ("config/laws.json", "laws.json"),
        ]
        for src_rel, dst_name in pairs:
            src_data = json.loads((REPO_ROOT / src_rel).read_text(encoding="utf-8"))
            dst_data = json.loads((addon / "data" / dst_name).read_text(encoding="utf-8"))
            self.assertEqual(src_data, dst_data, f"Godot JSON mismatch for {dst_name}")

    def test_unreal_plugin_structure_and_scale(self):
        uplugin = REPO_ROOT / "unreal_engine" / "Plugins" / "Pragmatist3D" / "Pragmatist3D.uplugin"
        header = REPO_ROOT / "unreal_engine" / "Plugins" / "Pragmatist3D" / "Source" / "Pragmatist3D" / "Public" / "PragmatistTypes.h"
        self.assertTrue(uplugin.exists(), "Missing Pragmatist3D.uplugin")
        self.assertTrue(header.exists(), "Missing PragmatistTypes.h")
        meta = json.loads(uplugin.read_text(encoding="utf-8"))
        self.assertEqual(meta["FriendlyName"], "The Pragmatist 3D")
        header_txt = header.read_text(encoding="utf-8")
        for struct_name in ["FPragmatistEntityRow", "FPragmatistSpinRow", "FPragmatistActionRow"]:
            self.assertIn(struct_name, header_txt)

    def test_github_pages_and_ci_files(self):
        for rel in [
            ".gitignore",
            ".github/workflows/pages.yml",
            ".github/workflows/ci.yml",
            "index.html",
            "simulations/manifest.json",
            "CONTRIBUTING_PHONE_GUIDE.md",
            "scripts/sync_all_targets.py",
        ]:
            self.assertTrue((REPO_ROOT / rel).exists(), f"Missing GitHub file: {rel}")

        manifest = json.loads((REPO_ROOT / "simulations" / "manifest.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(manifest["simulators"]), 1)
        for sim in manifest["simulators"]:
            self.assertTrue((REPO_ROOT / sim["file"]).exists(), f"Missing simulator: {sim['file']}")

    def test_shader_temperature_thresholds_consistent(self):
        shader_files = [
            REPO_ROOT / "shaders" / "blackbody_stoich.glsl",
            REPO_ROOT / "unreal_engine" / "M_BlackbodyStoich_HLSL.hlsl",
            REPO_ROOT / "godot_addon" / "addons" / "pragmatist_3d" / "shaders" / "blackbody_stoich.gdshader",
        ]
        for sf in shader_files:
            txt = sf.read_text(encoding="utf-8")
            for threshold in ["650.0", "1550.0", "4500.0"]:
                self.assertIn(threshold, txt, f"{sf.name} missing threshold {threshold}")



    def test_lvl1_and_lore_addons_non_breaking(self):
        lvl1 = json.loads((REPO_ROOT / "levels" / "sector_01_courtyard.json").read_text(encoding="utf-8"))
        lore = json.loads((REPO_ROOT / "config" / "world_lore_extensions.json").read_text(encoding="utf-8"))

        # Verify Sector 01 SI elevations align with canonical kinematics/terrain
        zone_map = {z["id"]: z for z in lvl1["zones"]}
        self.assertEqual(zone_map["balcony"]["elevation_y_m"], 4.4)
        self.assertEqual(zone_map["courtyard"]["elevation_y_m"], 0.0)
        self.assertEqual(zone_map["basement"]["elevation_y_m"], -3.6)
        self.assertEqual(zone_map["basement"]["max_safe_db"], 108)

        # Verify Lore extensions include all 4 precursor methods & suppression/debt rules
        self.assertEqual(len(lore["precursor_methods"]), 4)
        self.assertEqual(lore["suppression_and_debt_variables"]["heart_mana_suppression_cap_pct"], 90)
        self.assertEqual(len(lore["conjuration_system"]["tiers"]), 3)

        # Verify Godot addon synced copies match byte-for-byte
        godot_data = REPO_ROOT / "godot_addon" / "addons" / "pragmatist_3d" / "data"
        self.assertEqual(lvl1, json.loads((godot_data / "sector_01_courtyard.json").read_text(encoding="utf-8")))
        self.assertEqual(lore, json.loads((godot_data / "world_lore_extensions.json").read_text(encoding="utf-8")))



    def test_lore_book_and_assets_present(self):
        lore_html = (REPO_ROOT / "lore_book.html").read_text(encoding="utf-8")
        lore_md = (REPO_ROOT / "lore" / "00_compound_lore_bible.md").read_text(encoding="utf-8")
        bosses = json.loads((REPO_ROOT / "config" / "boss_encounters_12_5.json").read_text(encoding="utf-8"))
        loadouts = json.loads((REPO_ROOT / "config" / "loadouts_m0_m18.json").read_text(encoding="utf-8"))
        codex = json.loads((REPO_ROOT / "config" / "codex_master_nodes.json").read_text(encoding="utf-8"))
        self.assertGreater(len(lore_md), 10000)
        self.assertGreater(len(lore_html), 500000)
        self.assertEqual(bosses["total_bosses"], 12.5)
        self.assertEqual(len(bosses["bosses"]), 13)
        self.assertEqual(len(loadouts["loadouts"]), 4)
        self.assertGreaterEqual(codex["total_nodes"], 750)
        self.assertTrue((REPO_ROOT / "assets" / "images" / "sector_01_courtyard_plate.jpg").exists())
        self.assertTrue((REPO_ROOT / "assets" / "images" / "stoich_flame_vs_sovereign_plate.jpg").exists())



    def test_video_and_image_media_bundle(self):
        vids = list((REPO_ROOT / "assets" / "videos").glob("*.mp4")) + list((REPO_ROOT / "assets" / "videos").glob("*.webm"))
        self.assertGreaterEqual(len(vids), 11, f"Expected >= 11 HD videos, found {len(vids)}")
        for img_name in [
            "mc_courtyard_keyframe.png",
            "book3_crucible_5v6_spec.png",
            "sector_01_courtyard_plate.jpg",
            "stoich_flame_vs_sovereign_plate.jpg",
        ]:
            self.assertTrue((REPO_ROOT / "assets" / "images" / img_name).exists(), f"Missing {img_name}")


if __name__ == "__main__":
    unittest.main()
`````

