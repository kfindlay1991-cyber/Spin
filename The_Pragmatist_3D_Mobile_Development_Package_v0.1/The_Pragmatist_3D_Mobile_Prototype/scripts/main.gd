extends Node3D
## The Pragmatist 3D — vertical-slice prototype.
## 1 Godot unit = 1 metre. Combat forces and timings are sourced from the uploaded spec.

const G := 9.81
const PLAYER_MASS := 75.0
const WALK_SPEED := 5.2
const SPRINT_SPEED := 8.6
const ACCEL_TIME := 0.28
const DECEL := 42.0
const JUMP_V0 := 11.1
const FALL_G := 9.81 * 1.5
const DASH_SPEED := 25.0
const DASH_TIME := 0.24
const DASH_IFRAME := 0.35
const DASH_COOLDOWN := 0.90
const COMBO_WINDOW := 8.0

const SPIN_MATRIX := [
    {"name":"0-Spin Neutral / Dead-Hang","omega":0.0,"air":0.0,"pressure":0.0,"color":Color("#94A3B8"),"behavior":"Gravity-only vertical drop; heavy vapors sink at -1.8 m/s."},
    {"name":"CC Inward / Clockwise","omega":-18.0,"air":14.5,"pressure":-126.0,"color":Color("#F59E0B"),"behavior":"Pulls cloud mass inward into a 1.4 m tight core."},
    {"name":"CCW Outward / Counter-Clockwise","omega":18.0,"air":14.5,"pressure":126.0,"color":Color("#34D399"),"behavior":"Expands droplets outward across 4.5–6.5 m radius."},
    {"name":"CC + CC Stacked Thermal Split","omega":-32.0,"air":26.0,"pressure":-407.0,"color":Color("#FB923C"),"behavior":"Ranque–Hilsch split: outer wall heats +150°C; inner core chills -40°C."},
    {"name":"CCW + CC Counter-Shear","omega":28.0,"air":31.0,"pressure":-580.0,"color":Color("#38BDF8"),"behavior":"Pinned zero-backdraft core; fuel/oxygen lock for stoichiometric blue flame."},
    {"name":"CCW + CCW Double Outward","omega":30.0,"air":24.0,"pressure":347.0,"color":Color("#4ADE80"),"behavior":"Wide 7.5 m dispersal curtain; lifts smoke/miasma at +6.5 m/s."},
    {"name":"CC + CCW Asymmetric Shear","omega":-26.0,"air":22.0,"pressure":240.0,"color":Color("#C084FC"),"behavior":"Boundary entrainment / Kármán flutter at 12 Hz."}
]

var player: CharacterBody3D
var camera_pivot: Node3D
var camera: Camera3D
var velocity_target := Vector3.ZERO
var mp := 10.0
var max_mp := 10.0
var hp := 100.0
var stamina := 100.0
var dash_timer := 0.0
var dash_cooldown := 0.0
var invulnerable_timer := 0.0
var combo_step := 0
var combo_timer := 0.0
var spin_index := 0
var selected_weapon := 0
var enemies: Array[Node3D] = []
var ui_label: Label
var combo_label: Label
var spin_label: Label
var joystick_vector := Vector2.ZERO
var touch_move := false
var game_time := 0.0
var effects: Array[Dictionary] = []

func _ready() -> void:
    _build_world()
    _build_player()
    _build_ui()
    _spawn_enemy(Vector3(0, 0, -10), "Flank Gunner", 340.0, 4.8, 6.4, Color("#D97706"))
    _spawn_enemy(Vector3(5, 0, -15), "Dragoon / Jumper", 420.0, 4.5, 6.0, Color("#DC6B43"))
    _spawn_enemy(Vector3(-6, 0, -17), "Stationary Mage", 360.0, 0.0, 0.0, Color("#8B5CF6"))
    _spawn_enemy(Vector3(0, 4.4, -22), "Overwatch Sniper", 390.0, 0.0, 0.0, Color("#EF4444"))
    _refresh_ui()

func _physics_process(delta: float) -> void:
    game_time += delta
    combo_timer = maxf(0.0, combo_timer - delta)
    if combo_timer <= 0.0:
        combo_step = 0
    dash_cooldown = maxf(0.0, dash_cooldown - delta)
    dash_timer = maxf(0.0, dash_timer - delta)
    invulnerable_timer = maxf(0.0, invulnerable_timer - delta)
    stamina = minf(100.0, stamina + 13.0 * delta)

    _move_player(delta)
    _update_enemies(delta)
    _update_effects(delta)
    _refresh_ui()

func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventKey and event.pressed and not event.echo:
        match event.keycode:
            KEY_Q: _cycle_spin()
            KEY_1: selected_weapon = 0
            KEY_2: selected_weapon = 1
            KEY_3: selected_weapon = 2
            KEY_ESCAPE: get_tree().quit()

func _build_world() -> void:
    var env := WorldEnvironment.new()
    var environment := Environment.new()
    environment.background_mode = Environment.BG_COLOR
    environment.background_color = Color("#08111F")
    environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    environment.ambient_light_color = Color("#9BB8D8")
    environment.ambient_light_energy = 0.65
    environment.tonemap_mode = Environment.TONE_MAPPER_FILMIC
    env.environment = environment
    add_child(env)

    var sun := DirectionalLight3D.new()
    sun.rotation_degrees = Vector3(-48, -32, 0)
    sun.light_energy = 1.35
    sun.shadow_enabled = true
    add_child(sun)

    _make_box("Arena floor", Vector3(0, -0.5, -9), Vector3(42, 1, 54), Color("#263747"), true)
    _make_box("North wall", Vector3(0, 3, -36), Vector3(42, 6, 1), Color("#34485A"), true)
    _make_box("West wall", Vector3(-21, 3, -9), Vector3(1, 6, 54), Color("#263A4B"), true)
    _make_box("East wall", Vector3(21, 3, -9), Vector3(1, 6, 54), Color("#263A4B"), true)
    _make_box("Raised sniper balcony", Vector3(0, 4.4, -24), Vector3(14, 0.7, 5), Color("#475569"), true)
    _make_box("Central cover", Vector3(0, 1, -9), Vector3(4.5, 2, 1.4), Color("#526274"), true)
    _make_box("West cover", Vector3(-9, 1, -17), Vector3(2, 2, 5), Color("#43576A"), true)
    _make_box("East cover", Vector3(9, 1, -19), Vector3(2, 2, 5), Color("#43576A"), true)

    for i in range(7):
        var pillar := _make_box("Pillar %d" % i, Vector3(-15 + i * 5, 2.0, -31), Vector3(1.2, 4, 1.2), Color("#3C5267"), true)
        pillar.rotation.y = deg_to_rad(i * 7)

func _make_box(label_text: String, pos: Vector3, size: Vector3, color: Color, collision: bool) -> Node3D:
    var body: StaticBody3D
    if collision:
        body = StaticBody3D.new()
    else:
        body = StaticBody3D.new()
    body.name = label_text
    body.position = pos
    var mesh := MeshInstance3D.new()
    var box := BoxMesh.new()
    box.size = size
    mesh.mesh = box
    var mat := StandardMaterial3D.new()
    mat.albedo_color = color
    mat.roughness = 0.82
    mesh.material_override = mat
    body.add_child(mesh)
    var shape := CollisionShape3D.new()
    var box_shape := BoxShape3D.new()
    box_shape.size = size
    shape.shape = box_shape
    body.add_child(shape)
    add_child(body)
    return body

func _build_player() -> void:
    player = CharacterBody3D.new()
    player.name = "Protagonist — Primary Bard"
    player.position = Vector3(0, 0.05, 3)
    var capsule := CapsuleMesh.new()
    capsule.radius = 0.36
    capsule.height = 1.80
    var mesh := MeshInstance3D.new()
    mesh.mesh = capsule
    var mat := StandardMaterial3D.new()
    mat.albedo_color = Color("#D6E4F0")
    mat.metallic = 0.28
    mat.roughness = 0.42
    mesh.material_override = mat
    mesh.position.y = 0.9
    player.add_child(mesh)
    var collision := CollisionShape3D.new()
    var cap_shape := CapsuleShape3D.new()
    cap_shape.radius = 0.36
    cap_shape.height = 1.80
    collision.shape = cap_shape
    collision.position.y = 0.9
    player.add_child(collision)
    var staff := MeshInstance3D.new()
    var cyl := CylinderMesh.new()
    cyl.top_radius = 0.045
    cyl.bottom_radius = 0.045
    cyl.height = 2.2
    staff.mesh = cyl
    staff.position = Vector3(0.48, 0.95, -0.1)
    staff.rotation.z = deg_to_rad(-12)
    var staff_mat := StandardMaterial3D.new()
    staff_mat.albedo_color = Color("#C5A36A")
    staff_mat.metallic = 0.55
    staff.material_override = staff_mat
    player.add_child(staff)
    add_child(player)

    camera_pivot = Node3D.new()
    camera_pivot.position = Vector3(0, 1.4, 0)
    player.add_child(camera_pivot)
    camera = Camera3D.new()
    camera.position = Vector3(0, 3.3, 7.8)
    camera.rotation_degrees = Vector3(-13, 0, 0)
    camera.current = true
    camera.fov = 72
    camera_pivot.add_child(camera)

func _move_player(delta: float) -> void:
    var input_vec := Vector2(
        Input.get_action_strength("move_right") - Input.get_action_strength("move_left"),
        Input.get_action_strength("move_back") - Input.get_action_strength("move_forward")
    )
    if joystick_vector.length() > 0.12:
        input_vec = joystick_vector
    if input_vec.length() > 1.0:
        input_vec = input_vec.normalized()

    var basis := camera.global_transform.basis
    var forward := -basis.z
    var right := basis.x
    forward.y = 0
    right.y = 0
    forward = forward.normalized()
    right = right.normalized()
    var direction := (right * input_vec.x + forward * -input_vec.y).normalized()
    var speed := SPRINT_SPEED if Input.is_action_pressed("sprint") else WALK_SPEED

    if dash_timer > 0.0:
        player.velocity.x = velocity_target.x
        player.velocity.z = velocity_target.z
    else:
        var target := direction * speed
        var accel := SPRINT_SPEED / ACCEL_TIME
        player.velocity.x = move_toward(player.velocity.x, target.x, accel * delta)
        player.velocity.z = move_toward(player.velocity.z, target.z, accel * delta)
        if direction == Vector3.ZERO:
            player.velocity.x = move_toward(player.velocity.x, 0.0, DECEL * delta)
            player.velocity.z = move_toward(player.velocity.z, 0.0, DECEL * delta)

    if not player.is_on_floor():
        player.velocity.y -= FALL_G * delta
    elif Input.is_action_just_pressed("jump"):
        player.velocity.y = JUMP_V0

    if Input.is_action_just_pressed("dash"):
        _dash()
    player.move_and_slide()

    if direction.length() > 0.1:
        var look := player.global_position + direction
        player.look_at(Vector3(look.x, player.global_position.y, look.z), Vector3.UP)

func _dash() -> void:
    if dash_cooldown > 0.0 or stamina < 12.0:
        return
    var dir := Vector3(-camera.global_transform.basis.z.x, 0, -camera.global_transform.basis.z.z).normalized()
    if joystick_vector.length() > 0.12:
        var basis := camera.global_transform.basis
        dir = (basis.x * joystick_vector.x + Vector3(-basis.z.x, 0, -basis.z.z) * -joystick_vector.y).normalized()
    velocity_target = dir * DASH_SPEED
    dash_timer = DASH_TIME
    invulnerable_timer = DASH_IFRAME
    dash_cooldown = DASH_COOLDOWN
    stamina -= 12.0
    _spawn_ring(player.global_position + Vector3.UP * 0.8, Color("#38BDF8"), 1.8)

func _attack() -> void:
    var weapon_names := ["Metal-Banded Charged Staff", "Smooth Blunt Iron Mace", "Throwing Knives"]
    var ranges := [2.2, 1.6, 19.0]
    var forces := [1350.0, 2150.0, 380.0]
    var impulse := [54.0, 82.0, 5.8]
    var dmg := [24.0, 32.0, 18.0]
    var idx := selected_weapon
    var target := _nearest_enemy(ranges[idx] + 1.0)
    if target != null:
        var dir := (target.global_position - player.global_position).normalized()
        if idx == 2:
            _spawn_projectile(dir, forces[idx], dmg[idx], Color("#CBD5E1"))
        else:
            target.apply_central_impulse(dir * impulse[idx] * 2.0)
            _damage_enemy(target, dmg[idx], forces[idx])
    else:
        if idx == 2:
            var dir := -player.global_transform.basis.z
            _spawn_projectile(dir, forces[idx], dmg[idx], Color("#CBD5E1"))
        else:
            _spawn_ring(player.global_position + Vector3.UP * 0.8, Color("#CBD5E1"), ranges[idx])
    _advance_combo()
    _refresh_ui()

func _cast_wind() -> void:
    if mp < 1.0:
        return
    mp -= 1.0
    spin_index = 4 if spin_index == 0 else spin_index
    var data: Dictionary = SPIN_MATRIX[spin_index]
    var radius := 5.0 + maxf(0, combo_step - 3) * 1.6
    var color: Color = data.color
    _spawn_ring(player.global_position + Vector3.UP * 0.5, color, radius)
    for enemy in enemies:
        if not is_instance_valid(enemy):
            continue
        var offset: Vector3 = enemy.global_position - player.global_position
        var dist := Vector2(offset.x, offset.z).length()
        if dist <= radius:
            var dir := Vector3(offset.x, 0.15, offset.z).normalized()
            var inward := data.pressure < 0.0
            var force := 680.0 * _combo_force_scale()
            enemy.apply_central_impulse((-dir if inward else dir) * force * 0.035)
            _damage_enemy(enemy, 15.0 * _combo_damage_scale(), force)
    _advance_combo()
    _refresh_ui()

func _cast_ember() -> void:
    if mp < 1.0:
        return
    mp -= 1.0
    var dir := -player.global_transform.basis.z
    _spawn_projectile(dir, 140.0, 22.0 * _combo_damage_scale(), Color("#F97316"))
    _advance_combo()
    _refresh_ui()

func _cycle_spin() -> void:
    spin_index = (spin_index + 1) % SPIN_MATRIX.size()
    _refresh_ui()

func _advance_combo() -> void:
    if combo_timer <= 0.0:
        combo_step = 0
    combo_step = mini(combo_step + 1, 7)
    combo_timer = COMBO_WINDOW
    _refresh_ui()

func _combo_force_scale() -> float:
    var scales := [1.15, 1.15, 1.15, 1.50, 1.80, 2.10, 2.50]
    return scales[maxi(0, combo_step - 1)]

func _combo_damage_scale() -> float:
    var scales := [1.12, 1.20, 1.36, 1.60, 1.92, 2.25, 2.55]
    return scales[maxi(0, combo_step - 1)]

func _spawn_projectile(direction: Vector3, force: float, damage: float, color: Color) -> void:
    var projectile := RigidBody3D.new()
    projectile.position = player.global_position + Vector3.UP * 1.15 + direction * 0.75
    projectile.mass = 0.18
    projectile.contact_monitor = true
    projectile.max_contacts_reported = 4
    projectile.continuous_cd = true
    var mesh := MeshInstance3D.new()
    var sphere := SphereMesh.new()
    sphere.radius = 0.12
    sphere.height = 0.24
    mesh.mesh = sphere
    var mat := StandardMaterial3D.new()
    mat.albedo_color = color
    mat.emission_enabled = true
    mat.emission = color
    mat.emission_energy_multiplier = 1.4
    mesh.material_override = mat
    projectile.add_child(mesh)
    var collision := CollisionShape3D.new()
    var shape := SphereShape3D.new()
    shape.radius = 0.12
    collision.shape = shape
    projectile.add_child(collision)
    add_child(projectile)
    projectile.linear_velocity = direction.normalized() * (32.0 if color == Color("#CBD5E1") else 28.0)
    projectile.add_to_group("player_projectile")
    projectile.set_meta("damage", damage)
    projectile.set_meta("force", force)
    projectile.set_meta("life", 2.5)
    projectile.body_entered.connect(_on_projectile_hit.bind(projectile))

func _on_projectile_hit(body: Node, projectile: RigidBody3D) -> void:
    if not is_instance_valid(projectile):
        return
    if body in enemies:
        _damage_enemy(body, float(projectile.get_meta("damage", 18.0)), float(projectile.get_meta("force", 380.0)))
    projectile.queue_free()

func _damage_enemy(enemy: Node3D, damage: float, force: float) -> void:
    if not is_instance_valid(enemy):
        return
    enemy.set_meta("hp", maxf(0.0, float(enemy.get_meta("hp", 100.0)) - damage))
    enemy.set_meta("last_force", force)
    enemy.freeze = false
    var mesh := enemy.get_node_or_null("Visual") as MeshInstance3D
    if mesh:
        var mat := StandardMaterial3D.new()
        mat.albedo_color = Color("#FCA5A5")
        mesh.material_override = mat
    if float(enemy.get_meta("hp", 0.0)) <= 0.0:
        _spawn_ring(enemy.global_position + Vector3.UP, Color("#F59E0B"), 2.0)
        enemies.erase(enemy)
        enemy.queue_free()

func _spawn_enemy(pos: Vector3, enemy_name: String, health: float, walk: float, sprint: float, color: Color) -> void:
    var enemy := RigidBody3D.new()
    enemy.name = enemy_name
    enemy.position = pos
    enemy.mass = 78.0 if enemy_name == "Flank Gunner" else 105.0
    enemy.freeze = true
    enemy.set_meta("hp", health)
    enemy.set_meta("walk", walk)
    enemy.set_meta("sprint", sprint)
    enemy.set_meta("attack_cd", 1.5)
    var mesh := MeshInstance3D.new()
    mesh.name = "Visual"
    var cap := CapsuleMesh.new()
    cap.radius = 0.37
    cap.height = 1.78
    mesh.mesh = cap
    mesh.position.y = 0.89
    var mat := StandardMaterial3D.new()
    mat.albedo_color = color
    mat.metallic = 0.15
    mesh.material_override = mat
    enemy.add_child(mesh)
    var collision := CollisionShape3D.new()
    var shape := CapsuleShape3D.new()
    shape.radius = 0.37
    shape.height = 1.78
    collision.shape = shape
    collision.position.y = 0.89
    enemy.add_child(collision)
    add_child(enemy)
    enemies.append(enemy)

func _update_enemies(delta: float) -> void:
    for enemy in enemies:
        if not is_instance_valid(enemy):
            continue
        var offset: Vector3 = player.global_position - enemy.global_position
        var dist := Vector2(offset.x, offset.z).length()
        if enemy.name == "Stationary Mage" or enemy.name == "Overwatch Sniper":
            continue
        if dist > 2.0:
            var dir := Vector3(offset.x, 0, offset.z).normalized()
            var speed := float(enemy.get_meta("walk", 4.5))
            enemy.position += dir * speed * delta * 0.35
        else:
            var cd := float(enemy.get_meta("attack_cd", 0.0)) - delta
            enemy.set_meta("attack_cd", cd)
            if cd <= 0.0:
                if invulnerable_timer <= 0.0:
                    hp = maxf(0.0, hp - 7.0)
                enemy.set_meta("attack_cd", 1.5)

func _nearest_enemy(max_range: float) -> Node3D:
    var best: Node3D = null
    var best_dist := max_range
    for enemy in enemies:
        if is_instance_valid(enemy):
            var d := player.global_position.distance_to(enemy.global_position)
            if d < best_dist:
                best = enemy
                best_dist = d
    return best

func _spawn_ring(pos: Vector3, color: Color, radius: float) -> void:
    var ring := MeshInstance3D.new()
    var torus := TorusMesh.new()
    torus.inner_radius = maxf(0.04, radius * 0.035)
    torus.outer_radius = maxf(0.08, radius * 0.055)
    ring.mesh = torus
    ring.position = pos
    ring.rotation.x = deg_to_rad(90)
    var mat := StandardMaterial3D.new()
    mat.albedo_color = color
    mat.emission_enabled = true
    mat.emission = color
    mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
    mat.albedo_color.a = 0.75
    ring.material_override = mat
    add_child(ring)
    effects.append({"node":ring,"life":0.55,"max":0.55,"scale":radius})

func _update_effects(delta: float) -> void:
    for i in range(effects.size() - 1, -1, -1):
        var e: Dictionary = effects[i]
        e.life -= delta
        var node: Node3D = e.node
        if not is_instance_valid(node) or e.life <= 0.0:
            if is_instance_valid(node):
                node.queue_free()
            effects.remove_at(i)
        else:
            var t := 1.0 - e.life / e.max
            node.scale = Vector3.ONE * (0.35 + t * float(e.scale) * 0.15)
            e.node = node
            effects[i] = e

func _build_ui() -> void:
    var layer := CanvasLayer.new()
    add_child(layer)
    var root_ui := Control.new()
    root_ui.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    root_ui.mouse_filter = Control.MOUSE_FILTER_PASS
    layer.add_child(root_ui)

    ui_label = Label.new()
    ui_label.position = Vector2(20, 16)
    ui_label.add_theme_font_size_override("font_size", 19)
    ui_label.add_theme_color_override("font_color", Color("#E5F3FF"))
    root_ui.add_child(ui_label)

    combo_label = Label.new()
    combo_label.position = Vector2(20, 80)
    combo_label.add_theme_font_size_override("font_size", 17)
    combo_label.add_theme_color_override("font_color", Color("#FBBF24"))
    root_ui.add_child(combo_label)

    spin_label = Label.new()
    spin_label.position = Vector2(20, 112)
    spin_label.add_theme_font_size_override("font_size", 13)
    spin_label.add_theme_color_override("font_color", Color("#7DD3FC"))
    spin_label.size = Vector2(560, 50)
    spin_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    root_ui.add_child(spin_label)

    var joy := Control.new()
    joy.name = "TouchJoystick"
    joy.position = Vector2(28, -205)
    joy.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
    joy.size = Vector2(180, 180)
    joy.mouse_filter = Control.MOUSE_FILTER_STOP
    joy.draw.connect(func(): _draw_joystick(joy))
    joy.gui_input.connect(func(event): _joystick_input(event, joy))
    root_ui.add_child(joy)

    _add_button(root_ui, "STAFF", Vector2(-205, -90), Vector2(94, 64), func(): _attack(), Color("#64748B"))
    _add_button(root_ui, "WIND", Vector2(-110, -165), Vector2(94, 64), func(): _cast_wind(), Color("#0E7490"))
    _add_button(root_ui, "EMBER", Vector2(-110, -90), Vector2(94, 64), func(): _cast_ember(), Color("#C2410C"))
    _add_button(root_ui, "DASH", Vector2(-205, -165), Vector2(94, 64), func(): _dash(), Color("#1D4ED8"))
    _add_button(root_ui, "SPIN ↻", Vector2(-110, -240), Vector2(94, 56), func(): _cycle_spin(), Color("#6D28D9"))
    _add_button(root_ui, "JUMP", Vector2(-205, -240), Vector2(94, 56), func(): _jump_touch(), Color("#475569"))
    _add_button(root_ui, "WEAPON", Vector2(-110, -315), Vector2(94, 54), func(): _cycle_weapon(), Color("#334155"))

func _add_button(parent: Control, title: String, offset: Vector2, size: Vector2, callback: Callable, color: Color) -> void:
    var b := Button.new()
    b.text = title
    b.size = size
    b.position = offset
    b.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
    b.add_theme_font_size_override("font_size", 15)
    b.add_theme_color_override("font_color", Color.WHITE)
    var style := StyleBoxFlat.new()
    style.bg_color = color
    style.corner_radius_top_left = 14
    style.corner_radius_top_right = 14
    style.corner_radius_bottom_left = 14
    style.corner_radius_bottom_right = 14
    b.add_theme_stylebox_override("normal", style)
    b.add_theme_stylebox_override("hover", style)
    b.add_theme_stylebox_override("pressed", style)
    b.pressed.connect(callback)
    parent.add_child(b)

func _draw_joystick(joy: Control) -> void:
    var center := joy.size * 0.5
    joy.draw_circle(center, 72.0, Color(0.08, 0.14, 0.22, 0.52))
    joy.draw_arc(center, 72.0, 0, TAU, 64, Color("#94A3B8"), 3.0)
    joy.draw_circle(center + joystick_vector * 45.0, 28.0, Color(0.22, 0.72, 0.91, 0.82))

func _joystick_input(event: InputEvent, joy: Control) -> void:
    if event is InputEventScreenTouch:
        touch_move = event.pressed
        if touch_move:
            _set_joystick(event.position, joy)
        else:
            joystick_vector = Vector2.ZERO
        joy.queue_redraw()
    elif event is InputEventScreenDrag and touch_move:
        _set_joystick(event.position, joy)
        joy.queue_redraw()

func _set_joystick(pos: Vector2, joy: Control) -> void:
    var local := pos - joy.global_position
    joystick_vector = ((local - joy.size * 0.5) / 62.0).limit_length(1.0)

func _jump_touch() -> void:
    if player.is_on_floor():
        player.velocity.y = JUMP_V0

func _cycle_weapon() -> void:
    selected_weapon = (selected_weapon + 1) % 3
    _refresh_ui()

func _refresh_ui() -> void:
    if not is_instance_valid(ui_label):
        return
    var weapon := ["Staff","Mace","Knives"][selected_weapon]
    ui_label.text = "HP %03d   MP %04.1f / %04.1f   STA %03d   %s" % [int(hp), mp, max_mp, int(stamina), weapon]
    combo_label.text = "COMBO  %d / 7     WINDOW %.1fs     FORCE ×%.2f     DAMAGE ×%.2f" % [combo_step, combo_timer, _combo_force_scale(), _combo_damage_scale()]
    var spin: Dictionary = SPIN_MATRIX[spin_index]
    spin_label.text = "%s | ω %.0f rad/s | vθ %.1f m/s | ΔP %.0f Pa\n%s" % [spin.name, spin.omega, spin.air, spin.pressure, spin.behavior]
