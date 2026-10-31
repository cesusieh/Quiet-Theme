#!/usr/bin/env python3
"""Refresh embedded guide images without changing the Portuguese HTML prose."""

import base64
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs/guidelines.html"
IMAGES = [
    ROOT / "assets/guide-figures" / name
    for name in (
        "surfaces.png",
        "radius.png",
        "panel.png",
        "controls.png",
        "media.png",
        "volume.png",
        "context-menu.png",
    )
] + [ROOT / "assets/approved-gtk4.png"]


def main():
    html = OUTPUT.read_text()
    pattern = r'(<img\b[^>]*\bsrc=")data:image/png;base64,[^"]+("[^>]*>)'
    if len(re.findall(pattern, html)) != len(IMAGES):
        raise SystemExit(
            "Expected eight embedded guide illustrations; inspect HTML before updating."
        )
    replacements = iter(base64.b64encode(path.read_bytes()).decode() for path in IMAGES)
    html = re.sub(
        pattern,
        lambda m: m[1] + "data:image/png;base64," + next(replacements) + m[2],
        html,
    )
    OUTPUT.write_text(html)
    print(OUTPUT)


if __name__ == "__main__":
    main()
