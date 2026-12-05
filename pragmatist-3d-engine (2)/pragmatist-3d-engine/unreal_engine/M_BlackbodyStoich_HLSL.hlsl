// Unreal Engine 5 Material Custom Node (HLSL)
// Equivalent of shaders/blackbody_stoich.glsl
// Inputs:
//   float TempK       (293.0 to 15000.0)
//   float Phi         (Equivalence Ratio: 0.2 to 2.0, ~1.0 = Stoichiometric)
//   float DeltaP_Pa   (Core Pressure Differential: -900.0 to +500.0)
//   float TimeSec     (Scene Time)
//   float2 UV         (0..1)
// Output:
//   float4 (RGB Emissive + Alpha/Opacity)

float3 steamCol = float3(0.580, 0.639, 0.722);      // #94A3B8
float3 orangeCol = float3(0.976, 0.451, 0.086);     // #F97316
float3 cobaltCol = float3(0.220, 0.741, 0.973);     // #38BDF8
float3 deepBlueCol = float3(0.114, 0.306, 0.847);   // #1D4ED8
float3 qgpViolet = float3(0.753, 0.518, 0.988);     // #C084FC
float3 qgpWhite = float3(0.973, 0.980, 0.988);      // #F8FAFC

float3 col = steamCol;
float emissiveBoost = 1.0;

if (TempK < 650.0) {
    col = steamCol;
    emissiveBoost = 0.45;
} else if (TempK < 1550.0) {
    float t = saturate((TempK - 650.0) / 900.0);
    col = lerp(steamCol, orangeCol, t);
    emissiveBoost = 2.5;
} else if (TempK < 4500.0) {
    float stoich = saturate(1.0 - abs(Phi - 1.0) * 1.8);
    float3 blueCore = lerp(deepBlueCol, cobaltCol, saturate((TempK - 1550.0) / 1000.0));
    col = lerp(orangeCol, blueCore, stoich);
    emissiveBoost = lerp(4.0, 14.0, stoich);
} else {
    float qgpMix = saturate((TempK - 4500.0) / 7000.0);
    col = lerp(qgpViolet, qgpWhite, qgpMix);
    emissiveBoost = lerp(16.0, 48.0, qgpMix);
}

// Radial containment falloff & Karman swirl modulation
float2 centered = UV * 2.0 - 1.0;
float r = length(centered);
float angle = atan2(centered.y, centered.x);
float swirl = sin(angle * 6.0 - TimeSec * 8.0 * sign(DeltaP_Pa - 0.01) + r * 6.0) * 0.5 + 0.5;
float coreMask = smoothstep(1.0, 0.15, r);
float alpha = saturate(coreMask * (0.65 + 0.35 * swirl));

return float4(col * emissiveBoost * alpha, alpha);
