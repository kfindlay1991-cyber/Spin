# The Pragmatist 3D · Test Pilot

**Classification:** Standalone Cinema Experiment & Physical Laws Reference  
**Scale:** 1 unit = 1 meter (1:1 metric space)  
**Status:** Design reference; this document does not claim the mechanics below are implemented in a runtime simulator.

## 1. Test Pilot Overview

The test pilot is the experimental subject for framing human displacement across multi-scale environments, from tight arena floors and sunken basins to inner landmarks at 150–185 m and an outer ridge ring at 300–400 m.

The cinematic focus is how a person's body, center of mass, posture, and trajectory respond when environmental forces push, pull, lift, twist, or carry them. Capture and review should support 360° camera orbit, first-person model POV, and WebM video or PNG snapshots.

The simulation subject is a fictional, non-player test model. Visual effects alone are not evidence of physical temperature, pressure, force, or injury.

## 2. Units and Model Contract

| Quantity | Unit |
| --- | --- |
| Position and distance | m |
| Time | s |
| Mass | kg |
| Force | N |
| Linear velocity | m/s |
| Acceleration | m/s² |
| Density | kg/m³ |
| Pressure | Pa |
| Angular velocity | rad/s |
| Torque | N·m |
| Impulse | N·s |

Use a 1:1 metric world scale. Keep the person's state (position, orientation, linear and angular velocity, posture, and center-of-mass offset) authoritative outside the renderer. Camera movement, HUD styling, color, and particles must not directly determine physical state.

Forces and accelerations must be computed from named parameters with units. Environmental fields and model coefficients not specified in repository configuration remain `TBD`; do not silently invent canonical values.

## 3. Physical Laws

### A. Gravitational and Buoyant Forces

**Gravitational weight:**

$$
\mathbf{F}_g = m\mathbf{g}
$$

Gravity accelerates the person toward the local ground or basin floor. It sets the baseline fall acceleration and contributes to impact momentum. The applicable gravity vector and local floor height are environment inputs.

**Buoyancy and immersion lift:**

$$
\mathbf{F}_b = \rho_{\mathrm{fluid}} V_{\mathrm{submerged}}\mathbf{g}
$$

Buoyancy opposes weight as the model wades, sinks, or floats in water or another explicitly configured fluid. Mist and air should not be treated as dense fluids unless their configured density and displaced volume justify a meaningful buoyant force.

**Thermal buoyancy and convection:** Warm or hot air/fluid rises relative to cooler surrounding material; denser cold or cryogenic fluid tends to sink. The resulting vertical force must use configured density/temperature fields and a documented approximation. Exact coefficients and limits are `TBD` until supplied by the environment model.

### B. Aerodynamic and Hydrodynamic Drag / Wind Loads

**Relative-flow drag:**

$$
\mathbf{F}_d = \frac{1}{2}\rho\lVert\mathbf{v}_{\mathrm{rel}}\rVert^2 C_d A\,\hat{\mathbf{v}}_{\mathrm{rel}}
$$

Here $\rho$ is the local medium density, $\mathbf{v}_{\mathrm{rel}}$ is the model velocity relative to the surrounding flow, $C_d$ is a dimensionless drag coefficient, and $A$ is projected area. The force on the model acts opposite the relative-flow direction; the displayed expression gives the magnitude and direction convention before applying that opposite sign. Coefficients and pose-dependent projected area require explicit model data.

**Wind stress and boundary-layer shear:** Surface friction transfers horizontal momentum from wind/current to the person. Its effect should vary with height, exposure, shelter, and distance into recessed terrain. Wind-stress inputs and the vertical profile are environment parameters, not visual effects.

**Coandă wall-hug and boundary attachment:** A configured high-speed flow may attach along a wall, cliff, or structural face. The simplified model may curve nearby trajectories along the face and apply a pressure-gradient attraction. Attachment distance, flow speed, and force strength are empirical parameters and remain `TBD` until calibrated.

**Turbulence and gust dispersion:** Time-varying, multi-axis eddies perturb velocity around the mean flow. A deterministic seed should make a given initial state and gust schedule reproducible. Gust amplitudes, correlation time, and spatial scale require configuration.

### C. Rotating-Frame and Geophysical Fluid Dynamics

**Coriolis deflection:**

$$
\mathbf{a}_c = -2\boldsymbol{\Omega}\times\mathbf{v}
$$

The rotation vector $\boldsymbol{\Omega}$, hemisphere, and coordinate convention must be explicit. Under the conventional local horizontal coordinates, motion deflects right in the Northern Hemisphere ($+f$) and left in the Southern Hemisphere ($-f$).

**Ekman spiral and transport:** Friction through a rotating boundary layer turns flow with depth. Net surface transport is approximately 90° to the right of wind for $+f$ and to the left for $-f$. This depth-dependent current may carry the test pilot laterally. The spiral profile and boundary depth are model inputs.

**Bottom Ekman layer:** Near-floor friction slows the current and turns it across depth contours (isobaths), toward lower pressure under the selected sign convention. Floor roughness, layer thickness, and pressure field are parameters.

**Ekman pumping and suction:** Spatial convergence or divergence of Ekman transport driven by wind-stress curl produces downwelling (pumping) or upwelling (suction), contributing to vertical drift. The stress-curl field and vertical response coefficient are `TBD` unless supplied by configuration.

**Geostrophic flow and planetary boundary layer:** In the free interior, geostrophic flow follows pressure/height contours. Ground friction in the atmospheric planetary boundary layer (PBL) turns wind inward toward low pressure. Pressure, Coriolis parameter, and friction must share a consistent coordinate/sign convention.

**Sverdrup balance and ocean gyres:** Wind-stress curl interacting with the meridional change in planetary vorticity ($\beta$-effect) shapes large-scale gyre circulation and western intensification. This is a large-scale environmental flow, not a local force to fabricate independently for each character tick. Latitude, $\beta$, basin geometry, and stress curl are required inputs.

**Thermal wind:** Horizontal temperature and density gradients in a rotating fluid produce vertical velocity shear. Temperature/density fields, vertical reference level, and the geostrophic approximation must be identified when this effect is enabled.

### D. Rotational, Slosh, and Impulse Mechanics

**Independent axial spin and coupling:** Each active axis owns its orientation, angular velocity $\omega$, torque $\tau$, inertia $I$, and friction. Coexisting axes may create swirling flow, beats, and precession without forced phase locking. Coupling strength and any interaction equation must be named and testable.

**Magnus effect:** Spin interacting with cross-flow produces lift/deflection perpendicular to the spin axis and relative velocity. The force coefficient and effective spin/flow inputs are model parameters; visual spin alone must not imply a force.

**Slosh and center-of-mass shift:** Liquid in a carried vessel or flooded space can shift center of mass and center of pressure, changing balance and roll stability. Liquid mass, fill fraction, container geometry, and slosh response are required inputs. If these are absent, represent the effect as disabled or explicitly artistic.

**Rigid-body contact, impulse, and clamping:** Floor, basin wall, terrace, and obstacle contacts must resolve penetration and normal/tangential velocity using collision geometry and a documented restitution/friction rule. Resolve initial overlap, then apply contact impulses; clamp against configured arena bounds. No object may pass through a solid collider, including at the largest supported simulation step.

## 4. Environment Scale and Camera

The test space should support:

- Arena floors and sunken basins with explicit floor elevation and boundary geometry.
- Inner landmarks between 150 m and 185 m.
- An outer ridge ring between 300 m and 400 m.
- A 360° orbit camera and a first-person POV mounted to the active model's local frame.
- POV orientation derived from the model's forward/orientation state, including pitch, yaw, and roll; optional reticle is presentation only.
- WebM recording when supported and PNG snapshot fallback. Recording must not alter simulation state or physics timing.

All coordinates use meters. Scene scale, camera clipping planes, and level collision bounds must be large enough for the outer ridge ring without changing the 1:1 world scale.

## 5. Cinema Experiment and Observable Data

Record enough data to explain a displacement, not just show it:

- Simulation time and environment/zone identifier.
- Position, orientation, linear velocity, angular velocity, and center-of-mass offset.
- Gravity, buoyancy, drag, wind/current, and other enabled force contributions.
- Contact events, impulse, collision normal, and post-contact velocity.
- Active flow/rotation models and their configuration identifiers.
- Camera mode and recording timestamps, separate from physical state.

Review clips in orbit and model POV. A camera cut, HUD toggle, color change, or particle effect must not change the recorded physical trajectory.

## 6. Validation Plan

1. **Gravity and contact:** Start above a known flat floor; verify downward acceleration and stop/bounce response at contact. Test the arena bounds and basin floor separately.
2. **Buoyancy:** Compare the same submerged volume in two configured densities; confirm buoyant force scales with density and submerged volume.
3. **Drag and wind:** Reverse relative-flow direction and verify drag reverses. Double relative speed and check that drag magnitude follows the configured quadratic law, within integration tolerance.
4. **Coriolis and Ekman sign:** Test both hemispheres and both travel directions. Verify the turn reverses with the sign of $f$ and the selected coordinate convention.
5. **Gust reproducibility:** Repeat the same seeded environment and input; position/velocity traces should match within the chosen deterministic tolerance.
6. **Rotational and slosh response:** Change one axis or liquid state at a time; verify independent axes remain independent unless configured coupling is active.
7. **Rigid-body no-pass-through:** Test high-speed impacts against floors, walls, terraces, and another body at the maximum timestep. Confirm separation, bounded position, and no collider crossing.
8. **Camera and capture invariance:** Record the same run in orbit and POV. Physical telemetry must match even when camera mode, HUD layout, or capture format differs.

Numerical tolerances, coefficients, fluid parameters, and integration timestep are not specified by this reference and must be supplied by the owning configuration or implementation before claiming quantitative validation.
