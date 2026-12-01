#version 300 es
precision highp float;
precision highp sampler3D;

uniform sampler3D uVel;
uniform sampler3D uDensity;
uniform sampler3D uPressure;
uniform sampler3D uStress;

uniform vec3 uTexelSize;
uniform vec3 uGridSpacing;
uniform float uDt;
uniform float uCoriolisF;
uniform float uEkmanDepth;
uniform float uTauEkman;
uniform float uAlphaEkman;
uniform float uEpsF;
uniform float uEpsMass;
uniform float uAlphaBaro;
uniform float uRhoMin;
uniform vec3 uRotAxis;
uniform float uTauGeo;

in vec3 vUvw;
out vec4 fragColor;

float sampleRho(vec3 uvw) {
  return max(texture(uDensity, clamp(uvw, vec3(0.0), vec3(1.0))).r, uRhoMin);
}

float sampleP(vec3 uvw) {
  return texture(uPressure, clamp(uvw, vec3(0.0), vec3(1.0))).r;
}

vec2 sampleStressTop(vec2 xy) {
  return texture(uStress, vec3(clamp(xy, vec2(0.0), vec2(1.0)), 1.0 - 0.5 * uTexelSize.z)).rg;
}

vec3 gradRho(vec3 uvw) {
  float dx = uTexelSize.x;
  float dy = uTexelSize.y;
  float dz = uTexelSize.z;
  return vec3(
    (sampleRho(uvw + vec3(dx, 0.0, 0.0)) - sampleRho(uvw - vec3(dx, 0.0, 0.0))) / (2.0 * uGridSpacing.x),
    (sampleRho(uvw + vec3(0.0, dy, 0.0)) - sampleRho(uvw - vec3(0.0, dy, 0.0))) / (2.0 * uGridSpacing.y),
    (sampleRho(uvw + vec3(0.0, 0.0, dz)) - sampleRho(uvw - vec3(0.0, 0.0, dz))) / (2.0 * uGridSpacing.z)
  );
}

vec3 gradP(vec3 uvw) {
  float dx = uTexelSize.x;
  float dy = uTexelSize.y;
  float dz = uTexelSize.z;
  return vec3(
    (sampleP(uvw + vec3(dx, 0.0, 0.0)) - sampleP(uvw - vec3(dx, 0.0, 0.0))) / (2.0 * uGridSpacing.x),
    (sampleP(uvw + vec3(0.0, dy, 0.0)) - sampleP(uvw - vec3(0.0, dy, 0.0))) / (2.0 * uGridSpacing.y),
    (sampleP(uvw + vec3(0.0, 0.0, dz)) - sampleP(uvw - vec3(0.0, 0.0, dz))) / (2.0 * uGridSpacing.z)
  );
}

vec3 baroclinicCurlVel(vec3 uvw) {
  float dx = uTexelSize.x;
  float dy = uTexelSize.y;
  float dz = uTexelSize.z;

  vec3 gR_xp = gradRho(uvw + vec3(dx, 0.0, 0.0));
  vec3 gP_xp = gradP(uvw + vec3(dx, 0.0, 0.0));
  vec3 psi_xp = cross(gR_xp, gP_xp) / max(sampleRho(uvw + vec3(dx, 0.0, 0.0)) * sampleRho(uvw + vec3(dx, 0.0, 0.0)), uRhoMin * uRhoMin);

  vec3 gR_xm = gradRho(uvw - vec3(dx, 0.0, 0.0));
  vec3 gP_xm = gradP(uvw - vec3(dx, 0.0, 0.0));
  vec3 psi_xm = cross(gR_xm, gP_xm) / max(sampleRho(uvw - vec3(dx, 0.0, 0.0)) * sampleRho(uvw - vec3(dx, 0.0, 0.0)), uRhoMin * uRhoMin);

  vec3 gR_yp = gradRho(uvw + vec3(0.0, dy, 0.0));
  vec3 gP_yp = gradP(uvw + vec3(0.0, dy, 0.0));
  vec3 psi_yp = cross(gR_yp, gP_yp) / max(sampleRho(uvw + vec3(0.0, dy, 0.0)) * sampleRho(uvw + vec3(0.0, dy, 0.0)), uRhoMin * uRhoMin);

  vec3 gR_ym = gradRho(uvw - vec3(0.0, dy, 0.0));
  vec3 gP_ym = gradP(uvw - vec3(0.0, dy, 0.0));
  vec3 psi_ym = cross(gR_ym, gP_ym) / max(sampleRho(uvw - vec3(0.0, dy, 0.0)) * sampleRho(uvw - vec3(0.0, dy, 0.0)), uRhoMin * uRhoMin);

  vec3 gR_zp = gradRho(uvw + vec3(0.0, 0.0, dz));
  vec3 gP_zp = gradP(uvw + vec3(0.0, 0.0, dz));
  vec3 psi_zp = cross(gR_zp, gP_zp) / max(sampleRho(uvw + vec3(0.0, 0.0, dz)) * sampleRho(uvw + vec3(0.0, 0.0, dz)), uRhoMin * uRhoMin);

  vec3 gR_zm = gradRho(uvw - vec3(0.0, 0.0, dz));
  vec3 gP_zm = gradP(uvw - vec3(0.0, 0.0, dz));
  vec3 psi_zm = cross(gR_zm, gP_zm) / max(sampleRho(uvw - vec3(0.0, 0.0, dz)) * sampleRho(uvw - vec3(0.0, 0.0, dz)), uRhoMin * uRhoMin);

  float dPsiZ_dy = (psi_yp.z - psi_ym.z) / (2.0 * uGridSpacing.y);
  float dPsiY_dz = (psi_zp.y - psi_zm.y) / (2.0 * uGridSpacing.z);
  float dPsiX_dz = (psi_zp.x - psi_zm.x) / (2.0 * uGridSpacing.z);
  float dPsiZ_dx = (psi_xp.z - psi_xm.z) / (2.0 * uGridSpacing.x);
  float dPsiY_dx = (psi_xp.y - psi_xm.y) / (2.0 * uGridSpacing.x);
  float dPsiX_dy = (psi_yp.x - psi_ym.x) / (2.0 * uGridSpacing.y);

  return vec3(dPsiZ_dy - dPsiY_dz, dPsiX_dz - dPsiZ_dx, dPsiY_dx - dPsiX_dy);
}

void main() {
  vec3 vel = texture(uVel, vUvw).xyz;
  float rho = sampleRho(vUvw);
  float depthBelowTop = max((1.0 - vUvw.y) * (uGridSpacing.y / max(uTexelSize.y, 1e-6)), 0.0);
  float decay = exp(-depthBelowTop / max(uEkmanDepth, 1e-4));
  float denomF = max(rho * abs(uCoriolisF), uEpsF);

  float dx = uTexelSize.x;
  float dy = uTexelSize.y;
  vec2 tau_xp = sampleStressTop(vUvw.xy + vec2(dx, 0.0));
  vec2 tau_xm = sampleStressTop(vUvw.xy - vec2(dx, 0.0));
  vec2 tau_yp = sampleStressTop(vUvw.xy + vec2(0.0, dy));
  vec2 tau_ym = sampleStressTop(vUvw.xy - vec2(0.0, dy));

  float curlTau =
    (tau_yp.y - tau_ym.y) / (2.0 * uGridSpacing.x) -
    (tau_xp.x - tau_xm.x) / (2.0 * uGridSpacing.y);

  float wEkmanTarget = (uAlphaEkman / denomF) * curlTau * decay;
  float ekmanBlend = 1.0 - exp(-uDt / max(uTauEkman, 1e-4));
  vel.y += ekmanBlend * (wEkmanTarget - vel.y);

  vec2 tauHere = sampleStressTop(vUvw.xy);
  float denomMass = max(rho * uEkmanDepth, uEpsMass);
  vel.xz += (uDt / denomMass) * tauHere * decay;

  vel += uAlphaBaro * uDt * baroclinicCurlVel(vUvw);

  vec3 gp = gradP(vUvw);
  vec3 gradPHoriz = vec3(gp.x, 0.0, gp.z);
  vec3 uGeostrophic = (1.0 / denomF) * cross(normalize(uRotAxis), gradPHoriz);

  float geoBlend = 1.0 - exp(-uDt / max(uTauGeo, 1e-4));
  vel.xz = mix(vel.xz, uGeostrophic.xz, geoBlend);

  fragColor = vec4(vel, 1.0);
}
