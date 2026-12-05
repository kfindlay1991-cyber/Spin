#version 300 es
precision highp float;

in vec2 v_uv; // [0.0, 1.0] across telemetry panel
out vec4 fragColor;

uniform float u_time;
uniform float u_freq_hz;    // Driven by Karman flutter (12 Hz) or Rijke Horn (180-260 Hz)
uniform float u_amplitude;  // Normalized pressure amplitude (abs(deltaP) / 580.0)
uniform vec3 u_wave_color;  // Match active Spin Polarity hex

void main() {
    float y = v_uv.y - 0.5;
    float visualFreq = clamp(u_freq_hz * 0.5, 2.0, 30.0);
    float wave = sin(v_uv.x * visualFreq * 6.28318 - u_time * 8.0) * (0.35 * u_amplitude);
    wave += cos(v_uv.x * visualFreq * 12.566 + u_time * 5.0) * (0.08 * u_amplitude);

    float dist = abs(y - wave);
    float beam = smoothstep(0.025, 0.004, dist);
    float glow = smoothstep(0.12, 0.0, dist) * 0.35;

    float grid = step(0.96, fract(v_uv.x * 10.0)) + step(0.96, fract(v_uv.y * 4.0));
    vec3 col = u_wave_color * (beam + glow) + vec3(0.15, 0.25, 0.35) * grid * 0.25;

    fragColor = vec4(col, clamp(beam + glow + grid * 0.15, 0.0, 1.0));
}
