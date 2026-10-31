#!/usr/bin/env python3
"""Apply/restore the desktop rules in docs/guidelines.md, preserving unrelated settings."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
from gi.repository import GLib

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share")))
STATE = DATA / "oxocarbon/preferences.json"
BACKUP = DATA / "oxocarbon/preferences-backup"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def command(schema, directory=None):
    return ["gsettings"] + (["--schemadir", directory] if directory else [])


def get(schema, key, directory=None):
    return subprocess.check_output(
        command(schema, directory) + ["get", schema, key], text=True
    ).strip()


def set_value(item, value):
    subprocess.run(
        command(item["schema"], item.get("directory"))
        + ["set", item["schema"], item["key"], value],
        check=True,
    )


def restore(state):
    for item in reversed(state["settings"]):
        if get(item["schema"], item["key"], item.get("directory")) == item["new"]:
            set_value(item, item["old"])
        else:
            print("Preserved changed preference:", item["schema"], item["key"])
    for item in reversed(state["files"]):
        path = Path(item["path"])
        if path.is_symlink() or digest(path) != item["installed_sha256"]:
            print("Preserved changed file:", path)
            continue
        if item["backup"]:
            shutil.copyfile(item["backup"], path)
        else:
            path.unlink()
    if BACKUP.exists():
        shutil.rmtree(BACKUP)
    STATE.unlink(missing_ok=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["apply", "restore", "status"])
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if args.action == "status":
        print(
            STATE.read_text() if STATE.exists() else "Approved profile is not applied."
        )
        return
    if args.action == "restore":
        if STATE.exists():
            restore(json.loads(STATE.read_text()))
            print("Profile restored where unchanged; later edits preserved.")
        else:
            print("No applied profile to restore.")
        return
    if STATE.exists():
        raise SystemExit("Profile already applied. Restore before reapplying.")
    if not (ROOT / "build/Oxocarbon").is_dir():
        raise SystemExit("Run python3 scripts/build.py first.")
    state = {"settings": [], "files": [], "skipped": []}

    def add(schema, key, value, directory=None):
        old = get(schema, key, directory)
        if old != value:
            state["settings"].append(
                {
                    "schema": schema,
                    "key": key,
                    "old": old,
                    "new": value,
                    "directory": directory,
                }
            )

    def extension(uuid, schema):
        enabled = get("org.gnome.shell", "enabled-extensions")
        if (
            uuid not in enabled
            or get("org.gnome.shell", "disable-user-extensions") == "true"
        ):
            state["skipped"].append(uuid + " is not enabled")
            return None
        for root in [DATA, Path("/usr/local/share"), Path("/usr/share")]:
            directory = root / "gnome-shell/extensions" / uuid / "schemas"
            if (directory / "gschemas.compiled").is_file():
                return str(directory)
        state["skipped"].append(schema + " schema directory was not found")
        return None

    arc_schema = "org.gnome.shell.extensions.arcmenu"
    arc_directory = extension("arcmenu@arcmenu.com", arc_schema)
    if arc_directory:
        add(arc_schema, "override-menu-theme", "false", arc_directory)
    # Later user decision: do not customize the native top bar or Dash to Panel.
    # Fixed implementation of the approved rules; no external choice profile.
    schema = "org.gnome.shell.extensions.rounded-window-corners-reborn"
    directory = extension("rounded-window-corners@fxgn", schema)
    if directory:
        for key in ("focused-shadow", "unfocused-shadow"):
            value = GLib.Variant.parse(
                None, get(schema, key, directory), None, None
            ).unpack()
            value["opacity"] = 0
            add(schema, key, GLib.Variant("a{si}", value).print_(True), directory)
        add(schema, "border-width", "0", directory)
        old = GLib.Variant.parse(
            None, get(schema, "global-rounded-corner-settings", directory), None, None
        )
        values = {key: old.lookup_value(key, None) for key in old.keys()}
        values["borderRadius"] = GLib.Variant("u", 12)
        add(
            schema,
            "global-rounded-corner-settings",
            GLib.Variant("a{sv}", values).print_(True),
            directory,
        )
    destinations = [(ROOT / "build/Oxocarbon", DATA / "themes/Oxocarbon", "theme")]
    # Use the complete Adwaita icon set.
    add("org.gnome.desktop.interface", "icon-theme", "'Adwaita'")
    # Nothing touches accent, wallpaper, fonts, animation accessibility or DND.
    for source, target, group in destinations:
        if not source.is_dir():
            raise SystemExit("Missing generated files: " + str(source))
        for path in sorted(source.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(source)
            destination = target / relative
            if destination.is_symlink():
                raise SystemExit("Refusing to replace symlink: " + str(destination))
            if destination.exists() and not destination.is_file():
                raise SystemExit("Not a regular file: " + str(destination))
            if digest(destination) == digest(path):
                continue
            backup = BACKUP / group / relative if destination.exists() else None
            state["files"].append(
                {
                    "source": str(path),
                    "path": str(destination),
                    "backup": str(backup) if backup else None,
                    "installed_sha256": digest(path),
                }
            )
    if args.dry_run:
        print(json.dumps(state, indent=2))
        return
    if BACKUP.exists():
        raise SystemExit(
            "Unexpected backup folder. Inspect before applying: " + str(BACKUP)
        )
    for item in state["files"]:
        if item["backup"]:
            backup = Path(item["backup"])
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(item["path"], backup)
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    try:
        for item in state["files"]:
            destination = Path(item["path"])
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(item["source"], destination)
        for item in state["settings"]:
            set_value(item, item["new"])
    except BaseException:
        restore(state)
        raise
    print(
        f"Approved profile applied: {len(state['files'])} files, {len(state['settings'])} settings."
    )
    for reason in state["skipped"]:
        print("Skipped:", reason)
    print(
        "Reopen GTK/Flatpak apps to load new CSS and icons. Reload User Themes for Shell changes."
    )


if __name__ == "__main__":
    main()
