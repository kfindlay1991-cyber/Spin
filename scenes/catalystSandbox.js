import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import {
  FlameShapeType,
  createFlameEmitter,
  getAllFlameShapeTypes
} from '../presets/flameShapes.js';
import {
  createPowerState,
  setCharacterLevel,
  castFormalSpell,
  useCatalystMove,
  getPowerPreview
} from '../physics/powerSystem.js';
import { traceFlowPath } from '../physics/collisionAndFlow.js';
import { updateSplineParticles } from '../simulations/catalystParticles.js';
import { createCatalystArena } from './catalystArena.js';
import { setupMovesetRuntime } from './movesetRuntime.js';
import { createCourtyardWeather } from './courtyardWeather.js';
export const FORMAL_SHAPE_COSTS = Object.freeze({
  FIREBALL: 25,
  FIRE_WHIP: 40,
  VENTURI_LANCE: 60,
  VACUUM_DOME: 100
});
export function createArenaState() {
  return {
    shape: FlameShapeType.FIREBALL,
    catalyst: null,
    level: 1,
    power: createPowerState({
      mp: 100,
      inventory: { quartzDust: 20, ironFilings: 20, oilMist: 20, copperDust: 20 }
    })
  };
}
const canvas = document.getElementById('catalyst-canvas'); if (canvas) {
  const host = document.getElementById('catalyst-sandbox');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2)); renderer.outputColorSpace = THREE.SRGBColorSpace;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x111a1e);
  scene.fog = new THREE.Fog(0x111a1e, 17, 36);
  const camera = new THREE.PerspectiveCamera(48, 1, 0.1, 100);
  camera.position.set(0, 10.5, 15);
  camera.lookAt(0, 1.2, 0);
  const controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true;
  controls.enableZoom = true;
  controls.enabled = false;
  controls.minPolarAngle = 0;
  controls.maxPolarAngle = Math.PI;
  controls.minAzimuthAngle = -Infinity;
  controls.maxAzimuthAngle = Infinity;
  controls.target.set(0, 1.2, 0);
  let arenaState = createArenaState(), emitter = null, movesetRuntime = null;
  const arena = createCatalystArena(scene), obstacles = arena.obstacles;
  const courtyard = createCourtyardWeather(scene, arena, () => movesetRuntime?.getSelectedMove());
  let target = new THREE.Vector3(0, 1.4, -10);
  let dragTarget = false;
  let orbitMode = false;
  const modeButton = document.getElementById('aim-orbit-toggle');
  modeButton.addEventListener('click', () => {
    orbitMode = !orbitMode;
    controls.enabled = orbitMode;
    modeButton.classList.toggle('active', orbitMode);
    modeButton.setAttribute('aria-pressed', String(orbitMode));
    modeButton.textContent = `Aim / Orbit: ${orbitMode ? 'Orbit' : 'Aim'}`;
  });
  const raycaster = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  const plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), -1.4);
  const splineLine = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3(0, 1.4, -10)]),
    new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.9 })
  );
  scene.add(splineLine);
  function replaceEmitter() {
    if (emitter) {
      scene.remove(emitter.points);
      scene.remove(emitter.splineLine);
      emitter.geometry.dispose();
      emitter.points.material.dispose();
    }
    emitter = createFlameEmitter(scene, arenaState.shape, {
      pressure: 0.65,
      spin: 0.7,
      oilMist: arenaState.catalyst === 'oilMist'
    });
    movesetRuntime?.apply(emitter);
  }
  replaceEmitter();
  const shapeNames = getAllFlameShapeTypes();
  const shapeControls = document.getElementById('shape-controls');
  shapeNames.forEach((shape) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'hud-button';
    button.textContent = shape.replace(/_/g, ' ');
    button.dataset.shape = shape;
    button.addEventListener('click', () => {
      arenaState.shape = shape;
      replaceEmitter();
      updateButtons();
    });
    shapeControls.append(button);
  });
  const catalystOptions = [null, 'oilMist', 'ironFilings', 'quartzDust'];
  const catalystControls = document.getElementById('catalyst-controls');
  catalystOptions.forEach((catalyst) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'hud-button';
    button.textContent = catalyst ? catalyst.replace(/([A-Z])/g, ' $1') : 'None';
    button.dataset.catalyst = catalyst || '';
    button.addEventListener('click', () => {
      arenaState.catalyst = catalyst;
      replaceEmitter();
      updateButtons();
    });
    catalystControls.append(button);
  });
  function updateButtons() {
    document.querySelectorAll('[data-shape]').forEach((button) => {
      button.classList.toggle('active', button.dataset.shape === arenaState.shape);
    });
    document.querySelectorAll('[data-catalyst]').forEach((button) => {
      button.classList.toggle('active', (button.dataset.catalyst || null) === arenaState.catalyst);
    });
  }
  const levelSlider = document.getElementById('level-slider');
  levelSlider.addEventListener('input', () => {
    arenaState.level = Number(levelSlider.value);
    arenaState.power = setCharacterLevel(arenaState.power, arenaState.level);
    document.getElementById('level-output').value = String(arenaState.level);
  });
  function updateHud() {
    const level = arenaState.level;
    const catalystPreview = arenaState.catalyst
      ? getPowerPreview(arenaState.power, { kind: 'catalyst' })
      : getPowerPreview(arenaState.power, { kind: 'formal', costMp: FORMAL_SHAPE_COSTS[arenaState.shape] });
    document.getElementById('mp-readout').textContent = arenaState.power.mp.toFixed(level >= 16 ? 1 : 0);
    document.getElementById('burnout-readout').textContent = arenaState.power.sternumBurnout.toFixed(1);
    document.getElementById('drain-readout').textContent = catalystPreview.costMp.toFixed(1);
    document.getElementById('mode-readout').textContent = level >= 16 && arenaState.catalyst === 'oilMist'
      ? 'BLUE_FLAME'
      : arenaState.shape;
    movesetRuntime?.updateHud();
  }
  movesetRuntime = setupMovesetRuntime({
    select: document.getElementById('moveset-select'), castButton: document.getElementById('catalyst-cast'), state: arenaState,
    getEmitter: () => emitter, onUpdate: updateHud, onMoveCast: (move) => courtyard.cast(move, target),
    castFallback: () => {
      const result = arenaState.catalyst ? useCatalystMove(arenaState.power, [arenaState.catalyst]) : castFormalSpell(arenaState.power, FORMAL_SHAPE_COSTS[arenaState.shape], { burnoutGain: 5 });
      if (result.ok) arenaState.power = result.state;
      updateHud();
    }
  });
  function updatePointer(event) {
    const rect = canvas.getBoundingClientRect();
    pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hit = raycaster.ray.intersectPlane(plane, new THREE.Vector3());
    if (hit) target.copy(hit);
  }
  canvas.addEventListener('pointerdown', (event) => { if (!orbitMode) { dragTarget = true; canvas.setPointerCapture(event.pointerId); updatePointer(event); } });
  canvas.addEventListener('pointermove', (event) => { if (dragTarget && !orbitMode) updatePointer(event); });
  canvas.addEventListener('pointerup', () => { dragTarget = false; });
  function resize() {
    const rect = host.getBoundingClientRect();
    renderer.setSize(rect.width, rect.height, false);
    camera.aspect = rect.width / rect.height;
    camera.updateProjectionMatrix();
  }
  function updateStream() {
    const origin = { x: 0, y: 1.4, z: 8 };
    const direction = { x: target.x, y: target.y - origin.y, z: target.z - origin.z };
    const trace = traceFlowPath({ origin, direction, obstacles, distance: 22, stepLength: 0.25, streamRadius: 0.32 });
    const points = trace.points.map((point) => new THREE.Vector3(point.x, point.y, point.z));
    splineLine.geometry.dispose();
    splineLine.geometry = new THREE.BufferGeometry().setFromPoints(points.filter((_, index) => index % 4 === 0));
    emitter.points.position.set(origin.x, origin.y, origin.z);
    return trace.points;
  }
  const clock = new THREE.Clock();
  function animate() {
    const dt = Math.min(clock.getDelta(), 0.033);
    const path = updateStream();
    updateSplineParticles(emitter, path, dt, { x: 0, y: 1.4, z: 8 });
    courtyard.update(dt, path, emitter, camera.position); controls.update();
    renderer.render(scene, camera);
    requestAnimationFrame(animate);
  }
  updateButtons();
  updateHud();
  resize();
  window.addEventListener('resize', resize);
  animate();
}
