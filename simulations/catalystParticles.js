export function updateSplineParticles(emitter, path, dt, origin) {
  if (path.length < 2) return;
  const { positions, colors, sizes, velocities, life, maxLife, def, geometry } = emitter;
  const count = def.count;
  const baseColors = emitter.baseColors ||= colors.slice();
  const baseSizes = emitter.baseSizes ||= sizes.slice();
  const isFresh = !emitter.ages;
  const ages = emitter.ages ||= new Float32Array(count).fill(-1);
  if (isFresh) { sizes.fill(0); colors.fill(0); }
  let budget = (emitter.spawnBudget || 0) + Math.max(1, dt * 120);
  let spawned = 0;
  while (budget >= 1 && spawned < count) {
    const index = (emitter.spawnIndex || 0) % count;
    emitter.spawnIndex = index + 1;
    ages[index] = 0;
    life[index] = 0;
    maxLife[index] = 0.7 + Math.random() * 0.6;
    sizes[index] = baseSizes[index] || 0.08;
    emitter.spawnBudget = budget - 1;
    budget -= 1;
    spawned += 1;
  }
  emitter.spawnBudget = budget;

  let pathLength = 0;
  for (let i = 1; i < path.length; i++) {
    pathLength += Math.hypot(path[i].x - path[i - 1].x, path[i].y - path[i - 1].y, path[i].z - path[i - 1].z);
  }
  for (let i = 0; i < count; i++) {
    if (ages[i] < 0) continue;
    ages[i] += dt;
    const speed = emitter.speedMultiplier ?? 1;
    const ratio = ages[i] / maxLife[i] * speed;
    const offset = i * 3;
    if (ratio >= 1) {
      ages[i] = -1;
      sizes[i] = colors[offset] = colors[offset + 1] = colors[offset + 2] = 0;
      continue;
    }
    const scaled = ratio * (path.length - 1);
    const segment = Math.min(Math.floor(scaled), path.length - 2);
    const local = scaled - segment;
    const start = path[segment];
    const end = path[segment + 1];
    const point = { x: start.x + (end.x - start.x) * local, y: start.y + (end.y - start.y) * local, z: start.z + (end.z - start.z) * local };
    const length = Math.hypot(end.x - start.x, end.y - start.y, end.z - start.z) || 1;
    const tangent = { x: (end.x - start.x) / length, y: (end.y - start.y) / length, z: (end.z - start.z) / length };
    const sideLength = Math.hypot(tangent.x, tangent.z) || 1;
    const side = { x: -tangent.z / sideLength, y: 0, z: tangent.x / sideLength };
    const up = { x: tangent.y * side.z, y: tangent.z * side.x - tangent.x * side.z, z: -tangent.y * side.x };
    const phase = ages[i] * 16 + i;
    const swirl = emitter.spiralRadius ?? 0.12;
    const fade = 1 - ratio;
    const cloud = emitter.outwardFlameEmission === false;
    const radius = swirl * (0.2 + ratio * 1.8);
    positions[offset] = cloud ? radius * Math.cos(phase) : point.x - origin.x + swirl * Math.sin(phase) * side.x + swirl * Math.cos(phase) * up.x;
    positions[offset + 1] = cloud ? radius * Math.sin(phase) : point.y - origin.y + swirl * Math.sin(phase) * side.y + swirl * Math.cos(phase) * up.y;
    positions[offset + 2] = cloud ? swirl * Math.sin(phase * 0.5) : point.z - origin.z + swirl * Math.sin(phase) * side.z + swirl * Math.cos(phase) * up.z;
    velocities[offset] = cloud ? -radius * 16 * Math.sin(phase) : tangent.x * pathLength / maxLife[i] * speed + swirl * 16 * (Math.cos(phase) * side.x - Math.sin(phase) * up.x);
    velocities[offset + 1] = cloud ? radius * 16 * Math.cos(phase) : tangent.y * pathLength / maxLife[i] * speed + swirl * 16 * (Math.cos(phase) * side.y - Math.sin(phase) * up.y);
    velocities[offset + 2] = cloud ? swirl * 8 * Math.cos(phase * 0.5) : tangent.z * pathLength / maxLife[i] * speed + swirl * 16 * (Math.cos(phase) * side.z - Math.sin(phase) * up.z);
    life[i] = ages[i];
    sizes[i] = baseSizes[i] * fade;
    colors[offset] = baseColors[offset] * fade;
    colors[offset + 1] = baseColors[offset + 1] * fade;
    colors[offset + 2] = baseColors[offset + 2] * fade;
  }
  for (const name of ['position', 'color', 'size', 'velocity', 'life']) geometry.attributes[name].needsUpdate = true;
}
