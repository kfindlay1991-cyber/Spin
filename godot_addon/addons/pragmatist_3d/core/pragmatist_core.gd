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
	_build_lookup_tables()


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


func get_chain_multiplier(step: int) -> Dictionary:
	var clamped := clampi(step, 1, 7)
	return chain_curve.get(clamped, {"step": clamped, "dmg_mult": 1.0, "impulse_mult": 1.0, "aoe_bonus_m": 0.0})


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

	var chain := get_chain_multiplier(action_keys.size())
	return {
		"valid": violations.is_empty(),
		"total_mp": total_mp,
		"peak_db": peak_db,
		"terrain_cap_db": cap_db,
		"chain_step": action_keys.size(),
		"dmg_mult": float(chain.get("dmg_mult", 1.0)),
		"aoe_bonus_m": float(chain.get("aoe_bonus_m", 0.0)),
		"violations": violations,
	}
