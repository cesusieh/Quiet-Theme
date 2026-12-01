#!/bin/sh
# Quiet Theme: install or remove the GTK core for the current user.
# Works on any Wayland/X11 session (Hyprland, GNOME, others).
# Usage: sh install.sh [install|uninstall]
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DATA=${XDG_DATA_HOME:-$HOME/.local/share}
CONFIG=${XDG_CONFIG_HOME:-$HOME/.config}
THEME="$DATA/themes/Oxocarbon"
MARKER="$THEME/.quiet-theme"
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

install_theme() {
    if [ -f "$DATA/oxocarbon/install.json" ]; then
        die "Old Python installation found. Remove it with the previous version first:
  git checkout 320d84e && python3 scripts/install.py uninstall"
    fi
    if [ -e "$THEME" ] && [ ! -f "$MARKER" ]; then
        die "Refusing to replace an unmanaged theme: $THEME"
    fi
    if [ -L "$GTK4_CSS" ]; then
        die "$GTK4_CSS is a symlink (Home Manager?). Use the Nix module instead: nix/README.md"
    fi

    # 1. Theme files (GTK 3 theme + GTK 4 stylesheet).
    rm -rf "$THEME"
    mkdir -p "$THEME"
    cp -R "$ROOT/gtk/." "$THEME/"
    : >"$MARKER"

    # 2. GTK 4/libadwaita ignores gtk-theme: import the surfaces in the user CSS.
    mkdir -p "$(dirname "$GTK4_CSS")"
    touch "$GTK4_CSS"
    if ! grep -qF "$IMPORT_MARK" "$GTK4_CSS"; then
        tmp=$(mktemp)
        {
            echo "$IMPORT_MARK"
            echo "@import url(\"file://$THEME/gtk-4.0/gtk.css\");"
            cat "$GTK4_CSS"
        } >"$tmp"
        cat "$tmp" >"$GTK4_CSS"
        rm -f "$tmp"
    fi

    # 3. GTK 3 theme and dark preference. gsettings needs a running dconf;
    #    settings.ini is the fallback when no settings daemon is available.
    if has_gsettings; then
        gsettings set org.gnome.desktop.interface gtk-theme 'Oxocarbon'
        gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
    fi
    if [ ! -e "$GTK3_INI" ]; then
        mkdir -p "$(dirname "$GTK3_INI")"
        printf '%s\n[Settings]\ngtk-theme-name=Oxocarbon\ngtk-application-prefer-dark-theme=1\n' \
            "$INI_MARK" >"$GTK3_INI"
    elif ! grep -q '^gtk-theme-name=Oxocarbon' "$GTK3_INI"; then
        echo "Note: $GTK3_INI exists; set gtk-theme-name=Oxocarbon there if GTK 3 apps ignore the theme."
    fi

    echo "Installed: $THEME"
    echo "Reopen GTK apps to load the theme."
}

uninstall_theme() {
    [ -f "$MARKER" ] || die "No Quiet Theme installation found at $THEME"

    if [ -f "$GTK4_CSS" ] && [ ! -L "$GTK4_CSS" ]; then
        tmp=$(mktemp)
        # Drop the marker line and the @import line right after it.
        awk -v mark="$IMPORT_MARK" '
            $0 == mark { skip = 1; next }
            skip == 1 { skip = 0; if ($0 ~ /^@import url\(/) next }
            { print }
        ' "$GTK4_CSS" >"$tmp"
        cat "$tmp" >"$GTK4_CSS"
        rm -f "$tmp"
        [ -s "$GTK4_CSS" ] || rm -f "$GTK4_CSS"
    fi

    if has_gsettings \
        && [ "$(gsettings get org.gnome.desktop.interface gtk-theme)" = "'Oxocarbon'" ]; then
        gsettings reset org.gnome.desktop.interface gtk-theme
    fi
    if [ -f "$GTK3_INI" ] && [ "$(head -n 1 "$GTK3_INI")" = "$INI_MARK" ]; then
        rm -f "$GTK3_INI"
    fi

    rm -rf "$THEME"
    echo "Removed: $THEME (dark preference left unchanged)"
}

case "${1:-install}" in
    install) install_theme ;;
    uninstall) uninstall_theme ;;
    *) die "Usage: $0 [install|uninstall]" ;;
esac
