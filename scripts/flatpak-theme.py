#!/usr/bin/env python3
"""Share only GTK configuration and Oxocarbon with all user Flatpak apps."""

import argparse
import configparser
import io
import json
import os
from pathlib import Path
import shutil
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("action", choices=["enable", "disable"])
p.add_argument(
    "--data-dir",
    type=Path,
    default=Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share"))),
)
p.add_argument(
    "--config-dir",
    type=Path,
    default=Path(os.environ.get("XDG_CONFIG_HOME", str(Path.home() / ".config"))),
)
a = p.parse_args()
data = a.data_dir.expanduser().resolve()
config = a.config_dir.expanduser().resolve()
theme = data / "themes/Oxocarbon"
record = data / "oxocarbon/flatpak.json"
override = data / "flatpak/overrides/global"


def read(path):
    return path.read_text() if path.exists() else None


def restore(path, text):
    if text is None:
        path.unlink(missing_ok=True)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def parse(text):
    result = configparser.ConfigParser(interpolation=None, strict=False)
    result.optionxform = str
    result.read_string(text or "")
    return result


def filesystem_key(value):
    return (
        value.lstrip("!")
        .removesuffix(":ro")
        .removesuffix(":rw")
        .removesuffix(":create")
    )


if a.action == "disable":
    if not record.exists():
        print("Flatpak theme sharing is not configured by Oxocarbon.")
        raise SystemExit(0)
    state = json.loads(record.read_text())
    override = Path(state["override_path"])
    current = read(override)
    if current == state["override_installed"]:
        restore(override, state["override_original"])
    elif current is not None:
        # Preserve later unrelated permissions and only revert our unchanged grants.
        now = parse(current)
        before = parse(state["override_original"])
        values = now.get("Context", "filesystems", fallback="").split(";")
        old = [
            v for v in before.get("Context", "filesystems", fallback="").split(";") if v
        ]
        for grant in state["grants"]:
            if grant in values:
                values.remove(grant)
                values.extend(
                    v
                    for v in old
                    if filesystem_key(v) == filesystem_key(grant) and v not in values
                )
        if now.has_section("Context"):
            now.set("Context", "filesystems", ";".join(v for v in values if v) + ";")
        output = io.StringIO()
        now.write(output, space_around_delimiters=False)
        override.write_text(output.getvalue())
    for item in state["css"]:
        path = Path(item["path"])
        if path.is_symlink() or not path.is_file():
            continue
        current = path.read_text()
        if current == item["installed"]:
            restore(path, item["original"])
        elif item["block"] in current:
            path.write_text(current.replace(item["block"], "", 1))
    record.unlink()
    print(
        "Flatpak sharing removed; previous overrides restored, later edits preserved."
    )
else:
    if record.exists():
        print(
            "Flatpak sharing already enabled. Restart applications to load the theme."
        )
        raise SystemExit(0)
    if not shutil.which("flatpak"):
        raise SystemExit("Flatpak is not installed.")
    if not (theme / "gtk-4.0/gtk.css").is_file():
        raise SystemExit("Install Oxocarbon first.")
    grants = ["xdg-config/gtk-3.0:ro", "xdg-config/gtk-4.0:ro", str(theme) + ":ro"]
    original = read(override)
    before = parse(original)
    prior = before.get("Context", "filesystems", fallback="").split(";")
    # Keep grants already present (including broader rw grants) out of our rollback.
    additions = [g for g in grants if g not in prior and filesystem_key(g) not in prior]
    state = {
        "override_path": str(override),
        "override_original": original,
        "override_installed": None,
        "grants": additions,
        "css": [],
    }
    for version in (3, 4):
        path = config / f"gtk-{version}.0/gtk.css"
        if path.is_symlink():
            raise SystemExit(f"Refusing to modify a symlink: {path}")
        old = read(path)
        uri = (theme / f"gtk-{version}.0/gtk.css").as_uri()
        if uri in (old or ""):
            continue
        block = f'/* Oxocarbon: Flatpak GTK import */\n@import url("{uri}");\n'
        state["css"].append(
            {
                "path": str(path),
                "original": old,
                "installed": block + (old or ""),
                "block": block,
            }
        )
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(json.dumps(state, indent=2) + "\n")
    try:
        for item in state["css"]:
            path = Path(item["path"])
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(item["installed"])
        env = os.environ.copy()
        env.update(XDG_DATA_HOME=str(data), XDG_CONFIG_HOME=str(config))
        if additions:
            subprocess.run(
                ["flatpak", "override", "--user"]
                + ["--filesystem=" + g for g in additions],
                env=env,
                check=True,
            )
        state["override_installed"] = read(override)
        record.write_text(json.dumps(state, indent=2) + "\n")
    except BaseException:
        restore(override, original)
        for item in state["css"]:
            restore(Path(item["path"]), item["original"])
        record.unlink(missing_ok=True)
        raise
    print(
        "Enabled read-only GTK configuration and Oxocarbon access for all user Flatpak apps."
    )
    print("Restart running applications to pick up the changes.")
