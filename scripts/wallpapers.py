#!/usr/bin/env python3
"""Generate resolution-independent, code-native geometric wallpapers."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
for name,accent in [('neutral','#6f6f6f'),('blue','#33b1ff')]:
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="3840" height="2160" viewBox="0 0 3840 2160">
<title>Oxocarbon — {name}</title>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#262626"/><stop offset="1" stop-color="#161616"/></linearGradient></defs>
<rect width="3840" height="2160" fill="#161616"/>
<path d="M1580 2160 2830 0H3840V2160Z" fill="url(#g)"/>
<path d="M2140 2160 3390 0" stroke="#393939" stroke-width="2"/>
<path d="M2212 2040 2400 1715" stroke="{accent}" stroke-width="4"/>
<path d="M2760 2160 3840 290" stroke="#262626" stroke-width="2"/>
</svg>'''
    (ROOT/f'wallpapers/oxocarbon-{name}.svg').write_text(svg)
