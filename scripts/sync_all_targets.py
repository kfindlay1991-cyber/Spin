#!/usr/bin/env python3
"""
Single-source-of-truth synchronizer for The Pragmatist 3D Repository.
Reads canonical JSON files from config/, entities/, and levels/ and synchronizes:
  1. godot_addon/addons/pragmatist_3d/data/*.json (exact SI parity)
  2. unreal_engine/DT_*.csv (1.0 m -> 100.0 cm UE5 DataTables)

Usage:
  python3 scripts/sync_all_targets.py          # Sync all targets in place
  python3 scripts/sync_all_targets.py --check  # Verify zero drift (for CI)
"""

import argparse
import csv
import io
import json
import sys
from pathlib import Path
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent
GODOT_DATA_DIR = REPO_ROOT / "godot_addon" / "addons" / "pragmatist_3d" / "data"
UE5_DIR = REPO_ROOT / "unreal_engine"

CANONICAL_FILES = [
    ("config/world_constants.json", "world_constants.json"),
    ("config/spin_polarity_matrix.json", "spin_polarity_matrix.json"),
    ("config/progression_gates.json", "progression_gates.json"),
    ("config/boss_encounters_12_5.json", "boss_encounters_12_5.json"),
    ("config/codex_master_nodes.json", "codex_master_nodes.json"),
    ("config/loadouts_m0_m18.json", "loadouts_m0_m18.json"),
    ("config/moveset_damage_tiers.json", "moveset_damage_tiers.json"),
    ("config/permutation_space_15750.json", "permutation_space_15750.json"),
    ("config/storyboard_acts_m0_m60.json", "storyboard_acts_m0_m60.json"),
    ("config/world_vocations_80.json", "world_vocations_80.json"),
    ("entities/kinematics.json", "kinematics.json"),
    ("config/laws.json", "laws.json"),
    ("entities/weapons_catalysts.json", "weapons_catalysts.json"),
    ("config/world_lore_extensions.json", "world_lore_extensions.json"),
    ("levels/sector_01_courtyard.json", "sector_01_courtyard.json"),
]


def _render_ue5_csvs() -> Dict[str, str]:
    sys.path.insert(0, str(REPO_ROOT / "simulation"))
    import pragmatist_engine as pe

    outputs: Dict[str, str] = {}

    # 1. DT_EntitiesKinematics.csv
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow([
        "Name", "DisplayName", "Role", "CapsuleHalfHeight_cm",
        "CapsuleRadius_cm", "Mass_kg", "WalkSpeed_cm_s", "SprintSpeed_cm_s", "ElevationY_cm",
    ])
    for key, ent in pe.KINEMATICS.items():
        w.writerow([
            key,
            ent["name"],
            ent["role"],
            round(ent["capsule_h_m"] * 50.0, 2),
            round(ent["capsule_r_m"] * 100.0, 2),
            ent["mass_kg"],
            round(ent.get("walk_m_s", 0.0) * 100.0, 2),
            round(ent.get("sprint_m_s", 0.0) * 100.0, 2),
            round(ent.get("elevation_y_m", 0.0) * 100.0, 2),
        ])
    outputs["DT_EntitiesKinematics.csv"] = buf.getvalue()

    # 2. DT_SpinPolarities.csv
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow([
        "Name", "DisplayName", "Omega_rad_s", "TangentialSpeed_cm_s",
        "DeltaP_Pa", "KarmanFreq_Hz", "PrimaryHex", "Effect",
    ])
    for key, sp in pe.SPIN_MATRIX.items():
        omegas = "|".join(str(x) for x in sp["omega_rad_s"])
        dp = sp["delta_p_pa"]
        dp_val = dp[0] if isinstance(dp, list) else dp
        w.writerow([
            key,
            sp["name"],
            omegas,
            round(sp["v_theta_m_s"] * 100.0, 2),
            dp_val,
            sp["karman_freq_hz"],
            sp["hex"][0],
            sp["effect"],
        ])
    outputs["DT_SpinPolarities.csv"] = buf.getvalue()

    # 3. DT_WeaponsCatalysts.csv
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow([
        "Name", "ID", "Category", "DisplayName", "MP_Cost",
        "Force_N", "Temp_K", "Acoustic_dB", "SpinPolarity", "IsChemicalAgent",
    ])
    for cat, items in [
        ("Weapon_0MP", pe.WEAPONS_CATALYSTS["weapons_0mp"]),
        ("Base_Catalyst", pe.WEAPONS_CATALYSTS["base_catalysts"]),
        ("Amplified_Combo", pe.WEAPONS_CATALYSTS["amplified_combos"]),
    ]:
        for it in items:
            w.writerow([
                it["key"],
                it["id"],
                cat,
                it["name"],
                it["mp"],
                it.get("force_n", 0),
                it.get("temp_k", 293.0),
                it["db"],
                it["spin"],
                it["is_chemical_agent"],
            ])
    outputs["DT_WeaponsCatalysts.csv"] = buf.getvalue()

    return outputs


def sync(check_only: bool = False) -> int:
    drifts: List[str] = []

    # Sync canonical JSONs -> Godot 4 addon data/
    GODOT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    for src_rel, dst_name in CANONICAL_FILES:
        src = REPO_ROOT / src_rel
        dst = GODOT_DATA_DIR / dst_name
        src_bytes = src.read_bytes()
        if check_only:
            if not dst.exists() or dst.read_bytes() != src_bytes:
                drifts.append(f"Godot data drift: {dst.relative_to(REPO_ROOT)} != {src_rel}")
        else:
            dst.write_bytes(src_bytes)

    # Sync canonical JSONs -> Unreal Engine 5 DataTable CSVs
    UE5_DIR.mkdir(parents=True, exist_ok=True)
    for csv_name, expected_text in _render_ue5_csvs().items():
        dst = UE5_DIR / csv_name
        if check_only:
            if not dst.exists() or dst.read_text(encoding="utf-8") != expected_text:
                drifts.append(f"UE5 DataTable drift: {dst.relative_to(REPO_ROOT)}")
        else:
            dst.write_text(expected_text, encoding="utf-8")

    if check_only:
        if drifts:
            for d in drifts:
                print(f"[DRIFT] {d}", file=sys.stderr)
            return 1
        print("[OK] Godot 4 addon data and UE5 DataTables are 100% synced with canonical JSONs.")
        return 0

    print("[SYNCED] Updated Godot 4 addon data/ and Unreal Engine 5 DT_*.csv from canonical JSONs.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if any derived file is out of sync")
    args = parser.parse_args()
    sys.exit(sync(check_only=args.check))
