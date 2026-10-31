#!/usr/bin/env python3
"""Reversible user install. No settings change unless --apply is passed."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument(
    "action",
    choices=[
        "install",
        "uninstall",
        "flatpak-enable",
        "flatpak-disable",
        "apply-preferences",
        "restore-preferences",
    ],
)
p.add_argument("--data-dir", type=Path, default=Path.home() / ".local/share")
p.add_argument("--config-dir", type=Path, default=Path.home() / ".config")
p.add_argument(
    "--gtk4", action="store_true", help="Opt into global libadwaita surface overrides"
)
p.add_argument(
    "--apply", action="store_true", help="Select dark GTK and User Themes Shell theme"
)
a = p.parse_args()
data = a.data_dir.expanduser().resolve()
config = a.config_dir.expanduser().resolve()
target = data / "themes/Oxocarbon"
state_file = data / "oxocarbon/install.json"


def flatpak_theme(action):
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/flatpak-theme.py"),
            action,
            "--data-dir",
            str(data),
            "--config-dir",
            str(config),
        ],
        check=True,
    )


def preference_profile(action):
    env = os.environ.copy()
    env.update(XDG_DATA_HOME=str(data), XDG_CONFIG_HOME=str(config))
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/preferences.py"), action],
        env=env,
        check=True,
    )


if a.action in ("apply-preferences", "restore-preferences"):
    preference_profile("apply" if a.action == "apply-preferences" else "restore")
    raise SystemExit(0)


if a.action in ("flatpak-enable", "flatpak-disable"):
    flatpak_theme("enable" if a.action == "flatpak-enable" else "disable")
    raise SystemExit(0)


def settings_command(schema):
    cmd = ["gsettings"]
    if schema == "org.gnome.shell.extensions.user-theme":
        roots = [
            data,
            Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share"))),
        ]
        roots.extend(
            Path(p)
            for p in os.environ.get(
                "XDG_DATA_DIRS", "/usr/local/share:/usr/share"
            ).split(":")
            if p
        )
        for root in roots:
            folder = (
                root
                / "gnome-shell/extensions/user-theme@gnome-shell-extensions.gcampax.github.com/schemas"
            )
            if (folder / "gschemas.compiled").is_file():
                return cmd + ["--schemadir", str(folder)]
    return cmd


def setting(schema, key, value=None):
    cmd = settings_command(schema) + ["get" if value is None else "set", schema, key]
    if value is not None:
        cmd.append(value)
    return subprocess.check_output(cmd, text=True).strip()


if a.action == "uninstall":
    if not state_file.exists():
        raise SystemExit("No tracked installation found.")
    state = json.loads(state_file.read_text())
    if (data / "oxocarbon/preferences.json").exists():
        preference_profile("restore")
    if (data / "oxocarbon/flatpak.json").exists():
        flatpak_theme("disable")
    # Do not clobber preferences changed after installation.
    for schema, key, old, new in state["settings"]:
        if setting(schema, key) == new:
            setting(schema, key, old)
    for item in reversed(state["files"]):
        path = Path(item["path"])
        if path.is_symlink() or not path.is_file():
            print(f"Preserved changed path: {path}")
            continue
        if path.read_text() != item["installed"]:
            block = item.get("block")
            if block and block in path.read_text():
                path.write_text(path.read_text().replace(block, "", 1))
            print(f"Preserved modified file: {path}")
            continue
        if item["original"] is None:
            path.unlink()
        else:
            path.write_text(item["original"])
    if target.is_dir() and not target.is_symlink():
        shutil.rmtree(target)
    if state.get("backup"):
        shutil.move(state["backup"], target)
    state_file.unlink()
    print(
        "Oxocarbon removed; original state restored where unchanged; later edits preserved."
    )
else:
    if state_file.exists():
        raise SystemExit("Already installed. Uninstall before updating.")
    source = ROOT / "build/Oxocarbon"
    if not source.exists():
        raise SystemExit("Run python3 scripts/build.py first.")
    # Preflight before touching any files.
    gtkcss = config / "gtk-4.0/gtk.css"
    if a.gtk4 and gtkcss.is_symlink():
        raise SystemExit("Refusing to modify a symlink: " + str(gtkcss))
    settings = []
    if a.apply:
        changes = [
            ("org.gnome.desktop.interface", "gtk-theme", "'Oxocarbon'"),
            ("org.gnome.desktop.interface", "color-scheme", "'prefer-dark'"),
        ]
        schemas = subprocess.check_output(
            settings_command("org.gnome.shell.extensions.user-theme")
            + ["list-schemas"],
            text=True,
        ).splitlines()
        if "org.gnome.shell.extensions.user-theme" not in schemas:
            raise SystemExit(
                "Install/enable GNOME User Themes before --apply; theme files can be installed without it."
            )
        enabled = setting("org.gnome.shell", "enabled-extensions")
        if (
            "user-theme@gnome-shell-extensions.gcampax.github.com" not in enabled
            or setting("org.gnome.shell", "disable-user-extensions") == "true"
        ):
            raise SystemExit("Enable the User Themes extension before --apply.")
        changes.append(("org.gnome.shell.extensions.user-theme", "name", "'Oxocarbon'"))
        settings = [[s, k, setting(s, k), v] for s, k, v in changes]
    state = {"files": [], "settings": settings, "backup": None}
    if target.exists() or target.is_symlink():
        backup = target.with_name(
            "Oxocarbon.backup-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        )
        target.rename(backup)
        state["backup"] = str(backup)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target)
    if a.gtk4:
        gtkcss.parent.mkdir(parents=True, exist_ok=True)
        original = gtkcss.read_text() if gtkcss.exists() else None
        block = (
            '/* Oxocarbon: managed import */\n@import url("'
            + (target / "gtk-4.0/gtk.css").as_uri()
            + '");\n'
        )
        installed = block + (original or "")
        state["files"].append(
            {
                "path": str(gtkcss),
                "original": original,
                "installed": installed,
                "block": block,
            }
        )
        gtkcss.write_text(installed)
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state, indent=2) + "\n")
    for s, k, old, new in settings:
        setting(s, k, new)
    print(f"Installed: {target}")
    print(
        "GTK4 overrides enabled." if a.gtk4 else "GTK4 overrides available with --gtk4."
    )
