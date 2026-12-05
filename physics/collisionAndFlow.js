export const FLOW_MODEL = Object.freeze({
  approximationLevel: 3,
  description: 'Tuned visual stream deflection around courtyard obstacles.',
  units: 'meters',
  constraints: 'Static cylinders and axis-aligned walls; not a fluid solver.'
});

const normalize = (vector) => {
  const length = Math.hypot(vector.x, vector.y, vector.z) || 1;
  return { x: vector.x / length, y: vector.y / length, z: vector.z / length };
};

function collisionNormal(point, obstacle, padding) {
  if (obstacle.type === 'wall') {
    if (point.y > obstacle.height) return null;
    const minX = obstacle.minX - padding;
    const maxX = obstacle.maxX + padding;
    const minZ = obstacle.minZ - padding;
    const maxZ = obstacle.maxZ + padding;
    if (point.x < minX || point.x > maxX || point.z < minZ || point.z > maxZ) return null;
    const faces = [
      { distance: Math.abs(point.x - minX), normal: { x: -1, y: 0, z: 0 } },
      { distance: Math.abs(maxX - point.x), normal: { x: 1, y: 0, z: 0 } },
      { distance: Math.abs(point.z - minZ), normal: { x: 0, y: 0, z: -1 } },
      { distance: Math.abs(maxZ - point.z), normal: { x: 0, y: 0, z: 1 } }
    ];
    return faces.sort((a, b) => a.distance - b.distance)[0].normal;
  }

  if (point.y > (obstacle.height ?? Infinity)) return null;
  const dx = point.x - obstacle.x;
  const dz = point.z - obstacle.z;
  const distance = Math.hypot(dx, dz);
  const radius = (obstacle.radius ?? 0) + padding;
  return distance < radius
    ? normalize({ x: dx || 0.001, y: 0, z: dz || 0.001 })
    : null;
}

export function traceFlowPath({
  origin,
  direction,
  obstacles = [],
  distance = 18,
  stepLength = 0.22,
  streamRadius = 0.24
}) {
  if (!origin || !direction || ![origin.x, origin.y, origin.z, direction.x, direction.y, direction.z].every(Number.isFinite)) {
    throw new TypeError('origin and direction must contain finite x, y, and z values.');
  }
  if (!Number.isFinite(distance) || distance <= 0 || !Number.isFinite(stepLength) || stepLength <= 0) {
    throw new RangeError('distance and stepLength must be positive numbers.');
  }

  let velocity = normalize(direction);
  let point = { ...origin };
  const points = [point];
  const deflections = [];
  const count = Math.ceil(distance / stepLength);

  for (let index = 0; index < count; index += 1) {
    let next = {
      x: point.x + velocity.x * stepLength,
      y: point.y + velocity.y * stepLength,
      z: point.z + velocity.z * stepLength
    };
    for (const obstacle of obstacles) {
      const normal = collisionNormal(next, obstacle, streamRadius);
      if (!normal) continue;
      let tangent = { x: -normal.z, y: 0, z: normal.x };
      if (tangent.x * velocity.x + tangent.z * velocity.z < 0) {
        tangent = { x: -tangent.x, y: 0, z: -tangent.z };
      }
      velocity = normalize({
        x: tangent.x * 0.76 + normal.x * 0.64,
        y: velocity.y,
        z: tangent.z * 0.76 + normal.z * 0.64
      });
      next = {
        x: next.x + normal.x * stepLength * 1.5,
        y: next.y,
        z: next.z + normal.z * stepLength * 1.5
      };
      deflections.push({ obstacle: obstacle.id ?? 'obstacle', point: { ...next } });
      break;
    }
    point = next;
    points.push(point);
  }

  return { points, deflections };
}