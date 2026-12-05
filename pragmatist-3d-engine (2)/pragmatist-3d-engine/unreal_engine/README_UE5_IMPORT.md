# Unreal Engine 5 (UE 5.4+) Upscale & Integration Guide

This repository is structured for direct import into **Unreal Engine 5** (1.0 engine unit in this repo = **1.0 meter = 100.0 Unreal Units / cm**).

## 1. Importing DataTables (Zero Manual Entry)
1. Open your UE5 Content Browser and navigate to `/Game/Pragmatist/Data/`.
2. Drag and drop the generated CSVs from `unreal_engine/`:
   - `DT_EntitiesKinematics.csv` (Capsule heights/radii scaled to cm, walk/sprint speeds in cm/s, jump/dash forces).
   - `DT_SpinPolarities.csv` (Angular velocities in rad/s, tangential speeds, pressure differentials in Pa, and linear RGB colors).
   - `DT_WeaponsCatalysts.csv` (All 0-MP weapons, base catalysts C1–C9, and amplified combos AC1–AC9).
3. Select the matching `FTableRowBase` struct when prompted by UE5.

## 2. Volumetric Fluid & Blackbody Material Setup
- **Material Parameter Collection (`MPC_PragmatistCore`)**:
  - `TempK` (Scalar, default `1920.0`)
  - `Phi` (Scalar, default `1.0`)
  - `DeltaP_Pa` (Scalar, default `-580.0`)
  - `KarmanFreqHz` (Scalar, default `18.0`)
- **Custom HLSL Node**: Paste `unreal_engine/M_BlackbodyStoich_HLSL.hlsl` into a **Translucent / Additive Volumetric Material** (or Niagara Ribbon/Sprite Material) for Lumen-lit path-traced HDR emissives.

## 3. Niagara Fluid & Acoustic Rules
- **Voxel Grid**: Set Niagara Grid3D resolution cell size to **150.0 cm** (`1.5m × 1.5m × 1.5m`) with a `0.1s` fixed physics tick.
- **Buoyancy**: Heavy poison (`density > 1.25 kg/m³`) sinks at `-180.0 cm/s` down to the `-360.0 cm` (`-3.6m`) basement node; hot plumes (`tempK > 340 K`) rise to `+4000.0 cm` (`+40m`).
- **Acoustic Caps**: Enforce `108 dB` in basement volumes, `118 dB` in corridors, and `135 dB` in the open courtyard.
