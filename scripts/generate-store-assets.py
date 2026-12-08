#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Store screenshot #2 + promo tiles for Cobalt Letter (THEME-PREFERENCES.md).

The real-browser screenshot is preserved as-is; only the introduction and promo
tiles are rendered here. Their background is a warm linen #F0EAE2 — outside the
blue palette and clearly distinct from every swatch.
"""
import base64
import time
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "store-assets"
BG = "#F0EAE2"          # deliberately not one of the five palette tones
INK = "#2F4359"
PALE = "#E7EDF5"


def embedded(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


logo = embedded(ROOT / "logo/logo.png")
native = embedded(OUT / "screenshots/en/screenshot-1-browser.png")

css = """
*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#2F4359}
h1{font-family:Georgia,serif;font-weight:normal}
.kicker{font-size:11px;letter-spacing:3px}
.intro{width:1280px;height:800px;background:#F0EAE2;padding:58px 66px;position:relative}
.intro>img{position:absolute;right:66px;top:58px;width:104px;height:104px}
.intro h1{font-size:55px;margin:22px 0 12px}
.intro .sub{font-size:22px;margin:0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:36px}
.tile{height:180px;border-radius:18px;padding:26px;display:flex;flex-direction:column;justify-content:end}
.tile b{font-size:25px}.tile span{font-size:15px;margin-top:12px}
.foot{font-size:15px;margin-top:28px}
.small{width:440px;height:280px;background:#F0EAE2;display:flex;align-items:center;justify-content:center;text-align:center;padding-bottom:22px}
.small img{width:88px;height:88px;display:block;margin:0 auto 12px}
.small h1{font-size:29px;margin:0 0 14px}.small p{font-size:13px;margin:0 0 20px}
.wide{width:1400px;height:560px;background:#F0EAE2;display:flex;align-items:center;justify-content:center;gap:46px;padding:34px 46px}
.copy{width:390px;flex:none}
.copy img{width:100px;height:100px;display:block;margin-bottom:6px}
.copy h1{font-size:54px;line-height:1.05;margin:12px 0 20px}
.copy p{font-size:19px;line-height:1.5;margin:0 0 24px}
.preview{width:840px;flex:none;line-height:0}
.preview img{width:840px;height:525px;display:block;object-fit:cover}
"""

palette = [
    ("Slate", "#2F4359", "Window frame & ink", "#E7EDF5"),
    ("Mist", "#E7EDF5", "New Tab page", "#2F4359"),
    ("Grey Blue", "#C4D2E1", "Toolbar", "#2F4359"),
    ("Cobalt", "#93AECE", "Buttons", "#2F4359"),
]
tiles = "".join(
    '<div class="tile" style="background:%s;color:%s"><b>%s</b><span>%s · %s</span></div>'
    % (hexv, ink, name, hexv, role) for name, hexv, role, ink in palette
)
intro = (
    '<div class="intro"><img src="%s"><div class="kicker">A QUIET COBALT MOMENT</div>'
    '<h1>Cobalt Letter Theme</h1><p class="sub">Cool grey-blue, one slate anchor, nothing extra.</p>'
    '<div class="grid">%s</div>'
    '<p class="foot">Native Chrome interface · Solid colors · No permissions required</p></div>'
) % (logo, tiles)
small = (
    '<div class="small"><div><img src="%s"><h1>Cobalt Letter</h1>'
    '<p>A quieter shade of blue.</p><div class="kicker">CHROME THEME</div></div></div>'
) % logo
wide = (
    '<div class="wide"><div class="copy"><img src="%s"><h1>Cobalt<br>Letter</h1>'
    '<p>Deep slate. Cool grey-blue.<br>A quieter Chrome.</p>'
    '<div class="kicker">CHROME THEME</div></div>'
    '<div class="preview"><img src="%s"></div></div>'
) % (logo, native)

jobs = [
    ("screenshot-2-introduction", 1280, 800, intro, "screenshots/en/screenshot-2-introduction.png"),
    ("promo-440x280", 440, 280, small, "promo/440x280.png"),
    ("promo-1400x560", 1400, 560, wide, "promo/1400x560.png"),
]

with sync_playwright() as p:
    engine = p.chromium.launch(headless=True, executable_path=str(
        Path.home() / "AppData/Local/ms-playwright/chromium-1248/chrome-win64/chrome.exe"))
    page = engine.new_page(device_scale_factor=1)
    for name, w, h, body, dest in jobs:
        html = '<html lang="en"><meta charset="utf-8"><style>' + css + "</style><body>" + body + "</body></html>"
        ref = OUT / "references" / (name + ".html")
        ref.parent.mkdir(parents=True, exist_ok=True)
        ref.write_text(html, encoding="utf-8")
        target = OUT / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        page.set_viewport_size({"width": w, "height": h})
        page.set_content(html)
        page.evaluate("document.fonts.ready")
        if name == "screenshot-2-introduction":
            assert page.locator(".intro").evaluate("(el)=>el.scrollHeight<=el.clientHeight")
        page.screenshot(path=str(target))
        for attempt in range(5):
            if Image.open(target).size == (w, h):
                break
            time.sleep(0.3)
        assert Image.open(target).size == (w, h)
        print("rendered:", target.relative_to(ROOT))
    engine.close()
