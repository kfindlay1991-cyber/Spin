#version 300 es
precision highp float;

layout(location = 0) in vec3 a_position; // Quad vertices [-1.0, 1.0]
layout(location = 1) in vec2 a_uv;       // UV coordinates [-1.0, 1.0]

uniform mat4 u_model;
uniform mat4 u_view;
uniform mat4 u_projection;
uniform float u_radius_m;  // Physical AoE radius in meters (e.g., 1.4m core to 13.4m Chain 7)
uniform bool u_billboard;  // True for spherical cores/vortices, False for flat ground/wall wards

out vec2 v_uv;
out float v_world_radius;

void main() {
    v_uv = a_uv;
    v_world_radius = u_radius_m;

    vec3 scaledPos = a_position * u_radius_m;

    if (u_billboard) {
        mat4 modelView = u_view * u_model;
        modelView[0][0] = u_radius_m; modelView[0][1] = 0.0; modelView[0][2] = 0.0;
        modelView[1][0] = 0.0; modelView[1][1] = u_radius_m; modelView[1][2] = 0.0;
        modelView[2][0] = 0.0; modelView[2][1] = 0.0; modelView[2][2] = u_radius_m;
        gl_Position = u_projection * modelView * vec4(a_position, 1.0);
    } else {
        gl_Position = u_projection * u_view * u_model * vec4(scaledPos, 1.0);
    }
}
