# Quiet Theme

Read `docs/guidelines.md` before visual changes. It is the sole source of approved design decisions; no source preferences file is used. The illustrated reader version is `docs/guidelines.html`.

The project is organized in modules. `gtk/` is the core and is itself the installable theme folder (`index.theme`, `gtk-3.0/`, `gtk-4.0/`); edit it directly, there is no build step. Optional modules live in their own folders, each with a README: `gnome/` (GNOME Shell stylesheet and its generator), `nix/` (package and Home Manager module), `steam/` and `flatpak/`. The core must keep working without any optional module, on any desktop (Hyprland included).

Keep scripts to a minimum. `install.sh` installs the core; `gnome/build.py` exists only because the Shell stylesheet is derived from the installed GNOME Shell. Prefer documented commands in a module README over new scripts. Do not commit generated Shell CSS.

The public name is Quiet Theme. Existing `Oxocarbon` identifiers and installation paths remain for compatibility; do not replace them globally when editing branding.

Documentation is HTML for readers and `docs/guidelines.md` for agents. Do not generate or distribute PDFs. Keep README.md, module READMEs and the illustrated HTML in Portuguese; maintain docs/agents.md and docs/guidelines.md in English. Update both editions when rules change.

Run commands from the repository root. Keep only README.md, install.sh and the Nix entrypoints flake.nix and flake.lock as visible root files; project licenses belong in licenses/. docs/ contains only agents.md, guidelines.md and guidelines.html.

Check shell scripts with `sh -n install.sh` and test install/uninstall with a temporary `HOME`. Python style: four-space indentation, formatted with `black`. Keep formatting changes separate from behavior changes.
