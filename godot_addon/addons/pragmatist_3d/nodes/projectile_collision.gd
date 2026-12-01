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
