# Quiet Theme

Read `docs/guidelines.md` before visual changes. It is the sole source of approved design decisions; no source preferences file is used. The illustrated reader version is `docs/guidelines.html`.

Edit theme sources under `src/`, then run `python3 scripts/build.py` and the relevant checks in `python3 scripts/validate.py`. `build/` contains generated installable resources.

The public name is Quiet Theme. Existing `Oxocarbon` identifiers, app IDs and installation paths remain for compatibility; do not replace them globally when editing branding. The Ptyxis palette is still named Oxocarbon Dark.

Documentation is HTML for readers and `docs/guidelines.md` for agents. Do not generate or distribute PDFs. Keep README.md and the illustrated HTML in Portuguese; maintain docs/agents.md and docs/guidelines.md in English. Update both editions when rules change. scripts/render-guide.py only refreshes embedded images; it must preserve Portuguese prose.

Run commands from the repository root. Keep only README.md and the Nix entrypoints flake.nix and flake.lock as visible root files; project licenses belong in licenses/. Nix package and module implementations belong in nix/. docs/ contains only agents.md, guidelines.md and guidelines.html. Guide illustration sources and captures belong in assets/.

Python style: use four-space indentation, spaces around operators, one statement per line and blank lines between logical blocks. Format scripts with `black scripts` before committing. Keep formatting changes separate from behavior changes.
