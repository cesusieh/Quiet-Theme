#!/usr/bin/env python3
"""Launch an isolated GNOME 50 Devkit window with the Oxocarbon theme."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
UUID = "oxocarbon-preview@local"


def prepare(state):
    if (
        state.exists()
        and any(state.iterdir())
        and not (state / ".oxocarbon-preview").exists()
    ):
        raise SystemExit(f"Refusing to reuse an unrelated directory: {state}")
    state.mkdir(parents=True, exist_ok=True)
    (state / ".oxocarbon-preview").touch()
    source = ROOT / "build/Oxocarbon"
    if not source.is_dir():
        raise SystemExit("Run python3 scripts/build.py first.")
    data = state / "data"
    config = state / "config"
    cache = state / "cache"
    for path in (data, config, cache):
        path.mkdir(exist_ok=True)
    shutil.copytree(source, data / "themes/Oxocarbon", dirs_exist_ok=True)
    gtk4 = config / "gtk-4.0"
    gtk4.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "src/gtk4.css", gtk4 / "gtk.css")
    extension = data / "gnome-shell/extensions" / UUID
    extension.mkdir(parents=True, exist_ok=True)
    (extension / "metadata.json").write_text(
        json.dumps(
            {
                "uuid": UUID,
                "name": "Oxocarbon Preview",
                "description": "Load Oxocarbon only in the isolated preview session",
                "shell-version": ["50"],
                "version": 1,
            },
            indent=2,
        )
        + "\n"
    )
    shutil.copyfile(source / "gnome-shell/gnome-shell.css", extension / "theme.css")
    (extension / "extension.js").write_text("""// SPDX-License-Identifier: MIT
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
export default class OxocarbonPreview extends Extension {
    enable() {
        Main.setThemeStylesheet(`${this.path}/theme.css`);
        Main.loadTheme();
        console.log('Oxocarbon preview theme loaded');
    }
    disable() {
        Main.setThemeStylesheet(null);
        Main.loadTheme();
    }
}
""")
    env = os.environ.copy()
    env.update(
        XDG_DATA_HOME=str(data),
        XDG_CONFIG_HOME=str(config),
        XDG_CACHE_HOME=str(cache),
        GSETTINGS_BACKEND="keyfile",
        GNOME_SHELL_SESSION_MODE="user",
    )
    env.pop("GTK_THEME", None)
    return env


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, default=ROOT / ".preview-session")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--inside", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    state = args.state_dir.expanduser().resolve()
    env = prepare(state)
    if args.prepare_only:
        print(f"Prepared isolated profile: {state}")
        return 0
    if not args.inside:
        for tool in ("dbus-run-session", "gnome-shell", "gsettings"):
            if not shutil.which(tool):
                raise SystemExit(
                    f"Missing command: {tool}. Run in the Code toolbox with GNOME/Devkit and D-Bus installed."
                )
        print(
            f'Opening GNOME Devkit with Oxocarbon. Log: {state / "nested.log"}',
            flush=True,
        )
        with (state / "nested.log").open("w") as log:
            result = subprocess.run(
                [
                    "dbus-run-session",
                    "--",
                    sys.executable,
                    str(Path(__file__).resolve()),
                    "--inside",
                    "--state-dir",
                    str(state),
                ],
                env=env,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
        if result.returncode:
            print(
                (state / "nested.log").read_text(errors="replace")[-6000:],
                file=sys.stderr,
            )
        return result.returncode
    # These settings use a private keyfile backend and a new D-Bus session.
    changes = [
        ("org.gnome.shell", "enabled-extensions", json.dumps([UUID])),
        ("org.gnome.shell", "disable-user-extensions", "false"),
        ("org.gnome.desktop.interface", "gtk-theme", "Oxocarbon"),
        ("org.gnome.desktop.interface", "color-scheme", "prefer-dark"),
        ("org.gnome.desktop.interface", "accent-color", "blue"),
    ]
    for schema, key, value in changes:
        subprocess.run(["gsettings", "set", schema, key, value], env=env, check=True)
    return subprocess.call(
        [
            "gnome-shell",
            "--wayland",
            "--devkit",
            "--wayland-display",
            f"oxocarbon-preview-{os.getpid()}",
        ],
        env=env,
    )


if __name__ == "__main__":
    raise SystemExit(main())
