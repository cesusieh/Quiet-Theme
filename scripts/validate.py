#!/usr/bin/env python3
"""Parse both GTK stylesheets and check the generated Shell invariants."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
errors = []
if len(sys.argv) > 1:
    import gi

    version = sys.argv[1]
    gi.require_version("Gtk", version)
    from gi.repository import Gtk

    provider = Gtk.CssProvider()
    provider.connect("parsing-error", lambda p, s, e: errors.append(str(e)))
    provider.load_from_path(str(ROOT / f"src/gtk{version[0]}.css"))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"GTK {version}: CSS parsed successfully")
else:
    for version in ("3.0", "4.0"):
        subprocess.run([sys.executable, __file__, version], check=True)
    shell = (ROOT / "build/Oxocarbon/gnome-shell/gnome-shell.css").read_text()
    assert "-st-accent-color" in shell and "-st-accent-fg-color" in shell
    assert "#161616" in shell and "#262626" in shell and "#393939" in shell
    assert "#33b1ff" not in shell.lower()
    import re
    from gi.repository import Gio

    resource = Gio.Resource.load("/usr/share/gnome-shell/gnome-shell-theme.gresource")
    for uri in re.findall(r'url\("(resource://[^"]+)"\)', shell):
        assert resource.lookup_data(uri.removeprefix("resource://"), 0).get_size() > 0
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        config = base / "config"
        css = config / "gtk-4.0/gtk.css"
        css.parent.mkdir(parents=True)
        css.write_text("/* Existing user style */\n")
        theme = base / "data/themes/Oxocarbon"
        theme.mkdir(parents=True)
        (theme / "existing.txt").write_text("original theme")
        cmd = [sys.executable, str(ROOT / "scripts/install.py")]
        flags = ["--data-dir", str(base / "data"), "--config-dir", str(config)]
        subprocess.run(cmd + ["install", "--gtk4"] + flags, check=True)
        assert "managed import" in css.read_text()
        subprocess.run(cmd + ["uninstall"] + flags, check=True)
        assert css.read_text() == "/* Existing user style */\n"
        assert (theme / "existing.txt").read_text() == "original theme"
        subprocess.run(cmd + ["install", "--gtk4"] + flags, check=True)
        css.write_text(css.read_text() + "/* Modified after installation */\n")
        subprocess.run(cmd + ["uninstall"] + flags, check=True)
        assert (
            css.read_text()
            == "/* Existing user style */\n/* Modified after installation */\n"
        )
    print("Shell: dynamic accents preserved; installation and rollback passed")
