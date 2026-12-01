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
