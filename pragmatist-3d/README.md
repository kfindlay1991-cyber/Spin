# Pragmatist 3D

Organized specifications, simulation data contracts, a GLSL field shader, and versioned browser prototypes for the Pragmatist 3D project.

## Folders

- `specs/` contains the stratified-city architectural/continuum-physics blueprint and the unified application architecture proposal.
- `data/` contains the physics constants note plus JSON-formatted vessel/media and trace/camera contracts. Unspecified vessel dimensions and strength ratings remain `null`; configure them before enabling dependent behaviors. The trace catalog defines a 60-trace target, but no trace recordings are included yet.
- `shaders/` contains the GLSL ES 3.0 Ekman, baroclinic, and geostrophic velocity-update shader.
- `versions/` is reserved for standalone HTML prototypes. The requested source prototypes are not currently present in this workspace:
  - `vessela_and_behavior_v1.html`
  - `pragmatist_3d_engine_11.html`
  - `spin_dynamics_lab_v1_2.html`

## Current Files

- `specs/city_architectural_blueprint.txt`
- `specs/unified_app_architecture.txt`
- `data/physics_constants.jsn.txt`
- `data/vessel_and_media.jsn.txt`
- `data/traces_and_camera.jsn.txt`
- `shaders/mass_field_ekman_baroclinic.frag`
