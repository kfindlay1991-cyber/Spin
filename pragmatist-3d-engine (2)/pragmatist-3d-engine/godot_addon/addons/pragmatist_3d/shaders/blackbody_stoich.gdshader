shader_type spatial;
render_mode blend_add, unshaded, cull_disabled;

// Godot 4 equivalent of shaders/blackbody_stoich.glsl and unreal_engine/M_BlackbodyStoich_HLSL.hlsl
uniform float u_temp_k : hint_range(293.0, 15000.0) = 1920.0;
uniform float u_phi : hint_range(0.2, 2.0) = 1.0;
uniform float u_delta_p : hint_range(-900.0, 500.0) = -580.0;
uniform float u_karman_hz : hint_range(1.0, 40.0) = 20.0;

void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float r = length(p);
	if (r > 1.0) {
		discard;
	}

	float angle = atan(p.y, p.x);
	float spin_sign = u_delta_p < 0.0 ? -1.0 : 1.0;
	float swirl = sin(angle * 6.0 + TIME * 7.0 * spin_sign - r * 8.0) * 0.5 + 0.5;
	float flutter = 0.92 + 0.08 * sin(TIME * u_karman_hz * 0.5);

	vec3 steam_col = vec3(0.580, 0.639, 0.722);
	vec3 orange_col = vec3(0.976, 0.451, 0.086);
	vec3 cobalt_col = vec3(0.220, 0.741, 0.973);
	vec3 deep_blue_col = vec3(0.114, 0.306, 0.847);
	vec3 qgp_violet = vec3(0.753, 0.518, 0.988);
	vec3 qgp_white = vec3(0.973, 0.980, 0.988);

	vec3 col = steam_col;
	float boost = 1.0;

	if (u_temp_k < 650.0) {
		col = steam_col;
		boost = 0.55;
	} else if (u_temp_k < 1550.0) {
		float t = clamp((u_temp_k - 650.0) / 900.0, 0.0, 1.0);
		col = mix(steam_col, orange_col, t);
		boost = 1.8;
	} else if (u_temp_k < 4500.0) {
		float stoich = clamp(1.0 - abs(u_phi - 1.0) * 1.8, 0.0, 1.0);
		vec3 blue_core = mix(deep_blue_col, cobalt_col, clamp((u_temp_k - 1550.0) / 2950.0, 0.0, 1.0));
		col = mix(orange_col, blue_core, stoich);
		boost = 2.8;
	} else {
		float t = clamp((u_temp_k - 4500.0) / 7000.0, 0.0, 1.0);
		col = mix(qgp_violet, qgp_white, t);
		boost = 4.2;
	}

	float edge_fade = smoothstep(1.0, 0.15, r);
	ALBEDO = col * (0.75 + 0.35 * swirl) * boost * flutter;
	ALPHA = edge_fade * clamp(0.45 + 0.55 * swirl, 0.0, 1.0);
}
