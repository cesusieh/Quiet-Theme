#!/usr/bin/env python3
"""Build against the locally installed GNOME Shell 50 resource, without Sass."""

import json
from pathlib import Path
import re
import shutil
import subprocess
from gi.repository import Gio

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "Oxocarbon"


def main():
    version = subprocess.check_output(["gnome-shell", "--version"], text=True).strip()
    if not re.search(r"\b50\.", version):
        raise SystemExit(
            "This release targets GNOME Shell 50.x; refusing an untested base."
        )
    resource = Gio.Resource.load("/usr/share/gnome-shell/gnome-shell-theme.gresource")
    prefix = "/org/gnome/shell/theme/"
    css = resource.lookup_data(prefix + "gnome-shell-dark.css", 0).get_data().decode()
    native_panel = re.search(r"(?m)^#panel\s*\{[^}]*\}", css).group(0)

    # Neutralize the slightly violet Adwaita grays, preserving all semantic colors,
    # opacity, contrast, st-mix expressions, and dynamic -st-accent-color references.
    def neutral(match):
        value = match.group(0)
        rgb = tuple(int(value[i : i + 2], 16) for i in (1, 3, 5))
        if max(rgb) - min(rgb) > 12 or max(rgb) > 180:
            return value
        light = sum(rgb) / 3
        # Secondary text must retain its luminance, rather than becoming a surface.
        if light >= 96:
            channel = round(light)
            return f"#{channel:02x}{channel:02x}{channel:02x}"
        return "#161616" if light < 40 else "#262626" if light < 63 else "#393939"

    css = re.sub(r"#[0-9a-fA-F]{6}\b", neutral, css)

    def rgba_neutral(m):
        rgb = [int(m[i]) for i in (1, 2, 3)]
        if max(rgb) - min(rgb) <= 12 and 10 < max(rgb) < 180:
            light = sum(rgb) / 3
            v = (
                round(light)
                if light >= 96
                else 22 if light < 40 else 38 if light < 63 else 57
            )
            return f"rgba({v}, {v}, {v},"
        return m[0]

    css = re.sub(r"rgba\((\d+),\s*(\d+),\s*(\d+),", rgba_neutral, css)
    OUT.mkdir(parents=True, exist_ok=True)
    shell = OUT / "gnome-shell"
    shell.mkdir(exist_ok=True)
    # Keep upstream resource:// URLs: the matching installed Shell owns assets.
    css = css + "\n" + (ROOT / "src/shell.css").read_text()
    # Normalize only radius declarations: padding, sizes and circles stay intact.
    css = re.sub(
        r"(\bborder-radius\s*:\s*)([^;}]+)",
        lambda m: m[1] + re.sub(r"\b16px\b", "12px", m[2]),
        css,
    )
    # The top bar keeps its upstream base style, outside Oxocarbon recoloring.
    css += "\n/* Native GNOME panel appearance */\n" + native_panel + "\n"
    (shell / "gnome-shell.css").write_text(css)
    for gtk_version in (3, 4):
        folder = OUT / f"gtk-{gtk_version}.0"
        folder.mkdir(exist_ok=True)
        for name in ("gtk.css", "gtk-dark.css"):
            shutil.copyfile(ROOT / f"src/gtk{gtk_version}.css", folder / name)
    (OUT / "index.theme").write_text(
        "[Desktop Entry]\nType=X-GNOME-Metatheme\nName=Quiet Theme\nComment=Quiet dark surfaces, native GNOME accents\n\n[X-GNOME-Metatheme]\nGtkTheme=Oxocarbon\nMetacityTheme=Adwaita\n"
    )
    (ROOT / "build/manifest.json").write_text(
        json.dumps(
            {"name": "Quiet Theme", "version": "0.1.0", "base": version}, indent=2
        )
        + "\n"
    )
    print(OUT)


if __name__ == "__main__":
    main()
