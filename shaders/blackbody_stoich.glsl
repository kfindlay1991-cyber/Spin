#version 300 es
precision highp float;

in vec2 v_uv;
in float v_world_radius;
out vec4 fragColor;

uniform float u_time;
uniform float u_temp_k;   // 293 K to 11,500 K
uniform float u_phi;      // Equivalence Ratio (0.2 to 2.0, ~1.0 = Stoichiometric)
uniform float u_delta_p;  // Core pressure differential (-900 to +500 Pa)

void main() {
    vec2 p = v_uv;
    float r = length(p);
    if (r > 1.0) discard;

    float angle = atan(p.y, p.x);
    float spinSign = u_delta_p < 0.0 ? -1.0 : 1.0;
    float swirl = sin(angle * 6.0 + u_time * 7.0 * spinSign - r * 8.0) * 0.5 + 0.5;

    vec3 steamCol = vec3(0.580, 0.639, 0.722);
    vec3 orangeCol = vec3(0.976, 0.451, 0.086);
    vec3 cobaltCol = vec3(0.220, 0.741, 0.973);
    vec3 deepBlueCol = vec3(0.114, 0.306, 0.847);
    vec3 qgpViolet = vec3(0.753, 0.518, 0.988);
    vec3 qgpWhite = vec3(0.973, 0.980, 0.988);

    vec3 col = steamCol;
    if (u_temp_k < 650.0) {
        col = steamCol;
    } else if (u_temp_k < 1550.0) {
        col = mix(steamCol, orangeCol, clamp((u_temp_k - 650.0) / 900.0, 0.0, 1.0));
    } else if (u_temp_k < 4500.0) {
        float stoich = clamp(1.0 - abs(u_phi - 1.0) * 1.8, 0.0, 1.0);
        vec3 blueCore = mix(deepBlueCol, cobaltCol, clamp((u_temp_k - 1550.0) / 1000.0, 0.0, 1.0));
        col = mix(orangeCol, blueCore, stoich);
    } else {
        float qgpMix = clamp((u_temp_k - 4500.0) / 7000.0, 0.0, 1.0);
        col = mix(qgpViolet, qgpWhite, qgpMix);
    }

    float falloff = smoothstep(1.0, 0.08, r);
    float alpha = clamp(falloff * (0.6 + 0.4 * swirl), 0.0, 1.0);
    fragColor = vec4(col * (0.85 + 0.65 * falloff), alpha);
}
