import base64
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(".")
REPO = ROOT / "artifacts/file_generation/ttl=63d/intermediate/repo_stage/pragmatist-3d-engine"
PLATES_DIR = ROOT / "artifacts/file_generation/ttl=63d/intermediate/plates_opt"
THUMBS_DIR = ROOT / "artifacts/file_generation/ttl=63d/intermediate/video_thumbs"
OUT_INTERMEDIATE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/pragmatist_interactive_lore_book_v3.html"
OUT_FINAL = ROOT / "artifacts/file_generation/ttl=63d/output/pragmatist_interactive_lore_book.html"
OUT_ZIP = ROOT / "artifacts/file_generation/ttl=63d/output/pragmatist-3d-engine.zip"


def load_json(rel):
    return json.loads((REPO / rel).read_text())


def write_repo_json(rel, data):
    txt = json.dumps(data, indent=2)
    (REPO / rel).write_text(txt)
    godot_data = REPO / "godot_addon/addons/pragmatist_3d/data" / Path(rel).name
    if godot_data.parent.exists():
        godot_data.write_text(txt)


def build_canonical_loadouts_m0_m18():
    return {
        "schema_version": "1.2.0",
        "scope": "Months 0-18 Chronological Field Loadouts (2 distinct loadouts for Months 0-6 + M7-12 + M13-18)",
        "loadouts": [
            {
                "id": "LD_M0_3",
                "code": "LOAD-1A",
                "era": "Months 0-3 (First 6 Months - Kit 1 of 2)",
                "name": "Rookie Scavenger & Alley Improv Kit",
                "mp_pool": "10.0 MP (40-80% waste)",
                "carry_rig": "Scavenger pouch + canvas satchel packed with straw isolation",
                "armor": "Layered street cloak & leather bracers (no chain mail yet)",
                "weapons_and_vessels": [
                    "Blunt wooden/iron club & field shovel (0 MP)",
                    "Tiny vials (1-2 oz) of crude irritant dust & sulfur",
                    "Quartz dust & dry soil catalyst pouches",
                    "Water canteen for basic condensation/mist tests"
                ],
                "tactical_role": "Blind-spot alley ambushes, early catalyst discovery, low-cost trial-and-error survival.",
                "linked_bosses": ["boss_01"],
                "plate": "p02",
                "acoustic_typical_db": 86
            },
            {
                "id": "LD_M4_6",
                "code": "LOAD-1B",
                "era": "Months 4-6 (First 6 Months - Kit 2 of 2)",
                "name": "Vanguard Ambush Heavy Bandolier Kit (Phase 3)",
                "mp_pool": "10.5-11.0 MP (improving catalyst discipline)",
                "carry_rig": "Padded split chest bandolier (4-6 live units) + utility belt with quick-release leather toggles (1.0 s blind draw)",
                "armor": "Looted Vanguard chain mail under dark hooded mantle",
                "weapons_and_vessels": [
                    "Iron flanged mace (0 MP melee anchor)",
                    "Hypergolic impact globes (4-6 oz) [Bomb]",
                    "Iron-banded directional breaching tube (8-12 oz) [Bomb]",
                    "Fragile oxygen-eating toxin vials (2 oz) [Bio-Weapon]",
                    "Thickened Molotov flask (8 oz) [Area Denial]"
                ],
                "tactical_role": "High-impulse ambush against armored Vanguard patrols before transitioning to covert cult heists.",
                "linked_bosses": ["boss_01", "boss_03"],
                "plate": "p05",
                "acoustic_typical_db": 124
            },
            {
                "id": "LD_M7_12",
                "code": "LOAD-2",
                "era": "Months 7-12 (Cult Raids & M12 Pre-Staged Trap)",
                "name": "Death Cult Stealth Heist & Duster Kit (Phase 4)",
                "mp_pool": "11.2-11.5 MP (3 MP trimmed catalyst standard)",
                "carry_rig": "Compact silenced leather heist pack + slim inner belt pouch + Month 12 utility duster backpack",
                "armor": "Silenced matte-black cloak & muffled boots (zero glass clatter)",
                "weapons_and_vessels": [
                    "Acid lock-dissolver dropper (1 oz)",
                    "Silent sedative vapor vials (2 oz) [Bio-Weapon]",
                    "Blackout escape smoke globe (4 oz) [Area Denial]",
                    "Blight-Ash ward dampener pouch [Magic-Infused]",
                    "1 concealed flash-breach tube (final resort)",
                    "Rigid leather scroll tubes (stolen cult spellbooks & runes)",
                    "Pre-staged Month 12 leyline ward chemical cache"
                ],
                "tactical_role": "Silent infiltration, cultist spellbook looting, copper/quartz acquisition, and staging the Month 12 Sovereign I leyline trap.",
                "linked_bosses": ["boss_02", "boss_03"],
                "plate": "p05",
                "acoustic_typical_db": 68
            },
            {
                "id": "LD_M13_18",
                "code": "LOAD-3",
                "era": "Months 13-18 (Suppression Crash & Off-Dossier Pivot)",
                "name": "Suppressed Saboteur & Primary Bard Pivot Kit",
                "mp_pool": "11.8-12.25 raw / 3.0-5.0 MP effective floor (85% Suppression Lock)",
                "carry_rig": "Low-recoil medium-range harness + side-facing silent draw pouches + pain-pill case",
                "armor": "Lightweight mobile saboteur rig (zero heavy recoil launchers or bows)",
                "weapons_and_vessels": [
                    "4-Carrier Split Flasks: Oil (fire req), Mist (fire opt), Vapor (silent/flash), Cologne (alcohol cold stealth)",
                    "Copper-dust static pouches (Aerosol Shock Net counter to Dampener mist)",
                    "0.05-0.1 mm Smother & Slip abrasive clouds",
                    "Instrument-less Primary Bard vocal cues (The Boo, The Cheer, The Whistle)",
                    "Gunner-compressed 1-2 beat prototype side-grades (post-Wk 4 recruitment)"
                ],
                "tactical_role": "Surviving the M18 suppression crash and 10-day solo Hunting Unit pin by breaking the enemy's fire-only dossier.",
                "linked_bosses": ["boss_04", "boss_05"],
                "plate": "p04",
                "acoustic_typical_db": 96
            }
        ]
    }


def build_canonical_12_5_bosses():
    return {
        "schema_version": "1.2.0",
        "total_bosses": 12.5,
        "notes": "Canonical 12.5-Boss Gauntlet across Months 0-60. Boss #12.5 (Sovereign IV) is an asymmetric fail-safe finale rather than a direct combat slugfest.",
        "bosses": [
            {"id": "boss_01", "num": "01", "era": "Months 0-6 (Book 1)", "name": "Vanguard Scavenger Captain", "archetype": "Armored Patrol Enforcer", "loadout": "LD_M0_3 / LD_M4_6", "mp_req": 3.0, "temp_k": 1150, "db": 112, "terrain": "corridor", "plate": "p06", "video": "alley_dual_helix_vapor.mp4", "summary": "Early-arc armored Vanguard ambush; tests blunt hardware, 4-6 oz hypergolic globes, and directional breaching tubes under 10 MP waste constraints."},
            {"id": "boss_02", "num": "02", "era": "Month 12 (Book 1 Culmination)", "name": "Sovereign I — Imperial Vanguard Apex", "archetype": "First-Tier Sovereign Authority", "loadout": "LD_M7_12", "mp_req": 3.0, "temp_k": 2400, "db": 152, "terrain": "courtyard", "plate": "p06", "video": "courtyard_wind_shield_detonation.mp4", "summary": "Pre-staged leyline ward trap where a 3-tier nested misfire hits an infinite rigid leyline tamp, producing a jagged M4.0-4.5 seismic spike and triggering the High-Command M12 Forensic Dossier."},
            {"id": "boss_03", "num": "03", "era": "Months 7-16 (Book 1-2)", "name": "Death Cult Zealot Overseer", "archetype": "Ritualist & Ward Keeper", "loadout": "LD_M7_12", "mp_req": 3.0, "temp_k": 900, "db": 84, "terrain": "basement", "plate": "p05", "video": "courtyard_full_combat_reel.mp4", "summary": "Stealth heist & retaliation encounters inside subterranean shrines; yields looted spellbooks, copper filings, and quartz dust using silent sedative vapor and Blight-Ash dampeners."},
            {"id": "boss_04", "num": "04", "era": "Months 17-18 (Book 2 Crash)", "name": "The M18 Suppression Ambush Enforcer", "archetype": "Heart-Mana Lock Catalyst", "loadout": "LD_M13_18", "mp_req": 3.0, "temp_k": 1400, "db": 118, "terrain": "corridor", "plate": "p07", "video": "pressure_launcher_ignition_closeup.mp4", "summary": "Catastrophic encounter locking the MC at 85% suppression (3-5 MP effective floor on pain pills, 5-6% below the 90/91% cardiac arrest ceiling)."},
            {"id": "boss_05", "num": "05", "era": "Post-M18 Wk 2 (Book 3 Crucible)", "name": "6-Man Anti-Antimage Hunting Unit", "archetype": "Dossier-Built Counter-Squad", "loadout": "LD_M13_18", "mp_req": 3.0, "temp_k": 1600, "db": 106, "terrain": "corridor", "plate": "p08", "video": "courtyard_spin_orb_and_blast.mp4", "summary": "10-day solo pin followed by Core 5 vs. 6-Man Crucible (Sniper, Dragoon, Green Mage, Alchemist Counter, Dampener, Armored Blast Vanguard); defeated via Primary Bard pivot + Bait Dampener Mist -> Copper Static + wall ricochets."},
            {"id": "boss_06", "num": "06", "era": "Months 20-23 (Late Book 3)", "name": "Rival Guild Tactical Commander", "archetype": "Organized Mercenary Squad Lead", "loadout": "LD_M13_18", "mp_req": 4.5, "temp_k": 1920, "db": 114, "terrain": "courtyard", "plate": "p08", "video": "courtyard_full_combat_reel.mp4", "summary": "Pre-23.5 Core 5 squad benchmark testing Gunner (~118 IQ) 1-2 beat compression and Red Mage foil multipliers before the Month 23.5 field cap lift."},
            {"id": "boss_07", "num": "07", "era": "Months 24-30 (Book 4)", "name": "Apex Wyvern — Aerial Predator", "archetype": "High-Altitude Monster Boss", "loadout": "Post-23.5 Book 4 Modular Kit", "mp_req": 7.5, "temp_k": 1920, "db": 128, "terrain": "courtyard", "plate": "p04", "video": "coast_blackbody_progression.mp4", "summary": "First major Post-23.5 8-field squad + Book 4 Chemist & Engineer R&D encounter; stress-tests aerial ceiling limits (45 m) and breath-carbine vector ballistics."},
            {"id": "boss_08", "num": "08", "era": "Months 32-38 (Book 4)", "name": "Curator High-Inquisitor", "archetype": "Entropy-Suppression Warden", "loadout": "Post-23.5 Battery Burst Kit", "mp_req": 9.0, "temp_k": 1450, "db": 104, "terrain": "corridor", "plate": "p09", "video": "coast_counter_shear_closeup.mp4", "summary": "Deploys Zones of Order entropy suppression that hard-counter chemical ignition; broken using Precharged Item Battery Discharge bursts."},
            {"id": "boss_09", "num": "09", "era": "Months 38-41 (Book 4-5)", "name": "The Hollowed Apex", "archetype": "6.1 m Inverse-Spin Siphon", "loadout": "Post-23.5 Chemical Acid Kit", "mp_req": 6.0, "temp_k": 520, "db": 98, "terrain": "basement", "plate": "p03", "video": "alley_dual_helix_vapor.mp4", "summary": "Projects a 6.1 m inverse-spin vacuum siphon that strips raw mana spells; countered via physical chemical acid and 0-MP mechanical hardware."},
            {"id": "boss_10", "num": "10", "era": "Months 40-42 (Book 5)", "name": "Ozma / Eva — The Breach Anomaly", "archetype": "Partial Ward/Dimensional Breach", "loadout": "M36 Full Recovery Kit", "mp_req": 13.5, "temp_k": 2200, "db": 126, "terrain": "courtyard", "plate": "p09", "video": "coast_cobalt_beam_discharge.mp4", "summary": "Anomalous partial breach encounter preceding Rudy; validates 100% MP recovery (13.6-14.5 MP) and full 8-field specialist coordination."},
            {"id": "boss_11", "num": "11", "era": "Months 42-48 (Book 5)", "name": "Rudy — The Natural Instant-Charge Prodigy", "archetype": "Natural High-IQ (>150s) Apex", "loadout": "M42 Live-Bait Trickle Kit", "mp_req": 14.0, "temp_k": 6800, "db": 158, "terrain": "basement", "plate": "p03", "video": "coast_cobalt_beam_discharge.mp4", "summary": "Combines 6-spin mastery, stationary instant-charge, 500-1,000+ MP combustion, and town-level thunderbolts; defeated via MC live-bait + decoupled low-amperage trickle triggering an M5.5+ bunker blast."},
            {"id": "boss_12", "num": "12", "era": "Months 53-57 (Book 5-6)", "name": "The Angel — 386k-Relic Celestial Apex", "archetype": "Autonomous Celestial Arsenal", "loadout": "M53 Team Gold-197 QGP Kit", "mp_req": 14.5, "temp_k": 11500, "db": 140, "terrain": "courtyard", "plate": "p10", "video": "qgp_magnetic_vortex_telemetry.mp4", "summary": "Autonomous celestial entity commanding 386,000 summoned armaments with a 5-7 day lesser-tether burnout; exclusive post-M53 target of the team Gold-197 QGP Lorentz-pinch Shell ambush."},
            {"id": "boss_12_5", "num": "12.5", "era": "Month 60 Finale (Book 6)", "name": "Sovereign IV — Absolute Transmutation Tyrant", "archetype": "4-40M Permanent Fixer (Asymmetric 0.5 Boss)", "loadout": "M60 Heavy Fail-Safe Anchor", "mp_req": 16.0, "temp_k": 3200, "db": 148, "terrain": "courtyard", "plate": "p10", "video": "qgp_thermal_vs_lorentz_full.webm", "summary": "The 0.5 asymmetric finale: MC rejects suicidal solo QGP and exploits Sovereign IV's 4-40M permanent transmutation rules via an engineered backdoor Heavy Fail-Safe Dirty-Bomb Anchor."}
        ]
    }


def encode_media_previews():
    plates = {}
    plate_map = {
        "p01": "plate_01_system_arch.jpg", "p02": "plate_02_alchemy_loadout.jpg",
        "p03": "plate_03_elemental_spin.jpg", "p04": "plate_04_carrier_ratios.jpg",
        "p05": "plate_05_chrono_loadouts.jpg", "p06": "plate_06_book1_missions.jpg",
        "p07": "plate_07_pragmatist_progress.jpg", "p08": "plate_08_core5_vs_hunting6.jpg",
        "p09": "plate_09_specialist_arch.jpg", "p10": "plate_10_chrono_path.jpg",
        "p11": "plate_11_courtyard_stance.jpg",
    }
    for k, fn in plate_map.items():
        plates[k] = "data:image/jpeg;base64," + base64.b64encode((PLATES_DIR / fn).read_bytes()).decode("ascii")

    vthumbs = {}
    for p in sorted(THUMBS_DIR.glob("*_strip.jpg")):
        vthumbs[p.stem.replace("_strip", "")] = "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
    return plates, vthumbs


def build_800_plus_nodes(loadouts_doc, bosses_doc):
    wc = load_json("entities/weapons_catalysts.json")
    sp = load_json("config/spin_polarity_matrix.json")
    pg = load_json("config/progression_gates.json")
    wle = load_json("config/world_lore_extensions.json")
    sec = load_json("levels/sector_01_courtyard.json")
    kin = load_json("entities/kinematics.json")

    nodes = []

    def add(nid, code, cat, era, title, subtitle, plate, sim_type, params, lore, links, video_file=None):
        nodes.append({
            "id": nid, "code": code, "cat": cat, "era": era, "title": title, "subtitle": subtitle,
            "plate": plate, "simType": sim_type, "params": params, "lore": lore, "links": links,
            "video": video_file or ""
        })

    # 1. 10 MANUAL HUBS
    hubs = [
        ("hub_01", "HUB-01", "Manual Hubs", "Foundations", "System Architecture: Formal Mage vs. Pragmatic Catalyst", "3 MP catalyst ignition + wind spin + conductive dust vs. 60-100+ MP formal sternum burnout.", "p01", "vortex_compare", {"mp": 3.0, "tempK": 1920, "db": 95, "spin": "CCW+CC", "color": "#38bdf8", "isChem": False}, ["Formal linear tiers waste 40-80% MP and suffer 70-85% unaligned weather penalties.", "Pragmatic 3 MP spark + Quartz, Iron, Oil, Copper Dust delivers zero-burnout blasts."], ["hub_03", "cat_C1", "combo_AC1"], "coast_blackbody_progression.mp4"),
        ("hub_02", "HUB-02", "Manual Hubs", "Book 1 • Alchemy", "Alchemical Acquisition, Classification & Tactical Load-Out", "1-32 oz vessel scale, 4 concoction classes, and silent 1.0 s blind-grab leather toggle rigs.", "p02", "projectile_bloom", {"mp": 0.0, "tempK": 420, "db": 106, "spin": "0-Spin", "color": "#f97316", "isChem": True}, ["Bio-Agents, Bombs, Irritants/Smokes, and Magic-Infused Blight specimens.", "32 oz reinforced pressure cylinder reserved strictly as a last-resort Vanguard plate breach."], ["load_LD_M0_3", "load_LD_M4_6", "wep_W2"], "courtyard_full_combat_reel.mp4"),
        ("hub_03", "HUB-03", "Manual Hubs", "Core Physics", "Elemental Magic Progression & Spin Polarity Matrix", "Wind, Fire, and Water/Mist baseline tracks scaling into Φ=1.0 Cobalt Blue Flame (1920 K) and Lorentz Shells.", "p03", "spin_vortex", {"mp": 3.0, "tempK": 1920, "db": 95, "spin": "CCW+CC", "color": "#38bdf8", "isChem": False}, ["CCW+CC counter-shear pins Φ=1.0 Cobalt Blue Flame at 1920 K with −580 Pa core lock.", "Heal ↔ Shell Spectrum: pushing beyond Blue Flame (>2200 K) MUST form a spherical Shell."], ["spin_CCW_CC", "fire_01", "light_06"], "coast_cobalt_beam_discharge.mp4"),
        ("hub_04", "HUB-04", "Manual Hubs", "Book 2–4 • Tactics", "Carrier Ratios, Medium-Range Lock & Engineer Timing", "4-carrier split (Oil, Mist, Vapor, Cologne), 0.35 s agent-stacking rule, and M23.5 Engineer R&D lock.", "p04", "fluid_chamber", {"mp": 2.0, "tempK": 310, "db": 78, "spin": "CCW", "color": "#2dd4bf", "isChem": True}, ["Breaks fire-only counter dossiers; enforces medium-range zero-recoil wall under 85% suppression.", "Spacing < 0.25 s triggers Gunner pushback and +55 dB backdraft spike."], ["load_LD_M13_18", "boss_05", "roster_05"], "alley_dual_helix_vapor.mp4"),
        ("hub_05", "HUB-05", "Manual Hubs", "Book 1 • Mo 5–12", "Chronological Loadouts: Months 5–12", "Phase 3 loud Vanguard ambush bandolier vs. Phase 4 silenced Death Cult stealth heist kit.", "p05", "acoustic_rings", {"mp": 1.0, "tempK": 293, "db": 68, "spin": "0-Spin", "color": "#2dd4bf", "isChem": True}, ["Integrates Loadout 1B (Mo 4-6) and Loadout 2 (Mo 7-12) against 108/118/135 dB terrain caps."], ["load_LD_M4_6", "load_LD_M7_12", "boss_03"], "pressure_launcher_ignition_closeup.mp4"),
        ("hub_06", "HUB-06", "Manual Hubs", "Book 1 • Month 12", "Book 1 Mission Progression & Month 12 Leyline Misfire", "10 MP rookie ambushes -> cultist tome raids -> M12 Sovereign I 3-tier nested leyline misfire.", "p06", "leyline_misfire", {"mp": 3.0, "tempK": 2400, "db": 152, "spin": "CC+CCW", "color": "#f59e0b", "isChem": True}, ["Infinite rigid leyline tamping produces a jagged M4.0-4.5 seismic spike, triggering the High-Command M12 Forensic Dossier."], ["boss_02", "load_LD_M7_12", "hub_08"], "courtyard_wind_shield_detonation.mp4"),
        ("hub_07", "HUB-07", "Manual Hubs", "Books 1–6 • Cognition", "The Pragmatist's Progress: B-Lab Cognition & Chain Scaling", "B in Lab / F in Calculus across the Gunner (~118 IQ) inflection, Chain-7 scaling, and Brain-Hack Elixirs.", "p07", "containment_beam", {"mp": 3.0, "tempK": 1450, "db": 92, "spin": "CCW+CC", "color": "#38bdf8", "isChem": False}, ["180 IQ = 27-70 ft zero recoil; 250+ IQ = up to 199 ft with soma debt; >250+ IQ = fatal ceiling."], ["audit_iq_debt", "roster_05", "roster_13"], "courtyard_wrist_spin_loop.gif"),
        ("hub_08", "HUB-08", "Manual Hubs", "Book 3 Crucible", "Book 3 Crucible: Core 5 Squad vs. 6-Man Hunting Unit", "Surviving the 85% suppressed pin via Primary Bard vocal sync + Bait Dampener Mist -> Copper Static + wall ricochet.", "p08", "ricochet_arena", {"mp": 3.0, "tempK": 1600, "db": 102, "spin": "CCW+CC", "color": "#e2b76b", "isChem": True}, ["Core 5 (Pre-23.5 Cap) defeats the 6-Man Anti-Antimage Hunting Unit using off-dossier carriers and 150°/40°/10° wall bounces."], ["boss_05", "hunt_05", "vocal_the_boo"], "courtyard_spin_orb_and_blast.mp4"),
        ("hub_09", "HUB-09", "Manual Hubs", "Books 3–6 • Roster", "Specialist Architecture: Cognitive Hierarchy & Squad Ceilings", "Non-combatant Brain Trust (Physicist 168 IQ, Engineer 155 IQ, Strategist) vs. Live Combatants (Red Mage, Gunner).", "p09", "synergy_web", {"mp": 0.0, "tempK": 293, "db": 60, "spin": "0-Spin", "color": "#a78bfa", "isChem": False}, ["15-slot roster (12 Active + 3 PT); 5-Cap -> 8-Field Limit; no hard mages outside White/Red; no summoners."], ["roster_01", "roster_06", "roster_08"], "coast_counter_shear_closeup.mp4"),
        ("hub_10", "HUB-10", "Manual Hubs", "Months 0–60 • Endgame", "Chronological Path: Multi-Year Evolution to Planck-Scale & QGP", "60-month arc from academic research and Blue Flame through Angel-exclusive Gold-197 QGP Shell to M60 Sovereign IV Fail-Safe Anchor.", "p10", "qgp_shell", {"mp": 14.5, "tempK": 11500, "db": 132, "spin": "CC+CCW", "color": "#818cf8", "isChem": False}, ["Linear MP growth 10.0 -> 18.0 MP EOS; Stage 5 QGP is strictly Angel-only post-M53; Stage 6 solves Sovereign IV asymmetrically."], ["boss_12", "boss_12_5", "audit_canon"], "qgp_magnetic_vortex_telemetry.mp4")
    ]
    for h in hubs:
        add(*h)

    # 2. 4 FIRST-18-MONTHS LOADOUTS (2 for M0-6 + M7-12 + M13-18)
    for ld in loadouts_doc["loadouts"]:
        add(
            f"load_{ld['id']}", ld["code"], "M0–M18 Loadouts (4)", ld["era"],
            ld["name"],
            f"{ld['mp_pool']} | Rig: {ld['carry_rig']} | Role: {ld['tactical_role']}",
            ld["plate"], "acoustic_rings",
            {"mp": 3.0, "tempK": 420, "db": ld["acoustic_typical_db"], "spin": "0-Spin", "color": "#e2b76b", "isChem": True},
            [f"Armor & Rig: {ld['armor']} — {ld['carry_rig']}.",
             "Equipped Hardware & Vessels: " + "; ".join(ld["weapons_and_vessels"]) + ".",
             f"Tactical Role: {ld['tactical_role']}"],
            ld["linked_bosses"] + ["hub_02", "hub_05"],
            "courtyard_full_combat_reel.mp4" if "M4_6" in ld["id"] else "pressure_launcher_ignition_closeup.mp4"
        )

    # 3. 12.5 BOSS ENCOUNTERS (13 Nodes: Boss #01-#12 + #12.5 Sovereign IV)
    for b in bosses_doc["bosses"]:
        add(
            b["id"], f"BOSS-{b['num']}", "12.5 Boss Gauntlet (13)", b["era"],
            f"Boss #{b['num']}: {b['name']}",
            f"[{b['archetype']}] Loadout: {b['loadout']} — {b['summary']}",
            b["plate"], "qgp_shell" if b["temp_k"] > 2200 else ("leyline_misfire" if b["num"] in ("02", "10") else "ricochet_arena"),
            {"mp": b["mp_req"], "tempK": b["temp_k"], "db": b["db"], "spin": "CC+CCW" if b["temp_k"] > 2200 else "CCW+CC", "color": "#ef4444" if float(b["num"]) >= 11 else "#f97316", "isChem": False, "terrain": b["terrain"]},
            [f"In-Universe Archetype: {b['archetype']} | Era: {b['era']}.",
             f"Recommended Loadout: {b['loadout']} | Arena Terrain: {b['terrain'].title()} | Acoustic Peak: {b['db']} dB.",
             b["summary"]],
            ["hub_06" if b["num"] == "02" else "hub_08", "hub_10", "load_LD_M4_6" if b["num"] == "01" else "load_LD_M13_18"],
            b["video"]
        )

    # 4. 12 HD VIDEO & MOTION VISUALIZATION NODES
    video_nodes = [
        ("vid_01", "VID-01", "Courtyard Full Combat Reel", "courtyard_full_combat_reel.mp4", "p11", "Wind-spin orb, pressure launcher firing, wind-shield dome, and thermal blast wave across Sector 01 Courtyard."),
        ("vid_02", "VID-02", "Pressure Launcher Close-Up & Dual Blue Rings", "pressure_launcher_ignition_closeup.mp4", "p02", "Glowing overheated bore discharging pressurized flame through twin cyan containment rings."),
        ("vid_03", "VID-03", "Alleyway Dual-Helix Vapor Vortex vs. Vanguard", "alley_dual_helix_vapor.mp4", "p04", "Twin emerald-violet counter-rotating vapor streams breaching an armored Vanguard visor in a narrow alley."),
        ("vid_04", "VID-04", "Courtyard Spin Orb, Vapor Cone & Explosion", "courtyard_spin_orb_and_blast.mp4", "p03", "Rapid transition from bare-hand wind spin to flame orb, emerald vapor drill, and spherical shield detonation."),
        ("vid_05", "VID-05", "Courtyard Wind-Shield Dome & Thermal Detonation", "courtyard_wind_shield_detonation.mp4", "p11", "Defensive spherical wind barrier absorbing point-blank thermal blast shockwaves."),
        ("vid_06", "VID-06", "Courtyard Wrist-Spin Containment Loop (GIF)", "courtyard_wrist_spin_loop.gif", "p11", "Zero-meter wrist containment loop showing ambient mist drawn into a steady rotating pressure ring."),
        ("vid_07", "VID-07", "Coast Blackbody Progression (Mist → Cobalt → Plasma)", "coast_blackbody_progression.mp4", "p03", "Full blackbody shader sequence: cold mist -> fuel-rich orange whip -> Φ=1.0 cobalt vortex -> violet plasma arc."),
        ("vid_08", "VID-08", "Coast Counter-Shear Cobalt Beam & Lightning", "coast_cobalt_beam_discharge.mp4", "p03", "Dual-polarity orange/blue counter-shear collapsing into a directed cobalt plasma beam and atmospheric lightning."),
        ("vid_09", "VID-09", "Coast Close-Up Counter-Rotating Cobalt Shear", "coast_counter_shear_closeup.mp4", "p03", "High-detail close-up of twin counter-rotating vortices stabilizing stoichiometric combustion."),
        ("vid_10", "VID-10", "QGP Magnetic Vortex Telemetry (Phases 1–4)", "qgp_magnetic_vortex_telemetry.mp4", "p10", "Four-phase magnetic containment HUD tracking temperature escalation toward Angel-exclusive QGP ignition."),
        ("vid_11", "VID-11", "Thermal/Fuel vs. Ion/Lorentz Telemetry (380 K–11,500 K)", "qgp_thermal_vs_lorentz_full.webm", "p10", "Full telemetry run contrasting low-temp chemical fuel nodes against 11,500 K Lorentz-pinch plasma shells."),
        ("vid_12", "VID-12", "Stoichiometric Cobalt to QGP Singularity (Compact)", "qgp_singularity_compact.webm", "p10", "Compact telemetry cut from 1920 K Cobalt Blue Flame across the mandatory spherical Shell threshold.")
    ]
    for vid_id, vcode, vtitle, vfile, vplate, vdesc in video_nodes:
        add(
            vid_id, vcode, "HD Video Archive (12)", "Motion Visuals • UE5 Ref",
            vtitle, vdesc, vplate, "qgp_shell" if "qgp" in vfile else "spin_vortex",
            {"mp": 3.0, "tempK": 11500 if "qgp" in vfile else 1920, "db": 108, "spin": "CCW+CC", "color": "#38bdf8", "isChem": False},
            [vdesc, f"Repository HD File: assets/videos/{vfile} — streams natively on GitHub Pages or local repo; displays lightweight 2×2 storyboard preview inside single-file mobile preview."],
            ["hub_03", "hub_10", "boss_05"],
            vfile
        )

    # 5. WEAPONS (5), BASE CATALYSTS (9), AMPLIFIED COMBOS (9)
    for w in wc["weapons_0mp"]:
        rm = w.get("range_m", 5.0)
        r_max = (rm[-1] if rm else 5.0) if isinstance(rm, list) else rm
        fn = w.get("force_n", w.get("base_impact_n", 800))
        add(f"wep_{w['id']}", w["id"], "Weapons (0 MP)", "Books 1–6 • Hardware", w["name"],
            f"0-MP hardware ({fn} N force, {w.get('db', 80)} dB, range {rm} m).", "p02", "projectile_bloom",
            {"mp": 0.0, "tempK": 293, "db": w.get("db", 80), "spin": w.get("spin", "0-Spin"), "color": "#e2b76b", "isChem": False},
            [f"Range: {rm} m | Impact Force: {fn} N | Acoustic: {w.get('db', 80)} dB | Traits: {', '.join(w.get('traits', []))}."],
            ["hub_02", "load_LD_M4_6", "cat_C1"], "pressure_launcher_ignition_closeup.mp4")

    for c in wc["base_catalysts"]:
        col = (c.get("hex") or ["#38bdf8"])[0]
        add(f"cat_{c['id']}", c["id"], "Base Catalysts (9)", "Core Reagents", c["name"],
            f"{c['mp']} MP | {c['temp_k']} K | {c['db']} dB | Spin: {c['spin']}.", "p04" if c["is_chemical_agent"] else "p03",
            "fluid_chamber" if c["is_chemical_agent"] else "spin_vortex",
            {"mp": c["mp"], "tempK": c["temp_k"], "db": c["db"], "spin": c["spin"], "color": col, "isChem": c["is_chemical_agent"]},
            [f"Range: {c['range_m']} m | Radius: {c.get('radius_m', 'N/A')} m | Chemical Agent: {'YES (0.35 s spacing)' if c['is_chemical_agent'] else 'NO'}."],
            ["hub_03", "hub_04", "combo_AC1"], "alley_dual_helix_vapor.mp4")

    for ac in wc["amplified_combos"]:
        col = (ac.get("hex") or ["#38bdf8"])[0]
        add(f"combo_{ac['id']}", ac["id"], "Amplified Combos (9)", "Multi-Agent Synthesis", ac["name"],
            f"Inputs: {' + '.join(ac.get('inputs', []))} | {ac['mp']} MP | {ac['temp_k']} K | {ac['db']} dB.", "p03",
            "qgp_shell" if ac["temp_k"] >= 2200 else "spin_vortex",
            {"mp": ac["mp"], "tempK": ac["temp_k"], "db": ac["db"], "spin": ac["spin"], "color": col, "isChem": ac["is_chemical_agent"]},
            [f"Inputs: {', '.join(ac.get('inputs', []))} | Force: {ac.get('force_n', 'N/A')} N | Status: {ac.get('status', 'active')}."],
            ["hub_03", "hub_07"] + [f"cat_{x}" for x in ac.get("inputs", []) if x.startswith("C")], "coast_cobalt_beam_discharge.mp4")

    # 6. 150 ELEMENTAL MATRIX MOVES (6 x 25)
    matrix_meta = [
        ("Fire", "Fire Matrix (25)", "fire", "p03", "spin_vortex", ["#f59e0b", "#fb923c", "#f97316", "#38bdf8", "#818cf8"], [680, 1150, 1650, 1920, 4200]),
        ("Water_Mist", "Water & Mist Matrix (25)", "water", "p04", "fluid_chamber", ["#7dd3fc", "#38bdf8", "#0ea5e9", "#2dd4bf", "#6366f1"], [285, 293, 340, 390, 250]),
        ("Lightning_Static", "Lightning & Static Matrix (25)", "light", "p01", "containment_beam", ["#fde047", "#38bdf8", "#60a5fa", "#a78bfa", "#c084fc"], [1200, 2400, 4500, 6800, 11500]),
        ("Earth_Spatial", "Earth & Spatial Matrix (25)", "earth", "p06", "ricochet_arena", ["#d97706", "#b45309", "#e2b76b", "#94a3b8", "#818cf8"], [293, 310, 420, 600, 950]),
        ("Poisons_Chemistry", "Poisons & Chemistry Matrix (25)", "poison", "p02", "projectile_bloom", ["#4ade80", "#22c55e", "#10b981", "#a3e635", "#c084fc"], [293, 305, 340, 410, 520]),
        ("Healing_Cura_Salves", "Healing & Cura Matrix (25)", "heal", "p07", "qgp_shell", ["#34d399", "#2dd4bf", "#38bdf8", "#fbbf24", "#e2b76b"], [310, 312, 315, 325, 340]),
    ]
    tiers = wc["elemental_matrices_125"]["tiers"]
    spin_cycle = ["0-Spin", "CC", "CCW", "CC+CC", "CCW+CC", "CCW+CCW", "CC+CCW"]
    mc_path_nodes_for_perms = []

    for mkey, cat_label, prefix, plate_id, sim_type, col_palette, temp_tiers in matrix_meta:
        mdata = wc["elemental_matrices_125"][mkey]
        cols = mdata["columns"]
        mc_path = set(mdata["mc_path"])
        for idx, raw_name in enumerate(mdata["moves"]):
            num = idx + 1
            col_idx, tier_idx = idx % 5, idx // 5
            tier = tiers[tier_idx]
            clean_name = re.sub(r"^\d+\.\s*", "", raw_name).strip()
            is_mc = num in mc_path
            mp_val = min(3.0 if tier_idx <= 1 else 14.5, round((tier["mp_range"][0] + tier["mp_range"][1]) / 2.0, 1)) if is_mc else round((tier["mp_range"][0] + tier["mp_range"][1]) / 2.0, 1)
            temp_k = temp_tiers[tier_idx]
            db_val = 68 + tier_idx * 16 + col_idx * 3
            spin_mode = "CC+CCW" if (tier_idx == 4 or temp_k > 2200) else spin_cycle[(idx + tier_idx) % 6]
            nid = f"{prefix}_{num:02d}"
            add(nid, f"{prefix[:3].upper()}-{num:02d}", cat_label, f"Tier {tier['tier']} ({tier['suffix']}) • {cols[col_idx]}",
                f"{clean_name}" + (" ★" if is_mc else ""),
                f"{mkey.replace('_', ' / ')} #{num} — {mp_val} MP, {temp_k} K, {db_val} dB, Spin {spin_mode}.",
                plate_id, "qgp_shell" if temp_k > 2200 else sim_type,
                {"mp": mp_val, "tempK": temp_k, "db": db_val, "spin": spin_mode, "color": col_palette[tier_idx], "isChem": mkey in ("Poisons_Chemistry", "Water_Mist"), "mcPath": is_mc},
                [f"Matrix Coordinates: Row {tier['tier']} ({tier['suffix']}) × Col {col_idx + 1} ({cols[col_idx]}).",
                 f"{'MC PRECISION PATH — optimized for 3 MP catalyst/spin discipline.' if is_mc else 'Formal/Specialist branch — MC adapts via carrier or squad synergy.'}"],
                [f"{prefix}_{num - 1:02d}" if num > 1 else "hub_03", f"{prefix}_{num + 1:02d}" if num < 25 else "hub_10"],
                "coast_blackbody_progression.mp4" if mkey == "Fire" else "alley_dual_helix_vapor.mp4")
            if is_mc:
                mc_path_nodes_for_perms.append((nid, clean_name, mkey, mp_val, temp_k, db_val, col_palette[tier_idx], plate_id))

    # 7. 540 ENGINE-VALIDATED PERMUTATION NODES (Carrier x Terrain x Spin x Precursor Space)
    # 1) 28 MC-Path Moves x 4 Carriers x 3 Terrains = 336 Tactical Carrier/Terrain Permutations
    carriers = [
        ("oil", "Oil", 1.15, 6, True, "#f59e0b"),
        ("mist", "Mist", 0.95, 0, True, "#38bdf8"),
        ("vapor", "Vapor", 0.90, -10, True, "#a78bfa"),
        ("cologne", "Cologne", 0.85, -14, True, "#2dd4bf"),
    ]
    terrains = [
        ("courtyard", "Courtyard", 135),
        ("corridor", "90° Corridor", 118),
        ("basement", "Basement −3.6m", 108),
    ]
    p_counter = 1
    for nid, cname, mkey, mp_val, temp_k, db_val, col, plate_id in mc_path_nodes_for_perms:
        for c_id, c_name, t_mult, db_mod, is_chem, c_col in carriers:
            for t_id, t_name, t_cap in terrains:
                eff_temp = int(temp_k * t_mult)
                eff_db = max(55, db_val + db_mod)
                status = "COLLAPSE_RISK" if eff_db >= 165 else ("ACOUSTIC_WARN" if eff_db > t_cap else ("SHELL_LOCK" if eff_temp > 2200 else "VALID"))
                add(
                    f"perm_ct_{p_counter:03d}", f"PRM-{p_counter:03d}",
                    f"Permutations: {mkey.split('_')[0]} ({len([x for x in mc_path_nodes_for_perms if x[2]==mkey])*12})",
                    f"{c_name} × {t_name} • {status}",
                    f"{cname} [{c_name} / {t_name}]",
                    f"Engine-validated permutation: {mp_val} MP, {eff_temp} K, {eff_db} dB (Cap {t_cap} dB) — {status}.",
                    plate_id, "qgp_shell" if eff_temp > 2200 else ("ricochet_arena" if t_id == "corridor" else "fluid_chamber"),
                    {"mp": mp_val, "tempK": eff_temp, "db": eff_db, "spin": "CC+CCW" if eff_temp > 2200 else "CCW+CC", "color": c_col, "isChem": is_chem, "terrain": t_id, "mcPath": True},
                    [f"Parent Move: {cname} ({mkey.replace('_', ' / ')}) delivered via {c_name} carrier inside {t_name}.",
                     f"Engine Validation: {status} | Acoustic {eff_db} dB vs. {t_cap} dB cap | 0.35 s spacing enforced."],
                    [nid, "hub_04", f"zone_{t_id}" if t_id != "corridor" else "hub_08"],
                    "alley_dual_helix_vapor.mp4" if c_id in ("vapor", "mist") else "coast_blackbody_progression.mp4"
                )
                p_counter += 1

    # 2) 9 Base Catalysts x 7 Spin Polarities x 3 Terrains = 189 Catalyst-Spin-Terrain Permutations
    sp_list = list(sp["spin_polarities"].items())
    for c in wc["base_catalysts"]:
        for skey, sval in sp_list:
            for t_id, t_name, t_cap in terrains:
                eff_db = c["db"] + sval["id"] * 4
                eff_temp = max(c["temp_k"], 1920 if skey == "CCW+CC" else (4800 if skey == "CC+CCW" else c["temp_k"]))
                status = "ACOUSTIC_WARN" if eff_db > t_cap else ("SHELL_LOCK" if eff_temp > 2200 else "VALID")
                add(
                    f"perm_cs_{p_counter:03d}", f"PRM-{p_counter:03d}",
                    "Permutations: Catalyst × Spin (189)",
                    f"{skey} × {t_name} • {status}",
                    f"{c['name']} + {skey} [{t_name}]",
                    f"{c['mp']} MP | v_θ {sval['v_theta_m_s']} m/s | {eff_temp} K | {eff_db} dB (Cap {t_cap} dB) — {status}.",
                    "p03", "qgp_shell" if eff_temp > 2200 else "spin_vortex",
                    {"mp": c["mp"], "tempK": eff_temp, "db": eff_db, "spin": skey, "color": (sval.get("hex") or ["#38bdf8"])[0], "isChem": c["is_chemical_agent"], "terrain": t_id},
                    [f"Combines {c['name']} with {sval['name']} ({sval['effect']}) in {t_name}.",
                     f"Engine Validation: {status} | Karman {sval['karman_freq_hz']} Hz | ΔP {sval['delta_p_pa']} Pa."],
                    [f"cat_{c['id']}", f"spin_{skey.replace('+','_').replace('-','_')}", "hub_03"],
                    "coast_counter_shear_closeup.mp4"
                )
                p_counter += 1

    # 8. SPIN POLARITIES (7), PRECURSORS (4), BARDIC (5), CONJURATION (3)
    for key, val in sp_list:
        slug = key.replace("+", "_").replace("-", "_")
        add(f"spin_{slug}", f"SPIN-{val['id']}", "Spin & Fluid Laws (7)", "Core Kinematics", val["name"],
            f"v_θ {val['v_theta_m_s']} m/s | ΔP {val['delta_p_pa']} Pa | Karman {val['karman_freq_hz']} Hz — {val['effect']}.",
            "p03", "qgp_shell" if key == "CC+CCW" else "spin_vortex",
            {"mp": 2.0 if val["id"] > 0 else 0.0, "tempK": 1920 if key == "CCW+CC" else (4800 if key == "CC+CCW" else 680), "db": 74 + val["id"] * 6, "spin": key, "color": (val.get("hex") or ["#38bdf8"])[0], "isChem": False},
            [f"ω: {val['omega_rad_s']} rad/s | Effect: {val['effect']}."], ["hub_03", "combo_AC1"], "coast_counter_shear_closeup.mp4")

    for pm in wle["precursor_methods"]:
        add(f"prec_{pm['id']}", "PRECURSOR", "Precursors & Bardic (12)", "Casting Architecture", pm["name"],
            f"Source: {pm['source'].replace('_', ' ')} | Strain: {pm['sternum_strain']} | Spin: {pm['spin_profile'].replace('_', ' ')}.",
            "p01", "vortex_compare", {"mp": 3.0, "tempK": 1200, "db": 84, "spin": "CCW+CC", "color": "#e2b76b", "isChem": pm["id"] == "chemical_catalyst"},
            [f"IQ Requirement: {pm.get('iq_requirement', 100)} | Texture: {pm['texture'].replace('_', ', ')}."], ["hub_01", "audit_rebound"], "coast_blackbody_progression.mp4")

    for vk, vv in wle["vocal_and_sync_tools"].items():
        add(f"vocal_{vk}", "BARDIC", "Precursors & Bardic (12)", "Primary Bard (Post-M18)", vk.replace("_", " ").title(),
            vv["effect"], "p08", "acoustic_rings", {"mp": 0.0, "tempK": 293, "db": 92, "spin": "CCW", "color": "#38bdf8", "isChem": False},
            [vv["effect"], "Instrument-less Primary Bard ('Broken Conductor') vocal cue at 0 MP."], ["hub_08", "boss_05", "roster_01"], "courtyard_wrist_spin_loop.gif")

    for ct in wle["conjuration_system"]["tiers"]:
        add(f"conj_{ct['id']}", "CONJURE", "Precursors & Bardic (12)", "Material Realization", f"Conjuration Tier: {ct['id'].title()}",
            f"Duration: {ct['duration'].replace('_', ' ')} | Use: {ct['use'].replace('_', ' ')}.", "p07", "containment_beam",
            {"mp": 2.0 if ct["id"] == "flicker" else 4.0, "tempK": 310, "db": 65, "spin": "CC", "color": "#a78bfa", "isChem": False},
            ["Hard Rules: True Mass Weight Penalty, Static Ghost Momentum, Hollow Blueprint Limit, Soma Interference."], ["hub_07", "audit_iq_debt"], "courtyard_wrist_spin_loop.gif")

    # 9. ROSTER (15), HUNTING UNIT (6), FACTIONS (4), ZONES (4), AUDITS (4)
    roster_data = [
        (1, "MC — Instrument-Less Primary Bard", "Catalyst Saboteur / Conductor", 140, "Core 5 • Slot #01", "10->18 MP linear growth, 0 m emission (+~1 m touch spin), B-Lab / F-Calc cognition."),
        (2, "Scout / Spatial Specialist", "Anti-Sniper & Flank Anchor", 116, "Core 5 • Slot #02", "Tracks sightlines and coordinates spatial extraction via The Whistle."),
        (3, "Paladin Tank", "Frontline Dive Interceptor (LG)", 108, "Core 5 • Slot #03", "Intercepts Dragoon dives; alignment friction with Axe-Warrior."),
        (4, "Axe-Warrior", "Mutated Humanoid Bruiser", 98, "Core 5 • Slot #04", "Physical Resonator synced via The Cheer (2-3% / 25+ HP Axe-Siphon); 50/50 post-mission kill risk."),
        (5, "Gunner", "Ranged Counter-Fire (118 IQ)", 118, "Core 5 • Slot #05", "Compresses 4-8 step chains into 1-2 beat prototype side-grades; zero analysis paralysis."),
        (6, "Red Mage", "High-IQ Combatant (Exception #1)", 138, "Core / Post-23.5 • Slot #06", "Anti-Green Mage specialist & blade/rune foil multiplier."),
        (7, "Chemist", "Optimal Yield Specialist (Book 4)", 160, "Post-23.5 • Slot #07", "Refines chemical carriers, KNO3 quench compounds, and zero-waste ratios."),
        (8, "Physicist", "Non-Combatant Brain Trust (168 IQ)", 168, "Post-23.5 • Slot #08", "Solves asymptotic compression and fluid entropy curves off-field."),
        (9, "Strategist", "Macro Operations & Contracts", 145, "Post-23.5 • Slot #09", "Breaks predictable tactical loops and tracks faction vectors."),
        (10, "Former Battle Mage", "Non-Fire Kinetic Anchor", 124, "Post-23.5 • Slot #10", "Post-23.5 + 1-2 mo calibration; non-fire kinetic stabilizer."),
        (11, "Inquisitor", "Counter-Intel & Extraction", 130, "Post-23.5 • Slot #11", "Cultist interrogation and dossier verification."),
        (12, "Giant / Mutant", "Heavy Siege Anchor", 95, "Post-23.5 • Slot #12", "High-mass breaker for post-23.5 fortifications."),
        (13, "Part-Time Engineer", "Hardware Standardization (155 IQ)", 155, "Part-Time • Slot #13", "End Book 3 + 1-2 mo R&D; builds Book 4 modular hardware."),
        (14, "Part-Time White Mage", "Triage & Restoration (Exception #2)", 132, "Part-Time • Slot #14", "Staggered availability; handles soma debt & trauma triage."),
        (15, "Part-Time Open Mission Slot", "Flexible Contract Specialist", 115, "Part-Time • Slot #15", "Rotating mission specialist slot.")
    ]
    for rid, rname, rrole, riq, rera, rdesc in roster_data:
        add(f"roster_{rid:02d}", f"SLOT-{rid:02d}", "15-Slot Roster (15)", rera, rname, f"{rrole} ({riq} IQ) — {rdesc}",
            "p09" if rid >= 6 else "p08", "synergy_web", {"mp": 14.5 if rid == 1 else 0.0, "tempK": 293, "db": 75, "spin": "0-Spin", "color": "#38bdf8" if rid <= 5 else "#a78bfa", "isChem": False},
            [rdesc, "Hard Rule: Pre-23.5 5-Cap -> Post-23.5 8-Field Limit; No Hard Mages outside White/Red; No Summoners."], ["hub_09", "hub_08"], "courtyard_full_combat_reel.mp4")

    for idx, (ht, hs) in enumerate([
        ("Overwatch Sniper", "Heavy scrap-iron mechanical rifle; countered by 0.45-opacity mist occlusion & wall ricochets."),
        ("Dragoon / Vertical Diver", "Vertical dive flushes cover; intercepted by Paladin Tank & inward CC pressure pull."),
        ("Green Mage (Wards & Cleanses)", "Cleanses aerosols & raises wards; disrupted by Red Mage (138 IQ) foil."),
        ("Alchemist Counter", "Clumps flour IEDs; defeated by Cold-Stealth Cologne & Vapor carriers."),
        ("Dampener / Pressure Breaker", "Shears fire spin with mist; baited into Copper-Dust Aerosol Shock Net."),
        ("Armored Blast Vanguard (Closer)", "Heavy thermal-tank bruiser; bypassed via Smother & Slip abrasives & banked ricochets.")
    ], 1):
        add(f"hunt_{idx:02d}", f"HU-0{idx}", "Hunting Unit & Factions (10)", "Book 3 • 6-Man Hunting Unit", f"Hunting Unit #{idx}: {ht}", hs, "p08", "ricochet_arena",
            {"mp": 0.0, "tempK": 850, "db": 106, "spin": "CCW", "color": "#ef4444", "isChem": False}, [hs], ["boss_05", "hub_08"], "courtyard_spin_orb_and_blast.mp4")

    for fc in wle["faction_counters"]:
        add(f"fact_{fc['id']}", "FACTION", "Hunting Unit & Factions (10)", "World Factions", f"Faction: {fc['id'].replace('_', ' ').title()}",
            f"Style: {fc['style'].replace('_', ' ')} | Counter: {fc['counter'].replace('_', ' ')}.", "p08", "ricochet_arena",
            {"mp": 3.0, "tempK": 600, "db": 95, "spin": "CCW", "color": "#f97316", "isChem": True},
            [f"Counter-Measure: {fc['counter'].replace('_', ' ')}."], ["hub_08", "vocal_the_boo"], "alley_dual_helix_vapor.mp4")

    for z in sec["zones"]:
        add(f"zone_{z['id']}", f"ZONE-{z['elevation_tier']}", "World, Topology & Audits (8)", f"Sector 01 • y = {z['elevation_y_m']} m",
            f"Sector 01 Courtyard: {z['name']}", f"y = {z['elevation_y_m']} m ({z['elevation_y_cm']} cm UE5) | Cover: {z['cover']} | Acoustic Cap: {z['max_safe_db']} dB.",
            "p11", "acoustic_rings", {"mp": 0.0, "tempK": 293, "db": z["max_safe_db"], "spin": "0-Spin", "color": "#38bdf8", "isChem": False},
            [z["rule"], f"Friction μ = {z['friction']}, Restitution e = {z['restitution']}."], ["hub_05", "hub_08"], "courtyard_full_combat_reel.mp4")

    for aid, acode, atit, asub, alore in [
        ("audit_canon", "LAW-01", "Canon & Archetype Reconciliation", "Purges all pop-culture shorthand; reconciles prototype drafts vs. Books 1–6 spec.", ["Sovereign I & IV, The Angel (386k-relic apex), Rudy, Ozma/Eva, Armored Blast Vanguard, and High-Command M12 Forensic Dossier are strictly defined in-universe.", "Prototype 10-person squad / 500 m vacuum-decay gloves archived; active canon uses 15-slot roster and Angel-exclusive QGP."]),
        ("audit_iq_debt", "LAW-02", "Suppression (85% vs. 90/91% Cardiac Cap) & Soma Debt", "Reconciles M18 85% lock with 90/91% cardiac ceiling and Grey Room Overclock.", ["85% chronic lock leaves a 5-6% survival margin below 91% cardiac arrest.", "Soma Debt adds 1.2× conjuration MP cost & precision tremors; Grey Room Overclock charges 1.0 mo Chronos Tax per 5 s."]),
        ("audit_acoustic", "LAW-03", "Agent-Stacking (0.35 s) & Acoustic Collapse (165 dB)", "Enforces pragmatist_engine.py spacing and structural collapse thresholds.", ["Spacing < 0.25 s adds +55 dB shockwave spike; ≥ 165 dB threatens 85% structural collapse of the y = −3.6 m basement."]),
        ("audit_rebound", "LAW-04", "Mandatory Spherical Shell Rule (>2200 K)", "Any energy push past Cobalt Blue Flame MUST manifest as a spherical Shell.", ["Open jets fail above 2200 K; Lorentz pinch and Angel-only QGP strictly obey spherical Shell containment."])
    ]:
        add(aid, acode, "World, Topology & Audits (8)", "Physics & Canon Audit", atit, asub, "p10", "qgp_shell",
            {"mp": 14.5, "tempK": 1920, "db": 118, "spin": "CCW+CC", "color": "#34d399", "isChem": False}, alore, ["hub_01", "hub_10"], "qgp_magnetic_vortex_telemetry.mp4")

    return nodes, pg


def main():
    loadouts_doc = build_canonical_loadouts_m0_m18()
    bosses_doc = build_canonical_12_5_bosses()
    write_repo_json("config/loadouts_m0_m18.json", loadouts_doc)
    write_repo_json("config/boss_encounters_12_5.json", bosses_doc)

    plates, vthumbs = encode_media_previews()
    nodes, pg = build_800_plus_nodes(loadouts_doc, bosses_doc)
    print(f"TOTAL MASTER CODEX NODES: {len(nodes)}")

    # Save master node dataset into repository JSON
    write_repo_json("config/codex_master_nodes.json", {
        "schema_version": "3.0.0",
        "total_nodes": len(nodes),
        "total_bosses": 12.5,
        "loadouts_m0_m18_count": 4,
        "nodes": nodes
    })

    # Verify zero forbidden meta/pop-culture terms
    ser = json.dumps(nodes)
    for bad in ["gilgamesh", "homelander", "soldierboy", "soldier boy", "kariya", "pierrot", "nato", "gate of babylon"]:
        assert not re.search(rf"\b{re.escape(bad)}\b", ser, re.I), f"FORBIDDEN TERM: {bad}"
    print("Meta/pop-culture check: 100% CLEAN")

    html_tpl = r"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0" />
  <title>The Pragmatist — Master 770+ Node Interactive 2D/3D Lore, Video &amp; Physics Codex</title>
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet" />
  <style>
    * { box-sizing: border-box; }
    body {
      font-family: 'Inter', system-ui, sans-serif;
      background-color: #070b14;
      background-image: linear-gradient(rgba(56,189,248,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(56,189,248,0.03) 1px, transparent 1px);
      background-size: 26px 26px;
      color: #e2e8f0;
      margin: 0;
      overflow-x: hidden;
    }
    .font-mono-tech { font-family: 'JetBrains Mono', ui-monospace, monospace; }
    .codex-card { background: linear-gradient(180deg, rgba(17,27,46,0.94), rgba(10,16,30,0.97)); border: 1px solid rgba(56,189,248,0.18); }
    .active-nav { background: linear-gradient(90deg, rgba(56,189,248,0.2), rgba(56,189,248,0.04)); border-left: 3px solid #38bdf8; color: #f8fafc; }
    .tab-active { background: rgba(56,189,248,0.16); color: #38bdf8; border-bottom: 2px solid #38bdf8; }
    input[type="range"] { accent-color: #38bdf8; cursor: pointer; }
    .viewport-3d { position: relative; width: 100%; height: 370px; background: radial-gradient(circle at 50% 42%, #11203a 0%, #050911 78%); border-radius: 0.75rem; border: 1px solid rgba(56,189,248,0.28); overflow: hidden; touch-action: none; }
    @media (min-width: 1024px) { .viewport-3d { height: 420px; } }
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #070b14; }
    ::-webkit-scrollbar-thumb { background: #233454; border-radius: 999px; }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- HEADER -->
  <header class="sticky top-0 z-40 bg-[#070b14]/95 backdrop-blur border-b border-sky-500/20 px-3 sm:px-5 py-2.5">
    <div class="max-w-[1520px] mx-auto flex items-center justify-between gap-2">
      <div class="flex items-center gap-2.5 min-w-0">
        <button id="mobileMenuBtn" type="button" aria-label="Toggle node index" class="lg:hidden inline-flex items-center justify-center w-9 h-9 rounded-lg border border-sky-500/30 bg-slate-900 text-sky-300">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>
        <div class="min-w-0">
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-sky-400 shadow-[0_0_10px_#38bdf8]"></span>
            <h1 class="text-sm sm:text-base font-extrabold text-white truncate">
              THE PRAGMATIST <span class="text-[#e2b76b] font-semibold hidden sm:inline">— Master Lore, 12.5 Bosses &amp; Movable 3D Codex</span>
            </h1>
          </div>
          <p class="text-[11px] text-slate-400 font-mono-tech truncate">
            <span id="hdrNodeCount">0</span> Engine-Validated Nodes • 12.5 Bosses • M0–18 Loadouts • 12 HD Videos &amp; 11 Plates
          </p>
        </div>
      </div>
      <div class="flex items-center gap-1.5 sm:gap-2 shrink-0">
        <button id="suppToggleBtn" type="button" class="px-2.5 py-1.5 rounded-lg text-xs font-semibold border border-emerald-500/40 bg-emerald-500/10 text-emerald-300 flex items-center gap-1.5">
          <span id="suppDot" class="w-2 h-2 rounded-full bg-emerald-400"></span>
          <span id="suppLabel">Nominal MP</span>
        </button>
        <button id="exportJsonBtn" type="button" class="hidden sm:inline-flex px-2.5 py-1.5 rounded-lg text-xs font-semibold border border-amber-400/35 bg-amber-400/10 text-amber-200 hover:bg-amber-400/20">
          Export Master JSON
        </button>
      </div>
    </div>
  </header>

  <div class="flex-1 max-w-[1520px] w-full mx-auto flex relative">
    <div id="drawerBackdrop" class="fixed inset-0 bg-black/70 z-40 hidden lg:hidden"></div>

    <!-- SIDEBAR -->
    <aside id="sidebarDrawer" class="fixed lg:sticky top-0 lg:top-[57px] left-0 z-50 lg:z-20 h-screen lg:h-[calc(100vh-57px)] w-80 shrink-0 bg-[#090f1d] border-r border-sky-500/15 flex flex-col transform -translate-x-full lg:translate-x-0 transition-transform duration-200">
      <div class="p-3 border-b border-sky-500/15 space-y-2">
        <div class="flex items-center justify-between lg:hidden">
          <span class="text-xs font-bold uppercase text-[#e2b76b]">Codex Nodes</span>
          <button id="closeDrawerBtn" type="button" class="text-slate-400 hover:text-white px-2 py-1 text-sm">✕</button>
        </div>
        <input id="searchInput" type="search" placeholder="Search 770+ nodes, bosses, loadouts..."
          class="w-full px-3 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs text-white placeholder-slate-400 focus:outline-none focus:border-sky-400" />
        <select id="catSelect" class="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs text-sky-200 font-semibold"></select>
        <div class="flex items-center justify-between text-[11px] font-mono-tech text-slate-400 px-0.5">
          <span id="matchCountLabel">Showing 0</span>
          <label class="flex items-center gap-1 cursor-pointer text-amber-300">
            <input id="mcOnlyCheck" type="checkbox" class="rounded" /> ★ MC Path
          </label>
        </div>
      </div>
      <nav id="nodeList" class="flex-1 overflow-y-auto p-2 space-y-1"></nav>
      <div id="loadMoreWrap" class="p-2 border-t border-slate-800 hidden">
        <button id="loadMoreBtn" type="button" class="w-full py-1.5 rounded-lg bg-sky-500/15 hover:bg-sky-500/25 border border-sky-500/35 text-xs font-semibold text-sky-300">Load More Nodes</button>
      </div>
      <div class="p-2.5 border-t border-sky-500/15 bg-slate-950/70 text-[10px] font-mono-tech text-slate-400 flex justify-between">
        <span>UE5/Godot Sync v1.2</span>
        <span class="text-emerald-300">12.5 Bosses ✓</span>
      </div>
    </aside>

    <!-- MAIN WORKSPACE -->
    <main class="flex-1 min-w-0 p-3 sm:p-5 space-y-4">
      <section class="codex-card rounded-xl p-4">
        <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-3">
          <div class="space-y-1.5 min-w-0">
            <div class="flex flex-wrap items-center gap-1.5">
              <span id="nCode" class="px-2 py-0.5 rounded bg-sky-500/20 border border-sky-400/40 text-sky-300 font-mono-tech text-xs font-bold"></span>
              <span id="nCat" class="px-2 py-0.5 rounded bg-amber-500/15 border border-amber-400/35 text-[#e2b76b] text-xs font-semibold"></span>
              <span id="nEra" class="px-2 py-0.5 rounded bg-slate-800 text-slate-300 font-mono-tech text-[11px]"></span>
              <span id="nLawBadge" class="px-2 py-0.5 rounded bg-emerald-500/15 border border-emerald-400/35 text-emerald-300 font-mono-tech text-[11px]"></span>
            </div>
            <h2 id="nTitle" class="text-lg sm:text-2xl font-extrabold text-white leading-snug"></h2>
            <p id="nSub" class="text-xs sm:text-sm text-slate-300 leading-relaxed max-w-4xl"></p>
          </div>
          <div class="flex items-center gap-1.5 shrink-0">
            <button id="prevBtn" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-600 text-xs font-semibold text-slate-200">← Prev</button>
            <button id="nextBtn" type="button" class="px-3 py-1.5 rounded-lg bg-sky-600 hover:bg-sky-500 border border-sky-400 text-xs font-semibold text-white">Next →</button>
          </div>
        </div>

        <div class="mt-3.5 pt-2.5 border-t border-slate-800 flex flex-wrap items-center justify-between gap-2">
          <div class="flex flex-wrap gap-1" id="tabBar">
            <button type="button" data-tab="sim3d" class="vtab px-3 py-2 rounded-t-lg text-xs sm:text-sm font-semibold transition">Movable 3D Sim</button>
            <button type="button" data-tab="manual" class="vtab px-3 py-2 rounded-t-lg text-xs sm:text-sm font-semibold transition">2D Plate &amp; Video Reel</button>
            <button type="button" data-tab="physics" class="vtab px-3 py-2 rounded-t-lg text-xs sm:text-sm font-semibold transition">Physics &amp; Chain Lab</button>
            <button type="button" data-tab="lore" class="vtab px-3 py-2 rounded-t-lg text-xs sm:text-sm font-semibold transition">Lore &amp; Links</button>
          </div>
          <button id="splitBtn" type="button" class="hidden xl:inline-flex px-3 py-1.5 rounded-lg text-xs font-semibold border border-sky-500/35 bg-sky-500/10 text-sky-300">Split 2D + 3D View</button>
        </div>
      </section>

      <div id="workGrid" class="grid grid-cols-1 gap-4">
        <!-- MOVABLE 3D SIM -->
        <section id="pan3d" class="codex-card rounded-xl p-4 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h3 class="text-sm font-bold uppercase tracking-wider text-sky-300">Movable 3D Volumetric Simulation</h3>
              <p class="text-xs text-slate-400">Drag/touch to orbit • Trigger live move • Adjust distance, angle &amp; terrain</p>
            </div>
            <div class="flex flex-wrap items-center gap-1.5">
              <button id="fireMoveBtn" type="button" class="px-3 py-1.5 rounded-lg text-xs font-bold bg-amber-500/20 hover:bg-amber-500/35 border border-amber-400/60 text-amber-200">▶ Trigger Move</button>
              <button id="playPauseBtn" type="button" class="px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-sky-500/20 border border-sky-400/40 text-sky-200">Pause</button>
              <select id="speedSelect" class="bg-slate-900 border border-slate-700 rounded-lg px-2 py-1.5 text-xs text-slate-200 font-mono-tech">
                <option value="0.25">0.25×</option><option value="0.5">0.5×</option><option value="1" selected>1.0×</option><option value="2">2.0×</option>
              </select>
              <button id="resetCamBtn" type="button" class="px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 border border-slate-600 text-slate-200">Reset</button>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5 bg-slate-950/60 border border-slate-800 rounded-lg p-2.5 text-xs">
            <div>
              <label class="flex justify-between text-slate-300 mb-0.5"><span>Target Distance (X)</span><span id="lblDist" class="font-mono-tech text-sky-300">3.5 m</span></label>
              <input id="slDist" type="range" min="1.2" max="5.5" step="0.1" value="3.5" class="w-full" />
            </div>
            <div>
              <label class="flex justify-between text-slate-300 mb-0.5"><span>Launch / Vector Angle</span><span id="lblAngle" class="font-mono-tech text-amber-300">25°</span></label>
              <input id="slAngle" type="range" min="-45" max="60" step="1" value="25" class="w-full" />
            </div>
            <div>
              <label class="block text-slate-300 mb-0.5">3D Arena Terrain</label>
              <select id="arenaTerrainSel" class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1 text-xs text-white">
                <option value="courtyard">Open Courtyard (135 dB Cap)</option>
                <option value="corridor">90° Corridor Wall (118 dB Cap)</option>
                <option value="basement">Sunken Basement −3.6m (108 dB Cap)</option>
              </select>
            </div>
          </div>

          <div id="viewport3d" class="viewport-3d">
            <canvas id="canvas3d" class="w-full h-full block"></canvas>
            <div id="hud3d" class="pointer-events-none absolute top-3 left-3 bg-slate-950/85 backdrop-blur border border-sky-500/35 rounded-lg px-3 py-2 text-[11px] font-mono-tech space-y-0.5 max-w-[260px]"></div>
            <div id="hudStatus" class="pointer-events-none absolute bottom-3 right-3 bg-slate-950/85 backdrop-blur border border-amber-400/35 rounded-lg px-2.5 py-1.5 text-[11px] font-mono-tech text-amber-200"></div>
          </div>
        </section>

        <!-- 2D MANUAL PLATE, VECTOR SCHEMATIC & HD VIDEO REEL -->
        <section id="panManual" class="codex-card rounded-xl p-4 space-y-4 hidden">
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <div class="bg-slate-950/80 border border-amber-400/35 rounded-xl p-3.5 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-bold uppercase tracking-wider text-[#e2b76b]">Linked 2D Manual Plate</span>
                <button id="zoomPlateBtn" type="button" class="px-2.5 py-1 rounded bg-amber-500/15 border border-amber-400/40 text-amber-200 text-[11px] font-semibold">Zoom Full Plate</button>
              </div>
              <div id="plateWrap" class="cursor-zoom-in overflow-hidden rounded-lg border border-slate-800 bg-black">
                <img id="plateImg" src="" alt="2D Manual Plate" class="w-full h-auto block" />
              </div>
            </div>

            <div class="bg-slate-950/80 border border-sky-500/35 rounded-xl p-3.5 space-y-2">
              <div class="flex items-center justify-between gap-2">
                <span class="text-xs font-bold uppercase tracking-wider text-sky-300">Linked HD Video / Storyboard</span>
                <span id="vidFileLabel" class="font-mono-tech text-[10px] text-slate-400 truncate"></span>
              </div>
              <div id="videoStage" class="rounded-lg overflow-hidden border border-slate-800 bg-black relative">
                <video id="nativeVideo" controls playsinline muted loop class="w-full h-auto hidden"></video>
                <img id="videoStoryboard" src="" alt="HD Video Keyframe Storyboard" class="w-full h-auto block cursor-zoom-in" />
              </div>
              <p class="text-[11px] text-slate-400 leading-snug">
                Shows embedded 2×2 HD keyframe storyboard in single-file preview (prevents 60+ MB mobile RAM crashes) and streams native HD <code class="text-sky-300">assets/videos/*.mp4</code> automatically when hosted on GitHub Pages or opened from the unzipped repository.
              </p>
              <svg id="dynamicSvg" viewBox="0 0 460 155" class="w-full h-auto rounded-lg bg-[#060c18] border border-slate-800"></svg>
            </div>
          </div>
        </section>

        <!-- PHYSICS & CHAIN VALIDATOR -->
        <section id="panPhysics" class="codex-card rounded-xl p-4 space-y-4 hidden">
          <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-2.5">
            <div>
              <h3 class="text-sm font-bold uppercase tracking-wider text-sky-300">Canonical Physics &amp; 7-Step Chain Validator</h3>
              <p class="text-xs text-slate-400">Enforces pragmatist_engine.py caps: 14.5 MP / 3–5 MP suppressed, 0.35 s spacing, 108/118/135/165 dB acoustic limits, and >2200 K Shell lock.</p>
            </div>
            <button id="addToChainBtn" type="button" class="px-3 py-1.5 rounded-lg bg-sky-600 hover:bg-sky-500 text-xs font-bold text-white">+ Add Node to Chain</button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="bg-slate-900/80 border border-slate-700 rounded-xl p-4 space-y-3">
              <div>
                <label class="text-xs text-slate-300 flex justify-between"><span>Agent Stacking Spacing</span><span id="lblSpace" class="font-mono-tech text-sky-300">0.35 s</span></label>
                <input id="slSpace" type="range" min="0.10" max="0.60" step="0.01" value="0.35" class="w-full" />
              </div>
              <div>
                <label class="text-xs text-slate-300 flex justify-between"><span>Equivalence Ratio (Φ)</span><span id="lblPhi" class="font-mono-tech text-amber-300">Φ = 1.00</span></label>
                <input id="slPhi" type="range" min="0.6" max="1.6" step="0.05" value="1.00" class="w-full" />
              </div>
              <div>
                <label class="text-xs text-slate-300 flex justify-between"><span>Cognitive / Elixir IQ</span><span id="lblIq" class="font-mono-tech text-emerald-300">140 IQ</span></label>
                <input id="slIq" type="range" min="90" max="270" step="5" value="140" class="w-full" />
              </div>
            </div>
            <div id="validatorOutput" class="space-y-2.5"></div>
          </div>
          <div class="bg-slate-950/75 border border-slate-800 rounded-xl p-3.5 space-y-2.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold uppercase text-[#e2b76b]">Active Permutation Chain (1–7 Steps)</span>
              <button id="clearChainBtn" type="button" class="text-xs text-rose-300 font-semibold">Clear Chain</button>
            </div>
            <div id="chainStepsList" class="flex flex-wrap gap-2"></div>
            <div id="chainEvalBox" class="text-xs font-mono-tech text-slate-300 pt-1"></div>
          </div>
        </section>

        <!-- LORE & CONNECTED NODES -->
        <section id="panLore" class="codex-card rounded-xl p-4 space-y-4 hidden">
          <div>
            <h3 class="text-sm font-bold uppercase tracking-wider text-[#e2b76b] mb-2.5">Canonical Lore, Loadout &amp; Constraints</h3>
            <ul id="loreBullets" class="space-y-2 text-xs sm:text-sm text-slate-200"></ul>
          </div>
          <div class="border-t border-slate-800 pt-3">
            <h4 class="text-xs font-bold uppercase tracking-wider text-sky-300 mb-2">Connected Codex Nodes</h4>
            <div id="linkedNodesWrap" class="flex flex-wrap gap-2"></div>
          </div>
        </section>
      </div>
    </main>
  </div>

  <!-- LIGHTBOX -->
  <div id="lightbox" class="fixed inset-0 z-50 bg-black/92 hidden flex-col">
    <div class="flex items-center justify-between px-4 py-3 border-b border-slate-800 bg-slate-950">
      <div id="lbTitle" class="text-xs sm:text-sm font-bold text-[#e2b76b] truncate pr-4"></div>
      <div class="flex items-center gap-2">
        <button id="lbOut" type="button" class="px-2.5 py-1 rounded bg-slate-800 text-xs font-bold text-white">−</button>
        <span id="lbPct" class="font-mono-tech text-xs text-sky-300 w-12 text-center">100%</span>
        <button id="lbIn" type="button" class="px-2.5 py-1 rounded bg-slate-800 text-xs font-bold text-white">+</button>
        <button id="lbClose" type="button" class="ml-2 px-3 py-1 rounded bg-rose-500/20 border border-rose-500/40 text-rose-200 text-xs font-bold">Close</button>
      </div>
    </div>
    <div class="flex-1 overflow-auto p-4 flex items-start justify-center">
      <img id="lbImg" src="" alt="Zoomed visual" class="rounded-lg border border-slate-700 origin-top" style="width:100%; max-width:1400px;" />
    </div>
  </div>
  <div id="toast" class="fixed bottom-4 right-4 z-50 hidden px-4 py-2.5 rounded-lg bg-slate-900 border border-sky-400/50 text-sky-200 text-xs font-semibold shadow-xl"></div>

<script>
const PLATES = __PLATES_JSON__;
const VTHUMBS = __VTHUMBS_JSON__;
const NODES = __NODES_JSON__;
const CHAIN_SCALING = __CHAIN_SCALING_JSON__;
const ACOUSTIC_CAPS = { courtyard: 135, corridor: 118, basement: 108 };

const STATE = {
  nodeId: "boss_01", tab: "sim3d", split: false, suppressed: false,
  cat: "ALL", query: "", mcOnly: false, pageLimit: 60,
  playing: true, speed: 1.0, distM: 3.5, angleDeg: 25, terrain: "courtyard",
  spacingS: 0.35, phi: 1.0, iq: 140, chain: ["cat_C1", "cat_C2", "combo_AC1"], lbZoom: 100
};

const Sim3D = {
  renderer: null, scene: null, camera: null, world: null, dyn: null,
  webgl: false, t: 0, pulse: 0, animId: null,
  orbit: { theta: 0.65, phi: 1.08, radius: 8.2, drag: false, lx: 0, ly: 0 },
  projMesh: null, targetMesh: null, particles: null, rings: [],
  init() {
    const canvas = document.getElementById("canvas3d"), box = document.getElementById("viewport3d");
    if (!canvas || !box) return;
    if (typeof THREE !== "undefined") {
      try {
        this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
        this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        this.scene = new THREE.Scene();
        this.camera = new THREE.PerspectiveCamera(45, box.clientWidth / Math.max(1, box.clientHeight), 0.1, 100);
        this.world = new THREE.Group(); this.dyn = new THREE.Group();
        this.scene.add(this.world, this.dyn, new THREE.AmbientLight(0x94a3b8, 0.95));
        const p1 = new THREE.PointLight(0x38bdf8, 2.0, 30); p1.position.set(6, 7, 6);
        const p2 = new THREE.PointLight(0xe2b76b, 1.3, 30); p2.position.set(-6, 4, -5);
        this.scene.add(p1, p2);
        const grid = new THREE.GridHelper(14, 18, 0x1e3a5f, 0x0f1d33); grid.position.y = -1.6; this.world.add(grid);
        this.webgl = true; this.bindPointer(canvas); this.resize(); this.loop(); return;
      } catch (e) { this.webgl = false; }
    }
    this.loop();
  },
  bindPointer(el) {
    el.addEventListener("pointerdown", e => { this.orbit.drag = true; this.orbit.lx = e.clientX; this.orbit.ly = e.clientY; el.setPointerCapture(e.pointerId); });
    el.addEventListener("pointermove", e => { if (!this.orbit.drag) return; this.orbit.theta -= (e.clientX - this.orbit.lx) * 0.008; this.orbit.phi = Math.max(0.25, Math.min(2.65, this.orbit.phi - (e.clientY - this.orbit.ly) * 0.008)); this.orbit.lx = e.clientX; this.orbit.ly = e.clientY; });
    el.addEventListener("pointerup", () => { this.orbit.drag = false; });
    el.addEventListener("pointercancel", () => { this.orbit.drag = false; });
    el.addEventListener("wheel", e => { e.preventDefault(); this.orbit.radius = Math.max(3.8, Math.min(14.5, this.orbit.radius + e.deltaY * 0.004)); }, { passive: false });
  },
  resize() {
    const box = document.getElementById("viewport3d"); if (!box) return;
    const w = Math.max(260, box.clientWidth), h = Math.max(260, box.clientHeight);
    if (this.webgl && this.renderer && this.camera) { this.renderer.setSize(w, h, false); this.camera.aspect = w / h; this.camera.updateProjectionMatrix(); }
  },
  clearDyn() {
    if (!this.dyn) return;
    while (this.dyn.children.length > 0) { const o = this.dyn.children[0]; this.dyn.remove(o); if (o.geometry) o.geometry.dispose(); if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => m.dispose()); }
    this.rings = []; this.projMesh = null; this.targetMesh = null; this.particles = null;
  },
  buildForNode(node) {
    if (!this.webgl) { this.updateHud(node); return; }
    this.clearDyn();
    const colHex = parseInt((node.params.color || "#38bdf8").replace("#", ""), 16);
    const isShell = node.simType === "qgp_shell" || node.params.tempK > 2200;
    const emitter = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.36, 1.4, 16), new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0ea5e9, emissiveIntensity: 0.45 }));
    emitter.position.set(-2.2, -0.9, 0); this.dyn.add(emitter);
    const tgt = new THREE.Mesh(new THREE.OctahedronGeometry(0.48, 1), new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0xea580c, emissiveIntensity: 0.55 }));
    tgt.position.set(-2.2 + STATE.distM, -0.7, 0); this.dyn.add(tgt); this.targetMesh = tgt;
    if (STATE.terrain !== "courtyard") {
      const wall = new THREE.Mesh(new THREE.BoxGeometry(8.5, 2.8, 0.2), new THREE.MeshStandardMaterial({ color: STATE.terrain === "basement" ? 0x1e293b : 0x334155, transparent: true, opacity: 0.72 }));
      wall.position.set(0.2, -0.2, -2.0); this.dyn.add(wall);
    }
    const proj = new THREE.Mesh(new THREE.SphereGeometry(isShell ? 0.55 : 0.3, 24, 24), new THREE.MeshStandardMaterial({ color: colHex, emissive: colHex, emissiveIntensity: 0.95 }));
    proj.position.set(-2.2, -0.4, 0); this.dyn.add(proj); this.projMesh = proj;
    for (let i = 0; i < (isShell ? 4 : 3); i++) {
      const rg = new THREE.Mesh(new THREE.TorusGeometry(0.65 + i * 0.42, 0.032, 12, 48), new THREE.MeshStandardMaterial({ color: colHex, emissive: colHex, emissiveIntensity: 0.5, transparent: true, opacity: 0.75 }));
      rg.position.set(isShell ? 0 : -2.2 + STATE.distM * 0.5, -0.3 + (i - 1) * 0.3, 0); rg.rotation.x = Math.PI / 2 + (i % 2 === 0 ? 0.2 : -0.2); this.dyn.add(rg); this.rings.push(rg);
    }
    if (isShell) {
      const sh = new THREE.Mesh(new THREE.IcosahedronGeometry(2.05, 2), new THREE.MeshBasicMaterial({ color: 0x818cf8, wireframe: true, transparent: true, opacity: 0.4 }));
      sh.position.set(0, -0.2, 0); this.dyn.add(sh); this.rings.push(sh);
    }
    const g = new THREE.BufferGeometry(), pos = new Float32Array(380 * 3);
    for (let i = 0; i < 380; i++) { const a = Math.random() * Math.PI * 2, r = 0.4 + Math.random() * 1.9; pos[i * 3] = Math.cos(a) * r; pos[i * 3 + 1] = (Math.random() - 0.5) * 1.8; pos[i * 3 + 2] = Math.sin(a) * r; }
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    const pts = new THREE.Points(g, new THREE.PointsMaterial({ color: colHex, size: 0.09, transparent: true, opacity: 0.88, blending: THREE.AdditiveBlending, depthWrite: false }));
    pts.position.set(-2.2 + STATE.distM * 0.5, -0.3, 0); this.dyn.add(pts); this.particles = pts;
    const ptsLine = [], angRad = STATE.angleDeg * Math.PI / 180;
    for (let i = 0; i <= 28; i++) { const u = i / 28; ptsLine.push(new THREE.Vector3(-2.2 + STATE.distM * u, -0.6 + Math.sin(u * Math.PI) * Math.max(0.2, Math.sin(angRad) * 2.2), STATE.terrain === "corridor" ? -Math.sin(u * Math.PI) * 1.9 : 0)); }
    this.dyn.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(ptsLine), new THREE.LineBasicMaterial({ color: 0xe2b76b })));
    this.pulse = 0.001; this.updateHud(node);
  },
  triggerMove() { this.pulse = 0.001; STATE.playing = true; document.getElementById("playPauseBtn").textContent = "Pause"; },
  updateHud(node) {
    const hud = document.getElementById("hud3d"), st = document.getElementById("hudStatus"); if (!hud || !st) return;
    const cap = ACOUSTIC_CAPS[STATE.terrain], over = node.params.db > cap;
    hud.innerHTML = `<div class="font-bold text-sky-300">${node.code} • ${node.params.spin}</div><div>MP: ${node.params.mp} | Temp: ${node.params.tempK} K</div><div class="${over ? "text-rose-400 font-bold" : "text-emerald-300"}">Acoustic: ${node.params.db} dB (Cap ${cap} dB)</div><div>Target X: ${STATE.distM.toFixed(1)} m | Angle: ${STATE.angleDeg}°</div>${STATE.suppressed ? '<div class="text-rose-400 font-bold">⚠ 85% SUPPRESSED (3–5 MP)</div>' : ""}`;
    st.textContent = node.params.tempK > 2200 ? "MANDATORY SHELL ENVELOPE" : (STATE.terrain === "corridor" ? "90° CORRIDOR RICOCHET" : "LIVE KINEMATIC SOLVER");
  },
  loop() {
    if (this.animId) cancelAnimationFrame(this.animId);
    const step = () => {
      this.animId = requestAnimationFrame(step);
      if (STATE.playing) { this.t += 0.016 * STATE.speed; this.pulse = (this.pulse + 0.014 * STATE.speed) % 1.0; }
      if (this.webgl && this.renderer && this.scene && this.camera) {
        if (STATE.playing && !this.orbit.drag) this.orbit.theta += 0.003 * STATE.speed;
        const r = this.orbit.radius;
        this.camera.position.set(r * Math.sin(this.orbit.phi) * Math.cos(this.orbit.theta), r * Math.cos(this.orbit.phi), r * Math.sin(this.orbit.phi) * Math.sin(this.orbit.theta));
        this.camera.lookAt(0, -0.3, 0);
        if (this.projMesh) {
          const u = this.pulse, angRad = STATE.angleDeg * Math.PI / 180;
          this.projMesh.position.set(-2.2 + STATE.distM * u, -0.6 + Math.sin(u * Math.PI) * Math.max(0.2, Math.sin(angRad) * 2.2), STATE.terrain === "corridor" ? -Math.sin(u * Math.PI) * 1.9 : 0);
          this.projMesh.scale.setScalar(0.85 + Math.sin(u * Math.PI) * 0.45);
        }
        if (this.targetMesh) this.targetMesh.rotation.y = this.t * 1.4;
        if (this.particles) this.particles.rotation.y = this.t * 1.3;
        this.rings.forEach((rg, i) => { rg.rotation.z = this.t * (i % 2 === 0 ? 1.8 : -1.5); });
        this.renderer.render(this.scene, this.camera);
      }
    };
    step();
  }
};

function renderDynamicSvg(node) {
  const svg = document.getElementById("dynamicSvg"), col = node.params.color || "#38bdf8", isShell = node.params.tempK > 2200 || node.simType === "qgp_shell";
  const tx = Math.min(400, 120 + STATE.distM * 48), peakY = Math.max(24, 115 - Math.max(10, STATE.angleDeg * 1.2));
  svg.innerHTML = `<g stroke="#1e293b" stroke-width="1"><line x1="20" y1="125" x2="440" y2="125"/></g><path d="M 65 110 Q ${(65 + tx) / 2} ${peakY} ${tx} 102" fill="none" stroke="${col}" stroke-width="2.5"/>${isShell ? `<circle cx="${tx}" cy="102" r="28" fill="none" stroke="#818cf8" stroke-width="2" stroke-dasharray="5 3"/>` : ""}<circle cx="65" cy="110" r="6" fill="#38bdf8"/><circle cx="${tx}" cy="102" r="6" fill="#f97316"/><text x="20" y="144" fill="#38bdf8" font-size="10" font-family="JetBrains Mono">MP: ${node.params.mp} | SPIN: ${node.params.spin} | ${node.params.tempK} K | ${node.params.db} dB</text>`;
}

function renderPhysicsValidator(node) {
  const box = document.getElementById("validatorOutput"), mpCap = STATE.suppressed ? 5.0 : 14.5, terrCap = ACOUSTIC_CAPS[STATE.terrain];
  const stackViol = node.params.isChem && STATE.spacingS < 0.25, effDb = node.params.db + (stackViol ? 55 : 0);
  const flags = [];
  if (node.params.mp > mpCap) flags.push(`MP_CAP_EXCEEDED: ${node.params.mp} MP > ${mpCap} MP limit.`);
  if (stackViol) flags.push(`AGENT_STACKING_VIOLATION: ${STATE.spacingS.toFixed(2)} s < 0.25 s (+55 dB spike).`);
  if (effDb >= 165) flags.push(`STRUCTURAL_COLLAPSE_RISK (85%): ${effDb} dB ≥ 165 dB supersonic threshold.`);
  else if (effDb > terrCap) flags.push(`TERRAIN_ACOUSTIC_EXCEEDED: ${effDb} dB > ${terrCap} dB (${STATE.terrain}).`);
  if (node.params.tempK > 2200) flags.push(`SHELL_RULE_ENFORCED: ${node.params.tempK} K > 2200 K requires Spherical Shell.`);
  const iqRisk = STATE.iq > 250 ? "LETHAL CEILING (>250 IQ)" : (STATE.iq >= 180 ? "Soma Debt (27–199 ft)" : "Organic (0 m Baseline)");
  box.innerHTML = `<div class="rounded-xl p-3.5 border ${flags.length ? "bg-rose-950/40 border-rose-500/50" : "bg-emerald-950/35 border-emerald-500/45"}"><div class="text-xs font-bold uppercase ${flags.length ? "text-rose-300" : "text-emerald-300"}">${flags.length ? "⚠ CONSTRAINT ALERTS" : "✓ DISCIPLINED CANON COMPLIANT"}</div>${flags.length ? `<ul class="mt-1.5 space-y-1 text-xs text-rose-200 list-disc pl-4">${flags.map(f => `<li>${f}</li>`).join("")}</ul>` : `<div class="text-xs text-emerald-200 mt-1">All MP, spacing, acoustic, and thermodynamic laws satisfied.</div>`}</div><div class="grid grid-cols-2 gap-2 text-xs font-mono-tech"><div class="bg-slate-900 border border-slate-800 rounded-lg p-2.5"><span class="text-slate-400 block text-[10px]">Effective Acoustic</span><span class="text-base font-bold text-white">${effDb} dB</span></div><div class="bg-slate-900 border border-slate-800 rounded-lg p-2.5"><span class="text-slate-400 block text-[10px]">IQ / Emission</span><span class="text-xs font-bold text-amber-300">${iqRisk}</span></div></div>`;
  const list = document.getElementById("chainStepsList"), evalBox = document.getElementById("chainEvalBox");
  const cNodes = STATE.chain.map(id => NODES.find(n => n.id === id)).filter(Boolean);
  list.innerHTML = cNodes.map((cn, i) => `<span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-slate-900 border border-sky-500/35 text-xs"><span class="font-mono-tech text-amber-300">#${i + 1}</span><span class="text-white font-semibold">${cn.code}</span><button type="button" data-rm="${i}" class="rm-step text-rose-400 font-bold ml-1">×</button></span>`).join("") || `<span class="text-xs text-slate-400">Empty chain.</span>`;
  list.querySelectorAll(".rm-step").forEach(b => b.addEventListener("click", () => { STATE.chain.splice(Number(b.getAttribute("data-rm")), 1); renderPhysicsValidator(node); }));
  if (cNodes.length) {
    const tMp = cNodes.reduce((s, x) => s + x.params.mp, 0), pDb = Math.max(...cNodes.map(x => x.params.db)), sc = CHAIN_SCALING[Math.min(7, cNodes.length) - 1];
    evalBox.innerHTML = `Steps: ${cNodes.length} (${sc.tier}) | Total MP: ${tMp.toFixed(1)}/${mpCap} | Peak: ${pDb} dB | Multipliers: <span class="text-sky-300">${sc.dmg_mult}× DMG / ${sc.impulse_mult}× IMP / +${sc.aoe_bonus_m} m AoE</span>`;
  } else evalBox.textContent = "";
}

function getFilteredNodes() {
  const q = STATE.query.trim().toLowerCase();
  return NODES.filter(n => {
    if (STATE.cat !== "ALL" && n.cat !== STATE.cat) return false;
    if (STATE.mcOnly && !n.params.mcPath && !["Manual Hubs", "M0–M18 Loadouts (4)", "12.5 Boss Gauntlet (13)"].includes(n.cat)) return false;
    if (q && !(n.code + " " + n.title + " " + n.subtitle + " " + n.cat + " " + n.era + " " + n.lore.join(" ")).toLowerCase().includes(q)) return false;
    return true;
  });
}

function renderSidebar() {
  const items = getFilteredNodes(), slice = items.slice(0, STATE.pageLimit);
  document.getElementById("matchCountLabel").textContent = `Showing ${slice.length} of ${items.length}`;
  const nav = document.getElementById("nodeList");
  nav.innerHTML = slice.map(n => {
    const act = n.id === STATE.nodeId;
    return `<button type="button" data-nid="${n.id}" class="nbtn w-full text-left px-2.5 py-2 rounded-lg transition border border-transparent ${act ? "active-nav" : "text-slate-300 hover:bg-slate-800/70"}"><div class="flex justify-between text-[10px] font-mono-tech"><span class="${act ? "text-sky-300 font-bold" : "text-slate-400"}">${n.code}</span><span class="text-[#e2b76b] truncate max-w-[155px]">${n.cat}</span></div><div class="text-xs font-semibold leading-snug mt-0.5 line-clamp-2">${n.title}</div></button>`;
  }).join("") || `<div class="p-4 text-xs text-slate-400 text-center">No matching nodes.</div>`;
  nav.querySelectorAll(".nbtn").forEach(b => b.addEventListener("click", () => { selectNode(b.getAttribute("data-nid")); closeDrawer(); }));
  const lmWrap = document.getElementById("loadMoreWrap");
  if (items.length > STATE.pageLimit) { lmWrap.classList.remove("hidden"); document.getElementById("loadMoreBtn").textContent = `Load More (${items.length - STATE.pageLimit} remaining)`; }
  else lmWrap.classList.add("hidden");
}

function updateTabs() {
  const p3 = document.getElementById("pan3d"), pm = document.getElementById("panManual"), pp = document.getElementById("panPhysics"), pl = document.getElementById("panLore"), grid = document.getElementById("workGrid");
  document.querySelectorAll(".vtab").forEach(b => { const a = b.getAttribute("data-tab") === STATE.tab; b.className = `vtab px-3 py-2 rounded-t-lg text-xs sm:text-sm font-semibold transition ${a ? "tab-active" : "text-slate-400 hover:text-slate-200"}`; });
  if (STATE.split && window.innerWidth >= 1280) {
    grid.className = "grid grid-cols-1 xl:grid-cols-2 gap-4"; p3.classList.remove("hidden"); pm.classList.remove("hidden"); pp.classList.remove("hidden"); pl.classList.remove("hidden"); pp.classList.add("xl:col-span-2"); pl.classList.add("xl:col-span-2");
  } else {
    grid.className = "grid grid-cols-1 gap-4"; pp.classList.remove("xl:col-span-2"); pl.classList.remove("xl:col-span-2");
    p3.classList.toggle("hidden", STATE.tab !== "sim3d"); pm.classList.toggle("hidden", STATE.tab !== "manual"); pp.classList.toggle("hidden", STATE.tab !== "physics"); pl.classList.toggle("hidden", STATE.tab !== "lore");
  }
  setTimeout(() => Sim3D.resize(), 30);
}

function selectNode(id) {
  const node = NODES.find(n => n.id === id) || NODES[0];
  STATE.nodeId = node.id;
  if (node.params.terrain) { STATE.terrain = node.params.terrain; document.getElementById("arenaTerrainSel").value = STATE.terrain; }
  document.getElementById("nCode").textContent = node.code;
  document.getElementById("nCat").textContent = node.cat;
  document.getElementById("nEra").textContent = node.era;
  document.getElementById("nLawBadge").textContent = `${node.params.mp} MP • ${node.params.spin} • ${node.params.db} dB`;
  document.getElementById("nTitle").textContent = node.title;
  document.getElementById("nSub").textContent = node.subtitle;
  document.getElementById("plateImg").src = PLATES[node.plate] || PLATES.p01;

  // Bind HD Video (attempts native assets/videos/ in repo/GitHub Pages, falls back to crisp 2x2 storyboard in single-file Canvas)
  const vfile = node.video || "courtyard_full_combat_reel.mp4";
  const vstem = vfile.replace(/\.[^.]+$/, "");
  document.getElementById("vidFileLabel").textContent = vfile;
  const sb = document.getElementById("videoStoryboard");
  const nv = document.getElementById("nativeVideo");
  sb.src = VTHUMBS[vstem] || PLATES[node.plate] || PLATES.p01;
  sb.classList.remove("hidden");
  nv.classList.add("hidden");
  if (!vfile.endsWith(".gif") && window.location.protocol !== "about:" && window.location.protocol !== "data:") {
    nv.src = "assets/videos/" + vfile;
    nv.oncanplay = () => { nv.classList.remove("hidden"); sb.classList.add("hidden"); };
    nv.onerror = () => { nv.classList.add("hidden"); sb.classList.remove("hidden"); };
  }

  document.getElementById("loreBullets").innerHTML = node.lore.map(l => `<li class="bg-slate-900/80 border border-slate-800 rounded-lg p-3 leading-relaxed">${l}</li>`).join("");
  const links = (node.links || []).map(lid => NODES.find(x => x.id === lid)).filter(Boolean);
  document.getElementById("linkedNodesWrap").innerHTML = links.map(ln => `<button type="button" data-jump="${ln.id}" class="jbtn px-3 py-1.5 rounded-lg bg-slate-900 hover:bg-sky-500/15 border border-slate-700 text-xs text-slate-200"><span class="font-mono-tech text-sky-300 mr-1">${ln.code}</span> ${ln.title}</button>`).join("");
  document.querySelectorAll(".jbtn").forEach(b => b.addEventListener("click", () => selectNode(b.getAttribute("data-jump"))));

  renderSidebar(); renderDynamicSvg(node); renderPhysicsValidator(node); Sim3D.buildForNode(node); updateTabs();
}

function openDrawer() { document.getElementById("sidebarDrawer").classList.remove("-translate-x-full"); document.getElementById("drawerBackdrop").classList.remove("hidden"); }
function closeDrawer() { document.getElementById("sidebarDrawer").classList.add("-translate-x-full"); document.getElementById("drawerBackdrop").classList.add("hidden"); }
function showToast(m) { const t = document.getElementById("toast"); t.textContent = m; t.classList.remove("hidden"); clearTimeout(showToast._t); showToast._t = setTimeout(() => t.classList.add("hidden"), 2500); }

window.addEventListener("DOMContentLoaded", () => {
  document.getElementById("hdrNodeCount").textContent = String(NODES.length);
  const cats = ["ALL", ...new Set(NODES.map(n => n.cat))];
  document.getElementById("catSelect").innerHTML = cats.map(c => `<option value="${c}">${c === "ALL" ? `All Categories (${NODES.length})` : `${c} (${NODES.filter(n => n.cat === c).length})`}</option>`).join("");
  Sim3D.init(); selectNode("boss_01");

  document.getElementById("mobileMenuBtn").addEventListener("click", openDrawer);
  document.getElementById("closeDrawerBtn").addEventListener("click", closeDrawer);
  document.getElementById("drawerBackdrop").addEventListener("click", closeDrawer);
  document.getElementById("searchInput").addEventListener("input", e => { STATE.query = e.target.value; STATE.pageLimit = 60; renderSidebar(); });
  document.getElementById("catSelect").addEventListener("change", e => { STATE.cat = e.target.value; STATE.pageLimit = 60; renderSidebar(); });
  document.getElementById("mcOnlyCheck").addEventListener("change", e => { STATE.mcOnly = e.target.checked; STATE.pageLimit = 60; renderSidebar(); });
  document.getElementById("loadMoreBtn").addEventListener("click", () => { STATE.pageLimit += 80; renderSidebar(); });

  document.querySelectorAll(".vtab").forEach(b => b.addEventListener("click", () => { STATE.split = false; STATE.tab = b.getAttribute("data-tab"); document.getElementById("splitBtn").textContent = "Split 2D + 3D View"; updateTabs(); }));
  document.getElementById("splitBtn").addEventListener("click", () => { STATE.split = !STATE.split; document.getElementById("splitBtn").textContent = STATE.split ? "Single-Tab View" : "Split 2D + 3D View"; updateTabs(); });
  document.getElementById("prevBtn").addEventListener("click", () => { const it = getFilteredNodes(), i = Math.max(0, it.findIndex(n => n.id === STATE.nodeId)); if (it.length) selectNode(it[(i - 1 + it.length) % it.length].id); });
  document.getElementById("nextBtn").addEventListener("click", () => { const it = getFilteredNodes(), i = Math.max(0, it.findIndex(n => n.id === STATE.nodeId)); if (it.length) selectNode(it[(i + 1) % it.length].id); });

  document.getElementById("suppToggleBtn").addEventListener("click", () => {
    STATE.suppressed = !STATE.suppressed;
    const b = document.getElementById("suppToggleBtn"), d = document.getElementById("suppDot"), l = document.getElementById("suppLabel");
    b.className = STATE.suppressed ? "px-2.5 py-1.5 rounded-lg text-xs font-semibold border border-rose-500/50 bg-rose-500/15 text-rose-300 flex items-center gap-1.5" : "px-2.5 py-1.5 rounded-lg text-xs font-semibold border border-emerald-500/40 bg-emerald-500/10 text-emerald-300 flex items-center gap-1.5";
    d.className = STATE.suppressed ? "w-2 h-2 rounded-full bg-rose-400" : "w-2 h-2 rounded-full bg-emerald-400";
    l.textContent = STATE.suppressed ? "85% Suppressed" : "Nominal MP";
    const cur = NODES.find(n => n.id === STATE.nodeId); renderPhysicsValidator(cur); Sim3D.updateHud(cur);
  });

  document.getElementById("fireMoveBtn").addEventListener("click", () => Sim3D.triggerMove());
  document.getElementById("playPauseBtn").addEventListener("click", e => { STATE.playing = !STATE.playing; e.target.textContent = STATE.playing ? "Pause" : "Play"; });
  document.getElementById("speedSelect").addEventListener("change", e => { STATE.speed = Number(e.target.value); });
  document.getElementById("resetCamBtn").addEventListener("click", () => { Sim3D.orbit.theta = 0.65; Sim3D.orbit.phi = 1.08; Sim3D.orbit.radius = 8.2; });
  document.getElementById("slDist").addEventListener("input", e => { STATE.distM = Number(e.target.value); document.getElementById("lblDist").textContent = STATE.distM.toFixed(1) + " m"; const c = NODES.find(n => n.id === STATE.nodeId); renderDynamicSvg(c); Sim3D.buildForNode(c); });
  document.getElementById("slAngle").addEventListener("input", e => { STATE.angleDeg = Number(e.target.value); document.getElementById("lblAngle").textContent = STATE.angleDeg + "°"; const c = NODES.find(n => n.id === STATE.nodeId); renderDynamicSvg(c); Sim3D.buildForNode(c); });
  document.getElementById("arenaTerrainSel").addEventListener("change", e => { STATE.terrain = e.target.value; const c = NODES.find(n => n.id === STATE.nodeId); renderDynamicSvg(c); renderPhysicsValidator(c); Sim3D.buildForNode(c); });
  document.getElementById("slSpace").addEventListener("input", e => { STATE.spacingS = Number(e.target.value); document.getElementById("lblSpace").textContent = STATE.spacingS.toFixed(2) + " s"; renderPhysicsValidator(NODES.find(n => n.id === STATE.nodeId)); });
  document.getElementById("slPhi").addEventListener("input", e => { STATE.phi = Number(e.target.value); document.getElementById("lblPhi").textContent = "Φ = " + STATE.phi.toFixed(2); renderPhysicsValidator(NODES.find(n => n.id === STATE.nodeId)); });
  document.getElementById("slIq").addEventListener("input", e => { STATE.iq = Number(e.target.value); document.getElementById("lblIq").textContent = STATE.iq + " IQ"; renderPhysicsValidator(NODES.find(n => n.id === STATE.nodeId)); });
  document.getElementById("addToChainBtn").addEventListener("click", () => { if (STATE.chain.length >= 7) { showToast("Max 7 steps reached"); return; } STATE.chain.push(STATE.nodeId); renderPhysicsValidator(NODES.find(n => n.id === STATE.nodeId)); showToast("Added to chain"); });
  document.getElementById("clearChainBtn").addEventListener("click", () => { STATE.chain = []; renderPhysicsValidator(NODES.find(n => n.id === STATE.nodeId)); });

  const openLb = (src, title) => { STATE.lbZoom = 100; document.getElementById("lbTitle").textContent = title; document.getElementById("lbImg").src = src; document.getElementById("lbImg").style.width = "100%"; document.getElementById("lbPct").textContent = "100%"; document.getElementById("lightbox").classList.remove("hidden"); document.getElementById("lightbox").classList.add("flex"); };
  document.getElementById("zoomPlateBtn").addEventListener("click", () => { const n = NODES.find(x => x.id === STATE.nodeId); openLb(document.getElementById("plateImg").src, `${n.code} — ${n.title}`); });
  document.getElementById("plateWrap").addEventListener("click", () => { const n = NODES.find(x => x.id === STATE.nodeId); openLb(document.getElementById("plateImg").src, `${n.code} — ${n.title}`); });
  document.getElementById("videoStoryboard").addEventListener("click", () => { const n = NODES.find(x => x.id === STATE.nodeId); openLb(document.getElementById("videoStoryboard").src, `${n.code} — Video Storyboard (${n.video})`); });
  document.getElementById("lbClose").addEventListener("click", () => { document.getElementById("lightbox").classList.add("hidden"); document.getElementById("lightbox").classList.remove("flex"); });
  document.getElementById("lbIn").addEventListener("click", () => { STATE.lbZoom = Math.min(250, STATE.lbZoom + 25); document.getElementById("lbImg").style.width = STATE.lbZoom + "%"; document.getElementById("lbPct").textContent = STATE.lbZoom + "%"; });
  document.getElementById("lbOut").addEventListener("click", () => { STATE.lbZoom = Math.max(75, STATE.lbZoom - 25); document.getElementById("lbImg").style.width = STATE.lbZoom + "%"; document.getElementById("lbPct").textContent = STATE.lbZoom + "%"; });

  document.getElementById("exportJsonBtn").addEventListener("click", () => {
    const blob = new Blob([JSON.stringify({ codex_version: "3.0-master", total_nodes: NODES.length, nodes: NODES }, null, 2)], { type: "application/json" });
    const u = URL.createObjectURL(blob); const a = document.createElement("a"); a.href = u; a.download = "pragmatist_master_codex_nodes.json"; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(u);
    showToast(`Exported ${NODES.length} nodes for UE5/Godot`);
  });
  window.addEventListener("resize", () => { Sim3D.resize(); if (STATE.split && window.innerWidth < 1280) { STATE.split = false; updateTabs(); } });
});
</script>
</body>
</html>
"""

    final_html = (
        html_tpl
        .replace("__PLATES_JSON__", json.dumps(plates))
        .replace("__VTHUMBS_JSON__", json.dumps(vthumbs))
        .replace("__NODES_JSON__", json.dumps(nodes))
        .replace("__CHAIN_SCALING_JSON__", json.dumps(pg["chain_scaling"]))
    )

    OUT_INTERMEDIATE.write_text(final_html)
    OUT_FINAL.write_text(final_html)
    # Also sync into the GitHub/Godot/UE5 repository!
    (REPO / "lore_book.html").write_text(final_html)
    shutil.copy2(Path(__file__), REPO / "scripts/build_master_codex_and_repo.py")

    # Rebuild pragmatist-3d-engine.zip with all HD videos, 2D plates, updated JSONs, and codex!
    with zipfile.ZipFile(OUT_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(REPO.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(REPO.parent))

    print(f"HTML size: {OUT_FINAL.stat().st_size / 1024 / 1024:.2f} MB")
    print(f"ZIP size:  {OUT_ZIP.stat().st_size / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    main()
