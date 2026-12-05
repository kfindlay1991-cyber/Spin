# Task Milestones

## Flame Shape-Shifter
- [ ] Design flame particle system.
- [ ] Implement shape morphing (sphere, cone, tendril, shield).
- [ ] Bind transitions to input/spell state.
- [ ] Add visual feedback tied to MP.
- [ ] Optimize for mobile 60 FPS.

## Obstacle/Wall Collision
- [ ] Set up Three.js physics world.
- [ ] Create static obstacle meshes.
- [ ] Detect collisions between flame shapes and walls.
- [ ] Resolve: bounce, slide, or dissipate.
- [ ] Add hit audio/visual cues.

## Level-Based Power Drain
- [ ] Define drain formula: `drain = base * (1 + level*0.1)`.
- [ ] Track player level and MP.
- [ ] Apply drain each tick while flame active.
- [ ] Trigger low-MP warning / auto-extinguish at 0 MP.
- [ ] Test across levels 1–20.
- [ ] Write unit tests for calculations.

## General
- All modules ES modules via CDN (Three.js r158+).
- Keep files ≤200 lines.
- Document APIs in /docs.