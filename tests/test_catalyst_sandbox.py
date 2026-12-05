import json
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class TestCatalystSandbox(unittest.TestCase):
    def test_hub_and_manifest_register_arena(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        scene = (ROOT / "scenes" / "catalystSandbox.js").read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "simulations" / "manifest.json").read_text(encoding="utf-8"))

        for required in ["catalyst-sandbox", "shape-controls", "catalyst-controls", "moveset-select", "recoil-readout", "level-slider", "catalyst-cast"]:
            self.assertIn(required, html)
        self.assertIn("scenes/catalystSandbox.js", html)
        self.assertIn("traceFlowPath", scene)
        self.assertTrue(any(item["id"] == "catalyst_sandbox" for item in manifest["simulators"]))

    def test_power_and_collision_node_modules(self):
        script = r"""
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import * as THREE from 'three';
import { createCourtyardWeather } from './scenes/courtyardWeather.js';
const powerSource = await readFile('./physics/powerSystem.js', 'utf8');
const flowSource = await readFile('./physics/collisionAndFlow.js', 'utf8');
const power = await import('data:text/javascript;base64,' + Buffer.from(powerSource).toString('base64'));
const flow = await import('data:text/javascript;base64,' + Buffer.from(flowSource).toString('base64'));
let state = power.createPowerState({ mp: 100, sternumBurnout: 7, inventory: { oilMist: 2 } });
let formal = power.castFormalSpell(state, 50, { burnoutGain: 5 });
assert.equal(formal.costMp, 50);
assert.equal(formal.state.sternumBurnout, 12);
state = power.setCharacterLevel(state, 16);
formal = power.castFormalSpell(state, 50, { burnoutGain: 5 });
assert.equal(formal.costMp, 20);
assert.equal(formal.state.sternumBurnout, 7);
const catalyst = power.useCatalystMove(state, ['oilMist']);
assert.equal(catalyst.costMp, 1.2);
assert.equal(catalyst.mode, 'BLUE_FLAME');
const trace = flow.traceFlowPath({
  origin: { x: -4.2, y: 1.4, z: 8 },
  direction: { x: 0, y: 0, z: -1 },
  obstacles: [{ id: 'pillar', type: 'cylinder', x: -4.2, z: 0, radius: 1.05, height: 5.2 }],
  distance: 10,
  stepLength: 0.25
});
assert.ok(trace.points.length > 20);
assert.ok(trace.deflections.length > 0);
console.log('catalyst sandbox module checks passed');
"""
        result = subprocess.run(
            ["node", "--input-type=module", "-e", script],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("module checks passed", result.stdout)

    def test_moveset_catalog_and_selector(self):
            script = r"""
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import * as THREE from 'three';
import { createCourtyardWeather } from './scenes/courtyardWeather.js';
const source = await readFile('./presets/movesetCatalog.js', 'utf8');
const catalog = await import('data:text/javascript;base64,' + Buffer.from(source).toString('base64'));
const tiers = JSON.parse(await readFile('./config/moveset_damage_tiers.json', 'utf8'));
assert.equal(catalog.MOVESET_CATALOG.length, 11);
const sourceIds = ['DMG-T1A', 'DMG-T1B', 'DMG-T2A', 'DMG-T2B', 'DMG-T3A', 'DMG-T3B', 'DMG-T4A', 'DMG-T4B'];
const presetIds = ['DRAFT_STEER', 'GALE_SLING', 'TOXIN_FUNNEL', 'AEROSOL_FLASH', 'SHRAPNEL_GALE', 'VACUUM_IMPLOSION', 'THERMOBARIC_VORTEX', 'DUST_FIRE_LANCE'];
for (let index = 0; index < sourceIds.length; index++) {
    const sourceMove = tiers.moves.find(move => move.id === sourceIds[index]);
    const preset = catalog.getMovesetMove(presetIds[index]);
    assert.equal(preset.mp, sourceMove.mp);
    assert.equal(preset.damage, Number.parseFloat(sourceMove.dmg));
    assert.equal(preset.spin, sourceMove.spin);
}
assert.equal(catalog.getMovesetMove('SMOTHER_AND_SLIP').outwardFlameEmission, false);
assert.equal(catalog.getMovesetMove('GALVANIC_STAFF_COAT').durationSeconds, 15);
assert.equal(catalog.getMovesetMove('GALVANIC_STAFF_COAT').swings, 3);
const nodes = Object.fromEntries(['drain-readout', 'recoil-readout', 'mode-readout', 'coat-status', 'coated-swings'].map(id => [id, { textContent: '' }]));
const dipListeners = {};
nodes['dip-staff'] = { addEventListener: (name, fn) => { dipListeners.click = fn; } };
globalThis.document = { createElement: () => ({}), getElementById: id => nodes[id] };
const options = [], listeners = {};
const select = { value: '', append: option => options.push(option), addEventListener: (name, fn) => { listeners.change = fn; } };
const castButton = { disabled: false, addEventListener: (name, fn) => { listeners.cast = fn; } };
const emitter = { def: { count: 2 }, colors: new Float32Array(6).fill(0.25), spiralRadius: 0.12, speedMultiplier: 1 };
const state = { power: (await import('./physics/powerSystem.js')).createPowerState({ mp: 10 }) };
let runtime;
const onUpdate = () => { nodes['drain-readout'].textContent = 'standard'; runtime?.updateHud(); };
runtime = (await import('./scenes/movesetRuntime.js')).setupMovesetRuntime({ select, castButton, state, getEmitter: () => emitter, onUpdate, castFallback: () => {} });
assert.equal(options.length, 11);
select.value = 'DRAFT_STEER'; listeners.change();
assert.equal(emitter.spiralRadius, 0.18);
assert.equal(emitter.speedMultiplier, 0.72);
assert.notEqual(emitter.colors[0], 0.25);
assert.equal(nodes['drain-readout'].textContent, '1.0');
assert.equal(nodes['recoil-readout'].textContent, '0.00');
listeners.cast();
assert.equal(state.power.mp, 9);
select.value = 'SPELL_CAPTURE_CLEAVE'; listeners.change();
assert.equal(castButton.disabled, true);
assert.equal(nodes['drain-readout'].textContent, 'TBD');
select.value = ''; listeners.change();
assert.equal(emitter.spiralRadius, 0.12);
assert.equal(nodes['drain-readout'].textContent, 'standard');
const scene = new THREE.Scene();
const staff = new THREE.Mesh(new THREE.BoxGeometry(), new THREE.MeshBasicMaterial());
const staffTip = new THREE.Mesh(new THREE.SphereGeometry(), new THREE.MeshBasicMaterial({ color: 0x38bdf8 }));
staff.position.set(0, 0.72, 8); staffTip.position.set(0, 1.4, 8);
const arena = { staff, staffTip, obstacles: [] };
let courtyardMove = { id: 'GALVANIC_STAFF_COAT', durationSeconds: 15 };
const courtyard = createCourtyardWeather(scene, arena, () => courtyardMove);
assert.equal(arena.obstacles.length, 3);
dipListeners.click(); assert.equal(nodes['coated-swings'].textContent, '3/3');
courtyard.update(0.2); assert.ok(staffTip.position.z < 8);
for (let swing = 0; swing < 3; swing++) assert.equal(courtyard.cast(courtyardMove, { x: 0 }), true);
assert.equal(nodes['coated-swings'].textContent, '0/3');
courtyardMove = { id: 'SMOTHER_AND_SLIP' }; dipListeners.click();
assert.equal(courtyard.cast(courtyardMove, { x: 0 }), true);
courtyardMove = { id: 'GALVANIC_STAFF_COAT', durationSeconds: 15 }; dipListeners.click(); courtyard.update(16);
assert.equal(nodes['coated-swings'].textContent, '0/3');
console.log('moveset catalog and selector checks passed');
"""
            result = subprocess.run(
                ["node", "--input-type=module", "-e", script],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("moveset catalog and selector checks passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
