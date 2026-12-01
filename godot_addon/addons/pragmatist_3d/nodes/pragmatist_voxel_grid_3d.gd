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
