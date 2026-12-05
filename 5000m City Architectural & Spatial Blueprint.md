# 5,000m Stratified Abyss-Tower — Unified Architectural & Continuum Physics Specification

**Aesthetic & Structural Synthesis:** *Tower of God* (monumental self-contained civic floors, Shinsu-like dense atmospheric pressure strata, vertical light-wells, and impossible suspended spans) blended with *Made in the Abyss* (ecological and thermodynamic inversion as you descend deeper, stratified cloud decks, heavy sunken mists, and distinct biome-specific architectural ruins).

---

## 1. Global World & Vertical Stratification Architecture

* **Horizontal Footprint:** `5,000m × 5,000m` (`X: -2500m .. +2500m`, `Z: -2500m .. +2500m`)
* **Floating Origin / Chunking:** `100m` floating-origin rebase threshold | `50m × 50m` spatial chunks
* **Vertical Elevation Stack (`Y: -335m` to `+90m`, expandable to `±2,500m`):**
  Each stratum has a distinct **Atmospheric Phase**, **Cloud/Vapor Deck**, and **Architectural Era**, connected via vertical light-wells, vent shafts, and cascading water columns so vapors, swirls, and shear layers stack continuously without discontinuity across boundaries:

| Stratum | Depth Band (`Y`) | Biome & Era | Dominant Vapor / Cloud Deck |
| :--- | :--- | :--- | :--- |
| **L1 — Zenith Crown** | `+45m .. +90m` | Roman Monumental Civic Plaza | Crisp laminar mist, pressurized hydraulic spray (`350 kPa`) |
| **L2 — Mid-Tower Metro** | `-5m .. +45m` | Hybrid Modern (Dallas / NYC / Atlanta / Bay) | Venturi canyon wind-shear & salt-spray marine layer |
| **L3 — Great Fault Plain** | `-60m .. -5m` | Sub-Surface Savanna & Geothermal Caldera | Cumulus inversion cloud ceiling (`-8m`) & `420 K` rising thermal plumes |
| **L4 — Northern Bastion** | `-125m .. -60m` | Oslo Granite Fortress | Freezing katabatic fog & heavy sinking cryo-mist |
| **L5 — Aegean Wind-Terraces** | `-195m .. -125m` | Mykonos Windmills & `32°` Slanted Alleys | High-vorticity helical dust & sea-vapor swirls |
| **L6 — Sunken Lagoon** | `-265m .. -195m` | Venetian Canals & Rialto Span | Dense low-lying canal fog & humid capillary vapor |
| **L7 — Sacred Vaults** | `-300m .. -265m` | Hagia Sophia & Bastille Parish | Incense/ionized dome thermals & stagnant acoustic air |
| **L8 — Abyssal Cistern** | `-335m .. -300m` | Istanbul Basilica Cistern | High-pressure saturated brine vapor (`1.45 kg/m³` gas density) |

---

## 2. Unified Continuum Fluid, Gas & Boundary Interaction Laws

To ensure vapors, clouds, swirls, and physical objects interact consistently across every depth boundary without arbitrary per-zone hacks, all 8 levels are governed by a single set of coupled continuous equations parameterized by elevation $y$:

### 2.1 Vertical Thermodynamic & Barometric Profile
* **Hydrostatic & Barometric Pressure $P(y)$:**
  $$P(y) = P_{\text{ref}} \exp\left(-\frac{g \cdot M_{\text{mix}}(y) \cdot (y - y_{\text{ref}})}{R \cdot T(y)}\right) + \rho_{\text{fluid}} g h_{\text{sub}}$$
  * *Effect:* Air/Shinsu pressure increases monotonically with depth, compressing trapped gas in hollow objects via Boyle's Law ($P_1 V_1 = P_2 V_2$) and raising boiling thresholds in deeper strata.
* **Stratified Temperature $T(y)$ & Inversion Layers:**
  * Follows environmental lapse rate $\Gamma = -0.0065\text{ K/m}$ in open tiers, punctuated by **thermal inversion decks** at stratum transitions (`+45m`, `-5m`, `-60m`, `-265m`) that trap horizontal cloud sheets and vapor swirls at exact elevations.
* **Gas / Vapor Mixture Density $\rho_{\text{gas}}(y, T, q_v)$:**
  $$\rho_{\text{gas}} = \frac{P(y)}{R_d T(y)} \left(1 - 0.378 \frac{e_v(y)}{P(y)}\right) + \rho_{\text{aerosol}}(y)$$
  * *Effect:* Ranges from `1.18 kg/m³` at L1 (`+90m`) up to `1.58 kg/m³` in L8 (`-335m`), amplifying aerodynamic drag, Magnus lift, and buoyancy as objects descend deeper into the Abyss.

### 2.2 Vapor Saturation, Cloud Stacking & Condensation
* **Saturation Vapor Pressure $e_s(T)$ (Magnus-Tetens Formulation):**
  $$e_s(T) = 610.94 \exp\left(\frac{17.625 (T - 273.15)}{T - 30.11}\right)$$
* **Relative Humidity $RH(y)$ & Cloud Condensation Rate $\dot{m}_{\text{cond}}$:**
  * Wherever $e_v(y) > e_s(T(y))$ (such as cold L4 air meeting warm L3 geothermal plumes at `-60m`, or L1 Trevi spray meeting L2 Venturi drafts at `+45m`), excess vapor condenses into visible **stratified cloud decks** with liquid water content $LWC \in [0, 1]$, increasing local fluid viscosity $\eta$ and optical scattering.

### 2.3 Shear Stress, Boundary Friction & Wall Coupling
* **Dynamic Viscosity $\eta(T)$ & Kinematic Viscosity $\nu = \eta / \rho_{\text{gas}}$:**
  * Governs Reynolds number $Re = \frac{\|\mathbf{u}_{\text{rel}}\| L}{\nu}$ for every object and vapor filament.
* **Inter-Stratum Wind Shear Tensor $\tau_{ij}$:**
  $$\tau_{xy} = \eta \frac{\partial u_x}{\partial y}, \quad \tau_{zy} = \eta \frac{\partial u_z}{\partial y}$$
  * *Effect:* Horizontal crosswinds at L2 (`18 m/s` NYC wind tunnels) shearing over stagnant L3/L4 pit air generate **Kelvin-Helmholtz billow swirls** along the `-5m` and `-60m` interfaces.
* **Surface Boundary Friction $\mu_s, \mu_k$ & Coandă Wall Attachment:**
  * **Travertine / Limestone (L1, L7):** $\mu_s = 0.62, \mu_k = 0.48$
  * **Brushed Steel / Glass (L2):** $\mu_s = 0.28, \mu_k = 0.19$
  * **Wet Granite / Slanted Columns (L4, L5, L6):** $\mu_s = 0.41, \mu_k = 0.31$ (triggers sliding/rolling past $32^\circ$ angle of repose)
  * **Coandă Jet Attachment:** Tangential airflow within $2.5\text{m}$ of curved domes (Pantheon, Hagia Sophia) or canyon walls induces a pressure-deficit suction force $\mathbf{F}_{\text{Coandă}} \propto \rho_{\text{gas}} \|\mathbf{u}\|^2 / R_{\text{curve}}$ that wraps vapor streams around stone surfaces.

---

## 3. Compact 8-Axis Master Rotational Basis (Replacing 15 Axes)

Instead of 15 redundant axes, **8 orthogonal & helical basis axes (`A1–A8`)** span the full 3D rotational, orbital, precessional, and vortex-stacking degrees of freedom across all 8 depth strata. Each axis carries `{ pitch, yaw, torque, inertia, friction, omega, phase }`:

1. **`A1` — Primary Vertical Vortex Column (Yaw Spin $\Omega_z$):** Drives tower-wide cyclonic rotation and Coriolis deflection across the `5,000m` vertical shaft.
2. **`A2` — East-West Shear Roll Axis (Pitch $\Omega_x$):** Couples horizontal crosswinds (`L1–L3`) into vertical overturning eddies and cloud-deck billows.
3. **`A3` — North-South Baroclinic Roll Axis (Roll $\Omega_y$):** Tilts thermal fronts where cold descending cryo-mists (`L4`) collide with rising geothermal plumes (`L3`).
4. **`A4` — Gyroscopic Nutation & Precession Cone (`+42° / -45°`):** Governs rigid-body spin stabilization, precession wobble, and Magnus curve deflection on thrown spears and spheres.
5. **`A5` — Helical Updraft / Downdraft Spiral (`-36° / +130°`):** Stacks rising thermal spirals in stairwells/domes (`Hagia Sophia`, `Pantheon`) and sinking katabatic spirals in `Oslo Fortress`.
6. **`A6` — Boundary-Layer Coandă Curl (`+24° / -120°`):** Wraps vapor streams and lightweight vessels around curved architecture (`Colosseum`, `Dallas Stadium`, `Mykonos Windmills`).
7. **`A7` — Internal Free-Surface Slosh & Repose Tilt (`-60° / +35°`):** Couples liquid sloshing pendulums (`water` fill) and $32^\circ$ granular earth mass-shifts (`earth` fill) into body roll torque.
8. **`A8` — Tether & Orbital Lorentz Torquer (`+55° / +155°`):** Governs yo-yo tether pendulum swings, taut/slack radial snap-backs, and $E \times B$ plasma/field orbital confinement.

---

## 4. Complete Architectural & Landmark Registry (Levels 1–8)

### Level 1 — Roman Civic Center (`Y: +45m .. +90m`)
1. **Trevi Fountain (`Trevi_Fountain`):** Pos `[0, 45, 0]` | `49.15m W × 20.00m D × 26.30m H` | Mass `~18,500 t` | `1,179 m³` basin (`1.20m` depth), `350 kPa` jets, `8.20m / 11.50m / 8.20m` arch spans.
2. **Arch of Constantine (`Triumphal_Arch`):** Pos `[-85, 45, 55]` | `25.90m W × 7.40m D × 21.00m H` | Mass `~6,200 t` | Main span `11.50m H × 6.50m W`, side spans `7.40m H × 3.36m W`, `24°` marble ramps.
3. **Roman Metro Station (`Roman_Metro_Station`):** Pos `[140, 45, -60]` | `80.00m W × 35.00m D × 9.20m H` | Mass `~24,000 t` | 24 barrel-vault ribs, `+1.10m` platforms, `32°` stairs, 12 × `2.0m` exhaust shafts to L2.
4. **The Pantheon (`Pantheon_Rotunda`):** Pos `[-160, 45, -40]` | `43.30m W × 43.30m D × 43.30m H` | Mass `4,535 t` (dome) / `~38,000 t` (total) | `43.30m` coffered hemisphere (5 × 28 coffers), `6.20m` thick drum, `8.20m` open oculus (`88.3m` apex).
5. **The Colosseum (`Colosseum_Arena`):** Pos `[190, 45, 120]` | `189.0m W × 156.0m D × 48.00m H` | Mass `~300,000 t` | `87.0m × 55.0m` arena, 3 tiers × 80 arches (`4.20m W × 7.05m H`).
6. **Aqua Claudia Aqueduct (`Aqueduct_Arcade`):** Pos `[-20, 45, -110]` | `120.0m W × 2.40m D × 30.00m H` | Mass `~14,400 t` | `6.00m` arch spans, `2.40m` piers, `1.20m × 0.80m` water channel (`1:4800` gradient).

### Level 2 — Modern Hybrid Metro (`Y: -5m .. +45m`)
7. **Dallas Cowboys / AT&T Stadium (`Dallas_Cowboys_Stadium`):** Pos `[-240, -5, 190]` | `275.0m W × 240.0m D × 49.0m H` | Mass `14,100 t` (roof steel) / `~145,000 t` (total) | Twin `275m` clear-span steel box-truss arches, `600 t` center-hung HD board, `3.8s` dome reverb.
8. **Empire State / NYC Skyline Core (`Skyline_Core`):** Pos `[90, -5, 210]` | `129.0m W × 57.0m D × 49.0m H` | Mass `~68,000 t` (tiered module; `331,122 t` full tower) | 5-tier Art Deco limestone/steel setbacks, `18 m/s` Venturi wind tunnels.
9. **Atlanta Spaghetti Junction Viaducts (`Atlanta_Overpass`):** Pos `[-40, -5, -140]` | `320.0m W × 65.0m D × 28.0m H` | Mass `~52,000 t` | 5-level stacked flyover decks (`+8m..+23m`), `24m` box-girder spans, `6%` superelevation.
10. **Bay Port & Golden Gate Suspension Span (`Bay_Port_Bridge`):** Pos `[380, -5, -150]` | `420.0m W × 27.4m D × 48.0m H` | Mass `~88,000 t` (span module; `887,000 t` full bridge) | `0.92m` Ø main cables, `+14m` stiffening truss deck over `1025 kg/m³` salt water (`1.4m` waves).

### Level 3 — Great Fault Savanna & Geothermal (`Y: -60m .. -5m`)
11. **Open Savanna Plain (`Open_Savanna_Plain`):** Pos `[0, -60, 0]` | `2,500m W × 2,500m D × 14.0m H` | Basalt & loess rolling hills (`14m` amplitude), `12 m/s` crosswinds.
12. **Geothermal Vents (`Geothermal_Vents`):** Pos `[-90, -60, -90]` | `45.0m W × 45.0m D × 18.0m H` | Mass `~9,400 t` | 7 sintered silica chimneys, `420 K` plume driving `22 m/s` upward convective draft.

### Levels 4–8 — Deep Abyss Heritage Stack (`Y: -335m .. -60m`)
13. **Level 4 — Akershus Fortress, Oslo (`Oslo_Fortress`):** Pos `[-140, -125, 90]` | `140.0m W × 110.0m D × 34.0m H` | Mass `~112,000 t` | `4.5m` thick `12°` battered granite walls, octagonal spire, vaulted casemates.
14. **Level 5 — Mykonos Windmills & Alleys (`Mykonos_Alleys`):** Pos `[110, -195, -80]` | `160.0m W × 120.0m D × 22.0m H` | Mass `~46,000 t` | 5 cylindrical stone windmills (`6.4m Ø`), labyrinth alleys, stairless `32°` slanted columns.
15. **Level 6 — Rialto Bridge & Grand Canal, Venice (`Venice_Canals`):** Pos `[0, -265, 60]` | `180.0m W × 48.0m D × 14.5m H` | Mass `~28,000 t` | `28.8m` single-span stone arch (`7.32m` water clearance), `22.9m` porticoed deck, `3.5m` deep saltwater canal.
16. **Level 7A — Hagia Sophia, Istanbul (`Hagia_Sophia`):** Pos `[-75, -300, -40]` | `82.0m W × 73.0m D × 55.6m H` | Mass `~165,000 t` | `31.8m` shallow dome on 40 ribs & 4 spherical pendentives, twin `31.8m` semi-domes, 40 monolithic columns, `10.5s` cathedral reverb.
17. **Level 7B — Church of Saint-Paul-Saint-Louis, Bastille (`Bastille_Church`):** Pos `[85, -300, -45]` | `62.0m W × 34.0m D × 57.0m H` | Mass `~42,000 t` | 3-tier French Baroque facade (`32m`), `41.5m` nave, `13.5m` octagonal crossing dome & lantern (`57m`), `5.4s` reverb.
18. **Level 8 — Basilica Cistern, Istanbul (`Basilica_Cistern`):** Pos `[0, -335, 0]` | `138.0m W × 64.6m D × 9.0m H` | Mass `~78,000 t` | `336` marble columns (`9.0m H`, `4.8m` grid), brick groin vaults, Medusa plinths, `80,000 m³` reservoir (`2.2m` standing water).