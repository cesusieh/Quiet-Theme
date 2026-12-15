# Quiet Theme

Read `docs/guidelines.md` before visual changes. It is the sole source of approved design decisions; no source preferences file is used.

The project is organized in modules. `gtk/` is the core and is itself the installable theme folder (`index.theme`, `gtk-3.0/`, `gtk-4.0/`); edit it directly, there is no build step. Optional modules live in their own folders, each with a README: `gnome/` (GNOME Shell stylesheet and its generator), `nix/` (package and Home Manager module), `noctalia/` (Noctalia palette) and `steam/`. Flatpak setup is a README section, not a module. The core must keep working without any optional module, on any desktop (Hyprland included).

Keep scripts to a minimum. `install.sh` installs the core; `gnome/build.py` exists only because the Shell stylesheet is derived from the installed GNOME Shell. Prefer documented commands in a module README over new scripts. Do not commit generated Shell CSS.

The public name is Quiet Theme and the theme identifier is `Quiet` (`~/.local/share/themes/Quiet`, `gtk-theme 'Quiet'`). `Oxocarbon` was the identifier up to 0.2.0; in code it appears only in the install.sh migration and must not be reintroduced elsewhere. Hyprland 0.57+ is configured in Lua (`hyprland.lua`); write Hyprland examples in that syntax.

Do not write comments in code (CSS, shell, Python, Nix); explain behavior in the READMEs or docs/guidelines.md instead. Markers written into user files by install.sh are data, not comments, and must stay.

Do not add images, generated documentation or PDFs. The Frio luminoso palette for non-GTK apps lives only in docs/guidelines.md section 2.5; do not apply it to GTK, Steam or GNOME Shell and do not add per-app configuration files for it. The approved exception is the `noctalia/` module. Keep README.md and module READMEs in Portuguese; maintain docs/agents.md and docs/guidelines.md in English.

Run commands from the repository root. Keep only README.md, install.sh and the Nix entrypoints flake.nix and flake.lock as visible root files; project licenses belong in licenses/. docs/ contains only agents.md and guidelines.md.

Check shell scripts with `sh -n install.sh` and test install/uninstall with a temporary `HOME`. Python style: four-space indentation, formatted with `black`. Keep formatting changes separate from behavior changes.
