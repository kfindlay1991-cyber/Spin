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
