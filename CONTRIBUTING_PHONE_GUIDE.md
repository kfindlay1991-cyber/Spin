# Contributing from a phone

Open the repository's **Settings → Pages** to find the deployed hub. The GitHub Actions deployment publishes the browser pages and their resources after a change reaches `main`. Native projects and source art are available in the repository checkout. [Development plan](DEVELOPMENT_PLAN.md)

## Add a playable page

1. Create a branch in GitHub. Add the page and its UI files under `simulations/`.
2. Add an entry to `simulations/manifest.json` using a file path relative to the repository root. Add newly needed canonical JSON paths to the public file list. [Site packaging](scripts/public_site.py)
3. Open a pull request. After CI passes and the change merges, open the Pages hub on the phone and launch the new card.

## Change data or art

Edit game rules in `config/`, actors and actions in `entities/`, and maps in `levels/`. For a data change, run `python3 scripts/sync_all_targets.py` in a checkout and include the generated diff in the pull request. CI checks the Godot JSON copies and Unreal CSV exports.

Use `assets/images/` or `assets/videos/` for media intended for the browser and `assets/source/plates/` for art originals. [Art guide](assets/images/README.md)
