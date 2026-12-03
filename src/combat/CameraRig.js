import * as THREE from 'three';

export const DEFAULT_CAMERA_MODES = {
  meleeLockOn: {
    offset: [0, 2.2, 5.8],
    fov: 62,
    lerpSpeed: 0.12,
    swayAmplitude: 0.015
  },
  overShoulderAim: {
    offset: [1.15, 1.85, 2.7],
    fov: 46,
    lerpSpeed: 0.22,
    swayAmplitude: 0.004
  },
  arcTrajectory: {
    offset: [1.5, 2.5, 4.4],
    fov: 68,
    lerpSpeed: 0.15,
    swayAmplitude: 0.008
  },
  aerialFlight: {
    offset: [0, 2.1, 7.5],
    fov: 84,
    lerpSpeed: 0.1,
    swayAmplitude: 0.03
  }
};

export class CameraRig {
  constructor(camera, modesConfig = DEFAULT_CAMERA_MODES, initialMode = 'meleeLockOn') {
    this.camera = camera;
    this.modesConfig = modesConfig;
    this.currentMode = modesConfig[initialMode] ? initialMode : 'meleeLockOn';
    this.lockedTarget = null;
    this.isCutsceneActive = false;

    const startCfg = this.getActiveConfig();
    this.currentOffset = new THREE.Vector3(...startCfg.offset);
    this.desiredPosition = new THREE.Vector3();
    this.lookTarget = new THREE.Vector3();
    this._forwardVec = new THREE.Vector3();
    this._targetPos = new THREE.Vector3();
  }

  getActiveConfig() {
    return this.modesConfig[this.currentMode] || DEFAULT_CAMERA_MODES.meleeLockOn;
  }

  setMode(modeName) {
    if (this.modesConfig[modeName]) this.currentMode = modeName;
    return this.currentMode;
  }

  setLockTarget(targetMesh) {
    this.lockedTarget = targetMesh || null;
  }

  setLockTargt(targetMesh) {
    return this.setLockTarget(targetMesh);
  }

  setCutsceneActive(active) {
    this.isCutsceneActive = Boolean(active);
  }

  update(playerMesh, elapsedTime = 0) {
    if (this.isCutsceneActive || !playerMesh || !this.camera) return;

    const cfg = this.getActiveConfig();
    const lerpAlpha = THREE.MathUtils.clamp(cfg.lerpSpeed ?? 0.15, 0.01, 1.0);

    if (typeof cfg.fov === 'number' && Math.abs(this.camera.fov - cfg.fov) > 0.01) {
      this.camera.fov = THREE.MathUtils.lerp(this.camera.fov, cfg.fov, lerpAlpha);
      this.camera.updateProjectionMatrix();
    }

    const targetOffset = new THREE.Vector3(...(cfg.offset || [0, 2.2, 5.8]));
    this.currentOffset.lerp(targetOffset, lerpAlpha);
    const rotatedOffset = this.currentOffset.clone().applyQuaternion(playerMesh.quaternion);
    this.desiredPosition.copy(playerMesh.position).add(rotatedOffset);
    this.camera.position.lerp(this.desiredPosition, lerpAlpha);

    if (this.currentMode === 'meleeLockOn' && this.lockedTarget) {
      this._targetPos.copy(this.lockedTarget.position);
      this.lookTarget.copy(playerMesh.position).add(this._targetPos).multiplyScalar(0.5);
      this.lookTarget.y += 1.4;
    } else {
      this._forwardVec.set(0, 1.5, -12).applyQuaternion(playerMesh.quaternion);
      this.lookTarget.copy(playerMesh.position).add(this._forwardVec);
    }

    this.camera.lookAt(this.lookTarget);
    const swayAmp = cfg.swayAmplitude ?? 0.01;
    this.camera.rotation.z += Math.sin(elapsedTime * 12) * swayAmp;
  }
}
