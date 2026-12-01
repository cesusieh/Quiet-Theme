#!/usr/bin/env python3

import argparse
import os
from pathlib import Path
import re
import subprocess

from gi.repository import Gio

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share")))
RESOURCE = "/usr/share/gnome-shell/gnome-shell-theme.gresource"


def neutral(match):
    value = match.group(0)
    rgb = tuple(int(value[i : i + 2], 16) for i in (1, 3, 5))
    if max(rgb) - min(rgb) > 12 or max(rgb) > 180:
        return value
    light = sum(rgb) / 3
    if light >= 96:
        channel = round(light)
        return f"#{channel:02x}{channel:02x}{channel:02x}"
    return "#161616" if light < 40 else "#262626" if light < 63 else "#393939"


def rgba_neutral(match):
    rgb = [int(match[i]) for i in (1, 2, 3)]
    if max(rgb) - min(rgb) <= 12 and 10 < max(rgb) < 180:
        light = sum(rgb) / 3
        value = (
            round(light) if light >= 96 else 22 if light < 40 else 38 if light < 63 else 57
        )
        return f"rgba({value}, {value}, {value},"
    return match[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=DATA / "themes/Oxocarbon/gnome-shell/gnome-shell.css",
    )
    args = parser.parse_args()

    version = subprocess.check_output(["gnome-shell", "--version"], text=True).strip()
    if not re.search(r"\b50\.", version):
        raise SystemExit("This module targets GNOME Shell 50.x; refusing an untested base.")

    resource = Gio.Resource.load(RESOURCE)
    css = (
        resource.lookup_data("/org/gnome/shell/theme/gnome-shell-dark.css", 0)
        .get_data()
        .decode()
    )
    native_panel = re.search(r"(?m)^#panel\s*\{[^}]*\}", css).group(0)

    css = re.sub(r"#[0-9a-fA-F]{6}\b", neutral, css)
    css = re.sub(r"rgba\((\d+),\s*(\d+),\s*(\d+),", rgba_neutral, css)
    css += "\n" + (HERE / "shell.css").read_text()
    css = re.sub(
        r"(\bborder-radius\s*:\s*)([^;}]+)",
        lambda m: m[1] + re.sub(r"\b16px\b", "12px", m[2]),
        css,
    )
    css += "\n" + native_panel + "\n"

    assert "-st-accent-color" in css and "-st-accent-fg-color" in css
    for uri in re.findall(r'url\("resource://([^"]+)"\)', css):
        assert resource.lookup_data(uri, 0).get_size() > 0, uri

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(css)
    print(f"{args.output} ({version})")


if __name__ == "__main__":
    main()
