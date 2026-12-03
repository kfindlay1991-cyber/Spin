import json
import os
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import public_site


class HubLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            url = urlsplit(dict(attrs).get("href", ""))
            if url.path and not url.scheme and not url.netloc:
                self.paths.append(url.path)


class TestPublicSite(unittest.TestCase):
    def test_new_encounter_modules_ship_with_the_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "source"
            site = Path(tmp) / "site"
            public = {"engine/courtyard-game.mjs", "simulations/courtyard_escape/index.html"}
            private = {"engine/courtyard-game.test.mjs", "simulations/.notes/draft.html", "config/draft.json"}
            for name in public | private:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(name)
            if os.name == "posix":
                (root / "simulations/linked.json").symlink_to(root / "config/draft.json")
            with patch.object(public_site, "ROOT", root):
                public_site.stage(site)
            self.assertSetEqual(
                {path.relative_to(site).as_posix() for path in site.rglob("*") if path.is_file()},
                public,
            )

    def test_pages_artifact_contains_the_hub_dependencies_and_excludes_authoring_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            result = subprocess.run(
                [sys.executable, ROOT / "scripts/public_site.py", "--stage", site],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            links = HubLinks()
            links.feed((site / "index.html").read_text(encoding="utf-8"))
            manifest = json.loads((site / "simulations/manifest.json").read_text(encoding="utf-8"))
            required = links.paths + [entry["file"] for entry in manifest["simulators"]] + [
                "config/world_constants.json", "config/spin_polarity_matrix.json",
                "config/progression_gates.json", "config/single_wind_spin.json",
                "interactive_codex.html", "pragmatist_interactive_lore_book.html",
            ]
            for name in required:
                self.assertEqual((site / name).read_bytes(), (ROOT / name).read_bytes(), name)
            for name in (".git", ".serena", "scripts", "tests", "lore", "prompts", "assets/source", "GAME_DESIGN.md"):
                self.assertFalse((site / name).exists(), name)
