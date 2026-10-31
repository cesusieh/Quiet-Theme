# Quiet Theme

*A quiet, dark GNOME theme.*

Solid dark surfaces, native accent colors, comfortable spacing and flat styling for **GNOME Shell 50.x**, GTK 3 and GTK 4/libadwaita. Current version: **0.1.0**. Built and checked with Shell 50.6, GTK 4.22 and libadwaita 1.9.

Read the [English design guidelines](docs/guidelines.md) or the [Portuguese illustrated guide](docs/guidelines.html). Agent instructions are in [docs/agents.md](docs/agents.md).

![Quiet Theme running with real GTK 4/libadwaita widgets](assets/approved-gtk4.png)

The image shows a real sample application, not complete coverage of every application or the Shell.

## Design

The shared canvas is `#161616`; headers and menus use `#262626`; cards and neutral selections use `#393939`. Most corners use 12 px, main Shell menus keep 24 px, and the top bar keeps its native GNOME appearance. Icons use the complete Adwaita set. Controls follow the system accent color; semantic colors and application artwork retain their meaning.

The initial palette came from Ptyxis Oxocarbon Dark. Public branding is **Quiet Theme**; existing `Oxocarbon` identifiers and installation paths remain compatible with earlier installs. Ptyxis should use its built-in **Oxocarbon Dark** palette independently of desktop CSS.

## Build and validate

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

Requires Python 3, PyGObject, GTK 3/4 introspection, GNOME Shell and `/usr/share/gnome-shell/gnome-shell-theme.gresource`. Build against the same Shell resources as the target desktop. The build rejects versions outside 50.x; it needs no Sass, npm or downloads.

Validation checks CSS parsing, dynamic Shell accents, resource references and real installation/rollback cycles in temporary directories. It does not replace visual review across applications.

## Install and remove

Install files only:

```bash
python3 scripts/install.py install
```

To apply Shell/GTK 3 and enable GTK 4 surface overrides, first install and enable GNOME **User Themes**, then run:

```bash
python3 scripts/install.py install --gtk4 --apply
```

Uninstall before reinstalling with different options. GTK 4 imports are added to existing user CSS without replacing it. They affect light applications too, so use the dark appearance preference. Reopen applications to load CSS. If the Shell does not refresh, log out and back into the Wayland session.

```bash
python3 scripts/install.py uninstall
```

Rollback restores earlier files/settings where managed values remain unchanged and preserves later user edits. Installation state is kept under `~/.local/share/oxocarbon/`. Do not move an active installation before removing it.

For an isolated installer check:

```bash
python3 scripts/install.py install --gtk4 --data-dir /tmp/quiet-data --config-dir /tmp/quiet-config
python3 scripts/install.py uninstall --data-dir /tmp/quiet-data --config-dir /tmp/quiet-config
```

## Flatpak GTK applications

After installing the theme:

```bash
python3 scripts/install.py flatpak-enable
# Undo sharing:
python3 scripts/install.py flatpak-disable
```

This adds user-global read-only access to GTK configuration and the installed theme for current/future Flatpaks. It preserves existing CSS and unrelated permissions. Fully close and reopen applications. Runtime versions and app-specific styling can differ; Qt/Electron apps do not become GTK applications. See [Flatpak desktop integration](https://docs.flatpak.org/en/latest/desktop-integration.html#theming).

## Apply approved desktop settings

Design choices live only in the [guidelines](docs/guidelines.md). The helper applies their fixed implementation without reading a form or source preferences file:

```bash
python3 scripts/install.py apply-preferences
python3 scripts/install.py restore-preferences
```

It selects Adwaita icons, deploys generated CSS, disables ArcMenu's own theme override and configures compatible corners/shadows only when the relevant extension is already active. It preserves the native top bar, accent color, fonts, wallpaper and accessibility settings. No extension is installed automatically.

The existing command names and local backup state remain compatible. Complete uninstallation includes settings restoration. Reopen applications after changing CSS/icons.

## Steam / AdwSteamGtk

The optional integration uses AdwSteamGtk's Custom CSS mechanism over Adwaita for Steam:

```bash
python3 scripts/steam.py enable
# After editing src/steam.css:
python3 scripts/steam.py refresh
# Restore earlier CSS and options:
python3 scripts/steam.py disable
```

Existing options and custom CSS are preserved; the official installer reapplies the integration. Restart Steam when convenient. After changing GNOME accent color, refresh the integration. Store/community/profile web content has separate styling limits. Checked with AdwSteamGtk 0.9.0. See [Adwaita for Steam](https://github.com/tkashkin/Adwaita-for-Steam) and [Custom CSS](https://github.com/Foldex/AdwSteamGtk/wiki/Custom-CSS).

## Preview and documentation

```bash
python3 scripts/preview.py
python3 scripts/preview.py --output assets/gtk4-blue.png
python3 scripts/preview.py --accent purple --output assets/gtk4-purple.png
```

The purple variant is local to the sample window; distributed CSS does not fix an accent color. GTK previews require a graphical session.

To open an isolated nested GNOME session:

```bash
toolbox run --container Code python3 scripts/nested.py
```

Requires GNOME Shell 50, Mutter Devkit and `dbus-run-session`. A private D-Bus session and profile under `.preview-session/` keep its configuration separate from the main desktop. Read `.preview-session/nested.log` for diagnostics; use `Alt+F2`, `debugexit` to leave. See the [GNOME nested-session instructions](https://github.com/GNOME/gnome-shell/blob/main/docs/building-and-running.md#running-a-nested-instance).

English Markdown and Portuguese HTML are maintained as separate language editions. `scripts/render-guide.py` refreshes embedded images in the HTML while preserving its Portuguese prose. See the guidelines for optional illustration tools. No PDF is generated.

## Files and licenses

- `docs/`: agent instructions, English rules and Portuguese illustrated guide.
- `src/`: editable styles; `build/`: generated theme and manifest.
- `scripts/`: build, installation, integrations, validation and guide maintenance.
- `assets/`: guide diagrams and real GTK captures.
- `licenses/`: original code [MIT license](licenses/MIT), upstream [LGPL-2.1](licenses/LGPL-2.1) and GNOME Shell package notices.

`scripts/package.py` creates a source/theme archive and checksum in ignored `dist/`. Generated Shell CSS retains its upstream stylesheet license and uses assets from the matching installed GNOME Shell. The package includes the overrides and generator needed to reproduce the modifications.
