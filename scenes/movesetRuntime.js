import * as THREE from 'three';
import { MOVESET_CATALOG, getMovesetMove } from '../presets/movesetCatalog.js';
import { castMovesetMove, getMovesetMovePreview } from '../physics/powerSystem.js';

export function setupMovesetRuntime({ select, castButton, state, getEmitter, onUpdate, castFallback, onMoveCast = () => false }) {
  let selectedMove = null;
  for (const move of MOVESET_CATALOG) {
    const option = document.createElement('option');
    option.value = move.id;
    option.textContent = `${move.tier === 'signature' ? 'Signature' : `Tier ${move.tier}`} | ${move.name} | ${move.damage ?? 'Damage TBD'} | ${move.mp === null ? 'MP TBD' : `${move.mp} MP`}`;
    select.append(option);
  }
  const apply = (emitter) => {
    if (!emitter) return;
    const defaults = emitter.moveDefaults ||= {
      colors: emitter.colors.slice(),
      spiralRadius: emitter.spiralRadius ?? 0.12,
      speedMultiplier: emitter.speedMultiplier ?? 1,
      outwardFlameEmission: true
    };
    if (!selectedMove) {
      emitter.colors.set(defaults.colors);
      emitter.baseColors = defaults.colors.slice();
      emitter.spiralRadius = defaults.spiralRadius;
      emitter.speedMultiplier = defaults.speedMultiplier;
      emitter.outwardFlameEmission = defaults.outwardFlameEmission;
      return;
    }
    const palette = selectedMove.colors.map((hex) => new THREE.Color(hex));
    for (let i = 0; i < emitter.def.count; i++) {
      const color = palette[i % palette.length];
      emitter.colors.set([color.r, color.g, color.b], i * 3);
    }
    emitter.baseColors = emitter.colors.slice();
    emitter.spiralRadius = selectedMove.spiralRadiusM;
    emitter.speedMultiplier = selectedMove.speedMultiplier;
    emitter.recoil = selectedMove.recoil;
    emitter.outwardFlameEmission = selectedMove.outwardFlameEmission !== false;
  };
  const updateHud = () => {
    if (!selectedMove) {
      document.getElementById('recoil-readout').textContent = '—';
      castButton.disabled = false;
      return;
    }
    const preview = getMovesetMovePreview(state.power, selectedMove);
    document.getElementById('drain-readout').textContent = preview.costMp === null ? 'TBD' : preview.costMp.toFixed(1);
    document.getElementById('recoil-readout').textContent = selectedMove.recoil == null ? 'TBD' : selectedMove.recoil.toFixed(2);
    document.getElementById('mode-readout').textContent = selectedMove.name;
    castButton.disabled = selectedMove.mp === null
      ? selectedMove.id !== 'GALVANIC_STAFF_COAT'
      : !preview.sufficientMp;
  };
  select.addEventListener('change', () => {
    selectedMove = getMovesetMove(select.value);
    apply(getEmitter());
    onUpdate();
  });
  castButton.addEventListener('click', () => {
    if (!selectedMove) return castFallback();
    const courtyardMove = ['GALVANIC_STAFF_COAT', 'SMOTHER_AND_SLIP'].includes(selectedMove.id);
    if (selectedMove.mp === null) { if (selectedMove.id === 'GALVANIC_STAFF_COAT') onMoveCast(selectedMove); return onUpdate(); }
    const result = castMovesetMove(state.power, selectedMove);
    if (result.ok && (!courtyardMove || onMoveCast(selectedMove))) state.power = result.state;
    onUpdate();
  });
  return { apply, updateHud, getSelectedMove: () => selectedMove };
}