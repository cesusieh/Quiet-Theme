#!/usr/bin/env python3
"""Package the generated theme together with editable sources and provenance."""
from pathlib import Path
import hashlib
import tarfile
ROOT=Path(__file__).resolve().parent.parent
out=ROOT/'dist/quiet-theme-0.1.0.tar.gz'
out.parent.mkdir(exist_ok=True)
with tarfile.open(out,'w:gz') as archive:
    for name in ['build/Oxocarbon','preferences','build/manifest.json','src','scripts','wallpapers','preview/design.svg','preview/design.png','licenses','LICENSE','README.md','GUIDELINES.md','preview/oxocarbon-guidelines.html','preview/approved-gtk4.png','preview/guide-figures.html','preview/guide-figures','VALIDATION.md','gnome-oxocarbon-ptyxis-tema.md']:
        path=ROOT/name
        paths=sorted(path.rglob('*')) if path.is_dir() else [path]
        for f in paths:
            if f.is_file() and '__pycache__' not in f.parts:
                archive.add(f,arcname='quiet-theme-0.1.0/'+str(f.relative_to(ROOT)))
checksum=hashlib.sha256(out.read_bytes()).hexdigest()
(out.parent/'SHA256SUMS').write_text(f'{checksum}  {out.name}\n')
print(out)
