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
