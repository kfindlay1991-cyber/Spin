async function hydrate() {
  try {
    const [manifestRes, constRes, spinRes, gatesRes] = await Promise.all([
      fetch("simulations/manifest.json"), fetch("config/world_constants.json"),
      fetch("config/spin_polarity_matrix.json"), fetch("config/progression_gates.json")
    ]);
    if (manifestRes.ok) {
      const manifest = await manifestRes.json();
      const grid = document.getElementById("sim-grid");
      if (manifest.simulators?.length) grid.innerHTML = manifest.simulators.map((item) => `
        <div class="card"><span class="badge">${item.category || "Simulator"}</span>
        <h3>${item.title}</h3><p>${item.description || ""}</p>
        <a class="btn" href="${item.file}">Launch Simulator</a></div>`).join("");
    }
    if (constRes.ok && gatesRes.ok) {
      const world = await constRes.json();
      const gates = await gatesRes.json();
      const standards = world.engine_standards;
      const caps = standards.acoustic_caps_db;
      document.getElementById("constants-grid").innerHTML = `
        <div class="metric"><div class="label">Unit Scale</div><div class="val">${standards.unit_scale_m} m = ${standards.ue5_cm_per_m} cm</div></div>
        <div class="metric"><div class="label">Voxel / Tick</div><div class="val">${standards.voxel_size_m[0]} m&sup3; / ${standards.fluid_tick_s} s</div></div>
        <div class="metric"><div class="label">Disciplined / Max MP</div><div class="val">${gates.mc_hard_caps.disciplined_max_mp} / ${gates.mc_hard_caps.overload_ceiling_mp} MP</div></div>
        <div class="metric"><div class="label">Acoustic Caps</div><div class="val">${caps.safe_subsonic_max} / ${caps.corridor_max} / ${caps.courtyard_max} dB</div></div>`;
    }
    if (spinRes.ok) {
      const matrix = await spinRes.json();
      document.getElementById("spin-list").innerHTML = Object.entries(matrix.spin_polarities).map(([key, spin]) => `
        <div class="spin-row"><span class="swatch" style="background:${spin.hex[0]}"></span>
        <strong>${spin.name}</strong><span style="color:var(--muted)">v<sub>&theta;</sub>=${spin.v_theta_m_s} m/s &middot; f<sub>K</sub>=${spin.karman_freq_hz} Hz &middot; ${spin.effect}</span></div>`).join("");
    }
  } catch (error) {
    console.warn("Live JSON hydration requires HTTP/HTTPS (GitHub Pages or local web server):", error);
  }
}
hydrate();
