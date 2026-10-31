#!/usr/bin/env python3
"""Render actual libadwaita widgets; use Broadway for an isolated display."""

from pathlib import Path
import argparse
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, Gdk, GLib, Gsk

ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path)
parser.add_argument("--accent", choices=["blue", "purple"], default="blue")
args = parser.parse_args()
app = Adw.Application(application_id="io.github.oxocarbon.Preview")
errors = []


def activate(app):
    Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.FORCE_DARK)
    provider = Gtk.CssProvider()
    provider.connect("parsing-error", lambda p, s, e: errors.append(str(e)))
    provider.load_from_path(str(ROOT / "src/gtk4.css"))
    Gtk.StyleContext.add_provider_for_display(
        Gdk.Display.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_USER
    )
    # Preview-only accent simulation. Distributed theme never sets accent values.
    if args.accent == "purple":
        accent = Gtk.CssProvider()
        accent.load_from_string(
            ":root { --accent-bg-color: #9141ac; --accent-color: #fba7ff; --accent-fg-color: #ffffff; }"
        )
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), accent, 801
        )
    win = Adw.ApplicationWindow(
        application=app,
        title="Quiet Theme • prévia GTK 4",
        default_width=1040,
        default_height=740,
    )
    toolbar = Adw.ToolbarView()
    header = Adw.HeaderBar()
    header.set_title_widget(
        Adw.WindowTitle(title="Quiet Theme", subtitle="GNOME · Dark surfaces")
    )
    toolbar.add_top_bar(header)
    split = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
    sidebar = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
    sidebar.set_size_request(220, -1)
    sidebar.add_css_class("view")
    sidebar.set_margin_top(0)
    for text, icon in [
        ("Início", "user-home-symbolic"),
        ("Documentos", "folder-documents-symbolic"),
        ("Downloads", "folder-download-symbolic"),
        ("Música", "folder-music-symbolic"),
    ]:
        row = Gtk.Box(
            spacing=12, margin_start=20, margin_end=20, margin_top=16, margin_bottom=8
        )
        row.append(Gtk.Image.new_from_icon_name(icon))
        row.append(Gtk.Label(label=text))
        sidebar.append(row)
    split.append(sidebar)
    body = Gtk.Box(
        orientation=Gtk.Orientation.VERTICAL,
        spacing=24,
        hexpand=True,
        margin_start=36,
        margin_end=36,
        margin_top=32,
        margin_bottom=32,
    )
    title = Gtk.Label(label="Silêncio visual. Foco no conteúdo.", xalign=0)
    title.add_css_class("title-1")
    body.append(title)
    sub = Gtk.Label(
        label="Superfícies Quiet Theme, controles nativos do GNOME.", xalign=0
    )
    sub.add_css_class("dim-label")
    body.append(sub)
    group = Adw.PreferencesGroup(
        title="Aparência", description="A cor de destaque continua seguindo o sistema."
    )
    row = Adw.SwitchRow(
        title="Modo escuro", subtitle="Canvas #161616 · Surface #262626", active=True
    )
    group.add(row)
    group.add(
        Adw.SwitchRow(
            title="Notificações silenciosas",
            subtitle="Uma opção inativa para comparar os estados",
        )
    )
    disabled = Adw.SwitchRow(title="Controle indisponível", sensitive=False)
    group.add(disabled)
    body.append(group)
    controls = Gtk.Box(spacing=12)
    for text, cls in [
        ("Aplicar", "suggested-action"),
        ("Restaurar", ""),
        ("Indisponível", ""),
    ]:
        button = Gtk.Button(label=text)
        if cls:
            button.add_css_class(cls)
        if text == "Indisponível":
            button.set_sensitive(False)
        controls.append(button)
    body.append(controls)
    entry = Gtk.SearchEntry(placeholder_text="Buscar arquivos…")
    body.append(entry)
    scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 100, 1)
    scale.set_value(64)
    scale.set_draw_value(False)
    body.append(scale)
    card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10, margin_top=8)
    card.add_css_class("card")
    for text in [
        "Ptyxis / Oxocarbon Dark",
        "$ git status",
        "Na branch main",
        "Nada para enviar. Tudo em ordem.",
    ]:
        label = Gtk.Label(
            label=text,
            xalign=0,
            margin_start=20,
            margin_end=20,
            margin_top=8,
            margin_bottom=8,
        )
        label.add_css_class("monospace")
        card.append(label)
    body.append(card)
    split.append(body)
    toolbar.set_content(split)
    win.set_content(toolbar)
    win.present()
    entry.grab_focus()

    def capture():
        if errors:
            print("\n".join(errors))
            app.quit()
            return False
        if args.output:
            paintable = Gtk.WidgetPaintable.new(win)
            snapshot = Gtk.Snapshot()
            paintable.snapshot(snapshot, win.get_width(), win.get_height())
            node = snapshot.to_node()
            renderer = Gsk.Renderer.new_for_surface(win.get_surface())
            texture = renderer.render_texture(node, None)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            texture.save_to_png(str(args.output))
            renderer.unrealize()
            print(args.output)
            app.quit()
        return False

    GLib.timeout_add(1500, capture)


app.connect("activate", activate)
app.run([])
if errors:
    raise SystemExit(1)
