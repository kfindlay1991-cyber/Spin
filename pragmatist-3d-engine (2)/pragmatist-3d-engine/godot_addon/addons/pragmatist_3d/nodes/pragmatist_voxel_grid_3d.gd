class_name PragmatistVoxelGrid3D
extends Node3D
## Voxel-Lite 1.5m3 Fluid Grid running on the canonical 0.1s simulation tick.

const VOXEL_SIZE_M := 1.5
const FLUID_TICK_S := 0.1
const HEAVY_VAPOR_SINK_M_S := -1.8
const SNIPER_OCCLUSION_THRESHOLD := 0.45

@export_enum("open_courtyard", "corridor_corner", "basement_y_neg3_6")
var terrain_key: String = "open_courtyard"

var _accum_s: float = 0.0
var cells: Dictionary = {} # Vector3i -> Dictionary


func world_to_cell(world_pos: Vector3) -> Vector3i:
	var local_pos := to_local(world_pos)
	return Vector3i(
		floori(local_pos.x / VOXEL_SIZE_M),
		floori(local_pos.y / VOXEL_SIZE_M),
		floori(local_pos.z / VOXEL_SIZE_M)
	)


func inject_vapor(world_pos: Vector3, opacity: float, temp_k: float = 293.0, poison_mol_m3: float = 0.0) -> void:
	var key := world_to_cell(world_pos)
	var cell: Dictionary = cells.get(key, {"opacity": 0.0, "temp_k": 293.0, "poison": 0.0})
	cell["opacity"] = clampf(float(cell["opacity"]) + opacity, 0.0, 1.0)
	cell["temp_k"] = maxf(float(cell["temp_k"]), temp_k)
	cell["poison"] = float(cell["poison"]) + poison_mol_m3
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
		if new_opacity < 0.01 and new_poison < 0.01:
			continue
		var target_key: Vector3i = key
		if new_poison > 0.25 and new_temp < 340.0:
			# Heavy cold vapor sinks toward basement elevation
			target_key = key + Vector3i(0, -1, 0)
		elif new_temp > 650.0:
			# Buoyant thermal plume rises
			target_key = key + Vector3i(0, 1, 0)
		next_cells[target_key] = {
			"opacity": new_opacity,
			"temp_k": new_temp,
			"poison": new_poison,
		}
	cells = next_cells


func is_sniper_laser_occluded(world_pos: Vector3) -> bool:
	var cell: Dictionary = cells.get(world_to_cell(world_pos), {})
	return float(cell.get("opacity", 0.0)) >= SNIPER_OCCLUSION_THRESHOLD
