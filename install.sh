#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DATA=${XDG_DATA_HOME:-$HOME/.local/share}
CONFIG=${XDG_CONFIG_HOME:-$HOME/.config}
THEME="$DATA/themes/Quiet"
LEGACY="$DATA/themes/Oxocarbon"
MARKER_NAME=".quiet-theme"
GTK4_CSS="$CONFIG/gtk-4.0/gtk.css"
GTK3_INI="$CONFIG/gtk-3.0/settings.ini"
IMPORT_MARK="/* Quiet Theme: managed import */"
INI_MARK="# Quiet Theme: managed file"

die() {
    echo "$*" >&2
    exit 1
}

has_gsettings() {
    command -v gsettings >/dev/null 2>&1 \
        && gsettings list-keys org.gnome.desktop.interface >/dev/null 2>&1
}

strip_import() {
    [ -f "$GTK4_CSS" ] && [ ! -L "$GTK4_CSS" ] || return 0
    tmp=$(mktemp)
    awk -v mark="$IMPORT_MARK" '
        $0 == mark { skip = 1; next }
        skip == 1 { skip = 0; if ($0 ~ /^@import url\(/) next }
        { print }
    ' "$GTK4_CSS" >"$tmp"
    cat "$tmp" >"$GTK4_CSS"
    rm -f "$tmp"
}

write_ini() {
    mkdir -p "$(dirname "$GTK3_INI")"
    printf '%s\n[Settings]\ngtk-theme-name=Quiet\ngtk-application-prefer-dark-theme=1\n' \
        "$INI_MARK" >"$GTK3_INI"
}

ini_is_ours() {
    [ -f "$GTK3_INI" ] && [ "$(head -n 1 "$GTK3_INI")" = "$INI_MARK" ]
}

install_theme() {
    if [ -f "$DATA/oxocarbon/install.json" ]; then
        die "Old Python installation found. Remove it with the previous version first:
  git checkout 320d84e && python3 scripts/install.py uninstall"
    fi
    if [ -e "$THEME" ] && [ ! -f "$THEME/$MARKER_NAME" ]; then
        die "Refusing to replace an unmanaged theme: $THEME"
    fi
    if [ -L "$GTK4_CSS" ]; then
        die "$GTK4_CSS is a symlink (Home Manager?). Use the Nix module instead: nix/README.md"
    fi

    if [ -f "$LEGACY/$MARKER_NAME" ]; then
        rm -rf "$LEGACY"
        echo "Migrated: removed the previous installation at $LEGACY"
    fi

    rm -rf "$THEME"
    mkdir -p "$THEME"
    cp -R "$ROOT/gtk/." "$THEME/"
    : >"$THEME/$MARKER_NAME"

    mkdir -p "$(dirname "$GTK4_CSS")"
    touch "$GTK4_CSS"
    strip_import
    tmp=$(mktemp)
    {
        echo "$IMPORT_MARK"
        echo "@import url(\"file://$THEME/gtk-4.0/gtk.css\");"
        cat "$GTK4_CSS"
    } >"$tmp"
    cat "$tmp" >"$GTK4_CSS"
    rm -f "$tmp"

    if has_gsettings; then
        gsettings set org.gnome.desktop.interface gtk-theme 'Quiet'
        gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
    fi
    if [ ! -e "$GTK3_INI" ] || ini_is_ours; then
        write_ini
    elif ! grep -q '^gtk-theme-name=Quiet' "$GTK3_INI"; then
        echo "Note: $GTK3_INI exists; set gtk-theme-name=Quiet there if GTK 3 apps ignore the theme."
    fi

    echo "Installed: $THEME"
    echo "Reopen GTK apps to load the theme."
}

uninstall_theme() {
    if [ ! -f "$THEME/$MARKER_NAME" ] && [ ! -f "$LEGACY/$MARKER_NAME" ]; then
        die "No Quiet Theme installation found at $THEME"
    fi

    strip_import
    [ ! -f "$GTK4_CSS" ] || [ -s "$GTK4_CSS" ] || rm -f "$GTK4_CSS"

    if has_gsettings; then
        current=$(gsettings get org.gnome.desktop.interface gtk-theme)
        if [ "$current" = "'Quiet'" ] || [ "$current" = "'Oxocarbon'" ]; then
            gsettings reset org.gnome.desktop.interface gtk-theme
        fi
    fi
    if ini_is_ours; then
        rm -f "$GTK3_INI"
    fi

    [ ! -f "$THEME/$MARKER_NAME" ] || rm -rf "$THEME"
    [ ! -f "$LEGACY/$MARKER_NAME" ] || rm -rf "$LEGACY"
    echo "Removed: $THEME (dark preference left unchanged)"
}

case "${1:-install}" in
    install) install_theme ;;
    uninstall) uninstall_theme ;;
    *) die "Usage: $0 [install|uninstall]" ;;
esac
