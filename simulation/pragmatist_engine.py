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
