#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic redaction of the real installed Chrome screenshot.

Follows THEME-PREFERENCES.md: keep the real browser frame and native layout,
cover personal items (and the AI affordances) with matching solid fills, then
adapt the whole image to 1280x800 by a slight stretch — no letterbox bars, no
HTML mockup, no AI redraw.

Coordinates were calibrated for the user's 1080x656 capture: the browser window
occupies x=0..983, y=0..624; the dark strip on the right/bottom is wallpaper.
"""
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r"C:\Users\16704\AppData\Local\CodeBuddyExtension\Data\29778d92-91e1-4369-8953-0334b572f040\VSCode\29778d92-91e1-4369-8953-0334b572f040\history\6cfb7f1180b01726ebbfa63c1a1ebb5b\a3bd5688444547ec8c319bce5b6438f5\assets\image.2a8d5534b2.png")
OUT = ROOT / "store-assets/screenshots/en/screenshot-1-browser.png"

with Image.open(SOURCE) as opened:
    im = opened.convert("RGB")
W, H = im.size
assert (W, H) == (1080, 656), "coordinates below were calibrated for 1080x656: %s" % ((W, H),)
im = im.crop((0, 0, 984, 625))       # drop the wallpaper margins, keep the whole browser frame
d = ImageDraw.Draw(im)

white = im.getpixel((300, 55))      # address bar / search pill: #FFFFFF
page = im.getpixel((100, 300))      # New Tab page: #E7EDF5

# 1) AI Mode chip inside the address bar
d.rectangle((660, 48, 730, 66), fill=white)   # stay inside the pill's flat area
# 2) AI Mode chip inside the search pill
d.rectangle((704, 324, 778, 358), fill=white)
# 3) the two dark AI suggestion cards below the search bar
d.rectangle((288, 378, 692, 430), fill=page)
# This capture has no shortcut captions — leave the three native icons intact.

# Adapt the browser window to 1280x800 by a slight stretch (~1.6% horizontally).
im = im.resize((1280, 800), Image.Resampling.LANCZOS)
OUT.parent.mkdir(parents=True, exist_ok=True)
for attempt in range(5):
    try:
        im.save(OUT)
        break
    except OSError:                  # PIL intermittently fails on this non-ASCII path
        time.sleep(0.35 * (attempt + 1))
else:
    raise OSError("could not save screenshot-1-browser.png")
assert Image.open(OUT).size == (1280, 800)
print("saved:", OUT.relative_to(ROOT), im.size)
