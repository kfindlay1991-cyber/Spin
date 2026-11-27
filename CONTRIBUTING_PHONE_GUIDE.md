# Adding More Files from Your Phone (GitHub + Godot 4)

## 1. Upload This Repository to GitHub
1. Create a new repository on [GitHub](https://github.com/new) (e.g., `pragmatist-3d-engine`).
2. Upload the extracted files from this archive (or push via Git).
3. In your repository, go to **Settings → Pages**, set **Source** to **GitHub Actions**, and let `.github/workflows/pages.yml` deploy your live HTTPS link.

## 2. Adding New Interactive HTML Simulators (Phone-Testable)
1. Upload any extra `.html` simulator (such as a Spin Dynamics Lab or Master Codex) into `simulations/`.
2. Open `simulations/manifest.json` in the GitHub app or mobile browser and add an entry to `"simulators"`.
3. Commit to `main`—GitHub Pages automatically updates your live launcher at `index.html`.

## 3. Updating Physics Parameters Across Web, Godot, and Unreal
- Always edit the canonical JSON files inside `config/` or `entities/` (avoid uploading `.pdf` exports of JSON files so code can parse them directly).
- Run `python3 scripts/sync_all_targets.py` (or let `.github/workflows/ci.yml` flag any out-of-sync files on pull requests) to keep `godot_addon/addons/pragmatist_3d/data/` and `unreal_engine/DT_*.csv` identical.
