#!/usr/bin/env python3
"""Capture a real GTK4 context menu with sections, disabled actions and shortcuts."""

from pathlib import Path
import argparse
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, Gio, Gdk, Gsk, GLib

ROOT = Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser()
p.add_argument(
    "--output", type=Path, default=ROOT / "assets/guide-figures/context-menu.png"
)
args = p.parse_args()
app = Adw.Application(
    application_id="io.github.oxocarbon.MenuPreview",
    flags=Gio.ApplicationFlags.NON_UNIQUE,
)
errors = []


def activate(app):
    Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.FORCE_DARK)
    provider = Gtk.CssProvider()
    provider.connect("parsing-error", lambda p, s, e: errors.append(str(e)))
    provider.load_from_path(str(ROOT / "src/gtk4.css"))
    Gtk.StyleContext.add_provider_for_display(
        Gdk.Display.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_USER
    )
    menu = Gio.Menu()
    sections = [
        [("search", "Pesquisar…", "<Control>f")],
        [
            ("copy", "Copiar", "<Control><Shift>c"),
            ("paste", "Colar", "<Control><Shift>v"),
        ],
        [
            ("selectall", "Selecionar tudo", "<Control><Shift>a"),
            ("selectnone", "Selecionar nada", None),
        ],
        [("readonly", "Somente leitura", None)],
        [("reset", "Redefinir", None), ("clear", "Redefinir e limpar", None)],
        [("title", "Definir título", None)],
        [("inspect", "Inspecionar terminal", None)],
    ]
    for entries in sections:
        section = Gio.Menu()
        for name, label, accel in entries:
            action = Gio.SimpleAction.new(name, None)
            action.set_enabled(name not in ("copy", "paste"))
            action.connect("activate", lambda *_: None)
            app.add_action(action)
            section.append(label, "app." + name)
            if accel:
                app.set_accels_for_action("app." + name, [accel])
        menu.append_section(None, section)
    window = Adw.ApplicationWindow(
        application=app,
        title="Oxocarbon · teste de menu",
        default_width=500,
        default_height=640,
    )
    box = Gtk.Box(
        orientation=Gtk.Orientation.VERTICAL,
        halign=Gtk.Align.CENTER,
        valign=Gtk.Align.CENTER,
    )
    button = Gtk.MenuButton(label="Abrir menu", menu_model=menu)
    box.append(button)
    window.set_content(box)
    window.present()

    def capture():
        popover = button.get_popover()
        widget = popover.get_child().get_parent()
        paintable = Gtk.WidgetPaintable.new(widget)
        snapshot = Gtk.Snapshot()
        paintable.snapshot(snapshot, widget.get_width(), widget.get_height())
        node = snapshot.to_node()
        renderer = Gsk.Renderer.new_for_surface(window.get_surface())
        texture = renderer.render_texture(node, None)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        texture.save_to_png(str(args.output))
        renderer.unrealize()
        print(args.output)
        app.quit()
        return False

    def show_menu():
        button.popup()
        GLib.timeout_add(600, capture)
        return False

    GLib.timeout_add(600, show_menu)


app.connect("activate", activate)
app.run([])
if errors:
    raise SystemExit("\n".join(errors))
