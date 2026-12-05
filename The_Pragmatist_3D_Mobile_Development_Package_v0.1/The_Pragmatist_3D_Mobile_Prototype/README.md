# THE PRAGMATIST 3D — Mobile Prototype + Development Package

**Build:** Vertical Slice 0.1  
**Engine:** Godot 4.3+  
**Target:** Android first; desktop editor/testing supported  
**Coordinate standard:** 1 Godot unit = 1 metre

## What is included

- A procedural 3D combat arena with raised sniper balcony, cover, walls, and pillars.
- Third-person player capsule using the uploaded protagonist baseline: 1.80 m × 0.36 m, 75 kg.
- Movement targets: 5.2 m/s walk, 8.6 m/s sprint, 0→8.6 m/s in 0.28 s, 42 m/s² deceleration.
- Jump launch velocity 11.1 m/s with 1.5g falling acceleration.
- Wind-Step dash: 25 m/s for 0.24 s, 0.35 s invulnerability, 0.90 s cooldown.
- Three prototype weapons and their source values.
- Seven-entry spin/polarity matrix from the physics specification (0-Spin plus six rotational configurations).
- Mana expenditure, combo timer, chain scaling, hit reactions, enemy health, and touch controls.
- Desktop keyboard fallback for testing.

## Run it

1. Install **Godot 4.3 or newer** from https://godotengine.org/download/.
2. Extract this folder.
3. Open Godot Project Manager → **Import** → select `project.godot`.
4. Open the project and press **F6** or **F5**.
5. On a touch device, use the left virtual joystick and the on-screen action buttons.

## Controls

| Action | Touch | Keyboard |
|---|---|---|
| Move | Left virtual joystick | WASD / arrows |
| Sprint | Hold Shift (desktop fallback) | Shift |
| Jump | JUMP button | Space |
| Dash | DASH button | E |
| Staff / selected weapon | STAFF button | J |
| Wind cast | WIND button | K |
| Ember cast | EMBER button | L |
| Cycle spin | SPIN button | Q |
| Cycle weapon | WEAPON button | 1 / 2 / 3 |

## Android export

1. In Godot, install the Android export templates from **Editor → Manage Export Templates**.
2. Install Android Studio / Android SDK and configure paths in **Editor Settings → Export → Android**.
3. Create an Android export preset in **Project → Export**.
4. Set package identifier, version, orientation, and permissions as needed.
5. Export an APK for local testing or an AAB for Play Console submission.

The project is an editable Godot source project, not a signed APK. A signed Android package requires your Android SDK, signing key, package identity, and a device/build test.

## Source-grounded mechanics currently implemented

- Protagonist: 1.80 m capsule, 75 kg; walk/sprint 5.2 / 8.6 m/s; 0→8.6 m/s in 0.28 s; deceleration 42 m/s²; dash 25 m/s horizontal for 0.24 s, 0.35 s i-frames, 0.90 s cooldown.
- Jump: 11.1 m/s launch, 1.5g falling acceleration (the source table gives a 2.50 m peak / 0.45 s notation; validate feel in-engine).
- Staff: 2.4 kg; 2.2 m sweep; 1,350 N blunt / 2,200 N counter; 54 N·s.
- Mace: 1.9 kg; 1.6 m arc; 2,150 N; 82 N·s.
- Throwing knives: 0.18 kg each; 19 m linear range; 32 m/s; 380 N; 5.8 N·s.
- 8.0 s combo window; damage multipliers 1.12×, 1.20×, 1.36×, 1.60×, 1.92×, 2.25×, 2.55×; force scales 1.15×, 1.15×, 1.15×, 1.50×, 1.80×, 2.10×, 2.50×.
- Spin polarity data: neutral 0; CC -18 rad/s / 14.5 m/s / -126 Pa; CCW +18 / 14.5 / +126; stacked CC -32 / 26 / -407; counter-shear +28/-28 / 31 / -580; double outward +30 / 24 / +347; asymmetric -26/+18 / 22 / ±240 Pa.

## Important implementation status

This is the first playable vertical slice, not the complete 60-month campaign. The current arena uses primitive procedural art so the mechanics can be tested before commissioning/creating final characters, animation, sound, environment art, and UI assets.

The physics document contains several very high forces, temperatures, and pressures as **game-model parameters**. This prototype treats those as gameplay tuning values and does not model real-world chemical or explosive construction. Some source specifications need explicit design decisions before full implementation (for example, how to normalize forces into engine impulses for actors of different masses, and how to represent the 6-factor spin controls versus the 6-spin polarity states).
