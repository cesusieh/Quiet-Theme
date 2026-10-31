#!/usr/bin/env python3
"""Enable/disable Oxocarbon custom CSS through the installed AdwSteamGtk."""

import argparse
import json
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent
APP = "io.github.Foldex.AdwSteamGtk"
CSS = Path.home() / ".var/app" / APP / "config/AdwSteamGtk/custom.css"
STATE = (
    Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share")))
    / "oxocarbon/steam.json"
)
BEGIN = "/* BEGIN OXOCARBON STEAM */\n"
END = "/* END OXOCARBON STEAM */\n"


def setting(value=None):
    cmd = [
        "flatpak",
        "run",
        "--command=gsettings",
        APP,
        "get" if value is None else "set",
        APP,
        "prefs-install-custom-css",
    ]
    if value is not None:
        cmd.append(value)
    return subprocess.check_output(cmd, text=True).strip()


p = argparse.ArgumentParser(description=__doc__)
p.add_argument("action", choices=["enable", "disable", "refresh"])
a = p.parse_args()
if a.action == "refresh":
    if not STATE.exists():
        raise SystemExit("Enable Steam integration first.")
    state = json.loads(STATE.read_text())
    path = Path(state["css_path"])
    if path.is_symlink():
        raise SystemExit("Refusing to modify a symlink: " + str(path))
    current = path.read_text()
    if state["block"] not in current:
        raise SystemExit(
            "The managed CSS block was edited or removed; inspect before refreshing."
        )
    block = BEGIN + (ROOT / "src/steam.css").read_text() + "\n" + END
    installed = current.replace(state["block"], block, 1)
    state.update(block=block, installed=installed)
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    path.write_text(installed)
elif a.action == "enable":
    if STATE.exists():
        raise SystemExit(
            "Steam integration already configured; use refresh to update it."
        )
    if CSS.is_symlink():
        raise SystemExit("Refusing to modify a symlink: " + str(CSS))
    original = CSS.read_text() if CSS.exists() else None
    if BEGIN in (original or ""):
        raise SystemExit(
            "An untracked Oxocarbon block already exists; inspect the CSS first."
        )
    block = BEGIN + (ROOT / "src/steam.css").read_text() + "\n" + END
    installed = (original or "") + "\n" + block
    state = {
        "css_path": str(CSS),
        "original": original,
        "installed": installed,
        "block": block,
        "original_enabled": setting(),
    }
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    CSS.parent.mkdir(parents=True, exist_ok=True)
    CSS.write_text(installed)
    setting("true")
else:
    if not STATE.exists():
        raise SystemExit("No tracked Steam integration found.")
    state = json.loads(STATE.read_text())
    path = Path(state["css_path"])
    if path.is_file() and not path.is_symlink():
        current = path.read_text()
        if current == state["installed"]:
            if state["original"] is None:
                path.unlink()
            else:
                path.write_text(state["original"])
        elif state["block"] in current:
            path.write_text(current.replace(state["block"], "", 1))
    if setting() == "true":
        setting(state["original_enabled"])
    STATE.unlink()
# Use the user's existing updater and options; never restart Steam or games.
subprocess.run(["flatpak", "run", APP, "--install"], check=True)
print(
    "AdwSteamGtk installation requested. Restart Steam when convenient; no running game was stopped."
)
