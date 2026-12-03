"""Serve the browser project live or stage the same files for GitHub Pages."""

import argparse
import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_FILES = {
    "index.html", "lore_book.html", "interactive_codex.html", "pragmatist_interactive_lore_book.html",
    "config/world_constants.json", "config/progression_gates.json", "config/spin_polarity_matrix.json",
    "config/single_wind_spin.json",
    "levels/sector_01_courtyard.json",
    "godot_addon/addons/pragmatist_3d/README_GODOT_IMPORT.md", "unreal_engine/README_UE5_IMPORT.md",
}
IMAGE_TYPES = {".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}
VIDEO_TYPES = {".gif", ".mp4", ".webm"}
PUBLIC_TREES = {
    Path("simulations"): {".html", ".css", ".js", ".mjs", ".json"} | IMAGE_TYPES | VIDEO_TYPES,
    Path("engine"): {".js", ".mjs"},
    Path("scenes"): {".js", ".mjs"},
    Path("presets"): {".js", ".mjs"},
    Path("physics"): {".js", ".mjs"},
    Path("assets/images"): IMAGE_TYPES,
    Path("assets/videos"): VIDEO_TYPES,
    Path("shaders"): {".glsl", ".vert"},
}


def is_public_file(path):
    relative = path.relative_to(ROOT)
    if not path.is_file() or any(part.startswith(".") for part in relative.parts) or path.resolve() != path:
        return False
    if relative.as_posix() in PUBLIC_FILES:
        return True
    return not relative.stem.endswith(".test") and any(
        tree in relative.parents and relative.suffix.lower() in extensions
        for tree, extensions in PUBLIC_TREES.items()
    )


class PublicHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        path = Path(self.translate_path(self.path))
        target = path / "index.html" if path.is_dir() else path
        if not is_public_file(target):
            self.send_error(404)
            return None
        return super().send_head()


def stage(destination):
    # Build in a fresh directory so a failed copy or old output cannot enter the artifact.
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as temporary:
        site = Path(temporary) / "site"
        sources = [ROOT / name for name in PUBLIC_FILES]
        for tree in PUBLIC_TREES:
            sources.extend((ROOT / tree).rglob("*"))
        for source in sources:
            if is_public_file(source):
                target = site / source.relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
        site.replace(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=Path, metavar="DIRECTORY", help="write a new or empty site directory")
    parser.add_argument("--bind", default="127.0.0.1", help="local address for the preview server")
    parser.add_argument("port", type=int, nargs="?", default=8000)
    args = parser.parse_args()
    if args.stage:
        stage(args.stage)
    else:
        with ThreadingHTTPServer((args.bind, args.port), partial(PublicHandler, directory=ROOT)) as server:
            print(f"Serving The Pragmatist at http://{args.bind}:{server.server_port}/", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
