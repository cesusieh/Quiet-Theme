#!/usr/bin/env python3
"""Render code-native guide diagrams. Optional dependency: Playwright + Chromium."""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/guide-figures"
OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(
        viewport={"width": 1200, "height": 1000},
        device_scale_factor=1,
        reduced_motion="reduce",
    )
    page.goto((ROOT / "assets/guide-figures.html").as_uri())
    for name in ("surfaces", "radius", "controls", "panel", "media", "volume"):
        page.locator("#" + name).screenshot(path=str(OUT / (name + ".png")))
        print(OUT / (name + ".png"))
    browser.close()
