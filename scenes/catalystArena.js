import * as THREE from 'three';

export function createCatalystArena(scene) {
  scene.add(new THREE.HemisphereLight(0xb7dce5, 0x202c31, 1.45));
  const sun = new THREE.DirectionalLight(0xc3e6ee, 1.4);
  sun.position.set(-8, 12, 8); scene.add(sun);
  const stone = new THREE.MeshStandardMaterial({ color: 0x5b625f, roughness: 0.92 });
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(34, 30), new THREE.MeshStandardMaterial({ color: 0x303a3d, roughness: 0.36, metalness: 0.22 }));
  floor.rotation.x = -Math.PI / 2;
  scene.add(floor);
  const staff = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.07, 1.35, 8), new THREE.MeshStandardMaterial({ color: 0x9b6b3f, roughness: 0.7 }));
  staff.position.set(0, 0.72, 8);
  scene.add(staff);
  const staffTip = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 8), new THREE.MeshBasicMaterial({ color: 0x38bdf8 }));
  staffTip.position.set(0, 1.4, 8);
  scene.add(staffTip);
  const obstacles = [];
  for (const [id, x, z] of [['pillar-west', -4.2, -1.5], ['pillar-east', 4.2, 1.8]]) {
    const radius = 1.05;
    const mesh = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius * 1.08, 5.2, 18), stone);
    mesh.position.set(x, 2.6, z);
    scene.add(mesh);
    obstacles.push({ id, type: 'cylinder', x, z, radius, height: 5.2 });
  }
  for (const wall of [
    { id: 'wall-north', x: 0, z: -7.2, w: 13.5, d: 0.7 },
    { id: 'wall-left', x: -9.2, z: 0, w: 0.7, d: 14 }
  ]) {
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(wall.w, 3.8, wall.d), stone);
    mesh.position.set(wall.x, 1.9, wall.z);
    scene.add(mesh);
    obstacles.push({ id: wall.id, type: 'wall', minX: wall.x - wall.w / 2, maxX: wall.x + wall.w / 2, minZ: wall.z - wall.d / 2, maxZ: wall.z + wall.d / 2, height: 3.8 });
  }
  return { obstacles, staff, staffTip };
}
