#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic redaction of the real installed Chrome screenshot.

Follows THEME-PREFERENCES.md: keep the real browser frame and native layout,
cover personal items with matching solid fills, copy each avatar row from a
clean neighbour, then adapt the whole image to 1280x800 by a slight stretch
(no letterbox bars, no cropping of the frame). No HTML mockup, no AI redraw.
"""
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r"C:\Users\16704\AppData\Local\CodeBuddyExtension\Data\29778d92-91e1-4369-8953-0334b572f040\VSCode\29778d92-91e1-4369-8953-0334b572f040\history\6cfb7f1180b01726ebbfa63c1a1ebb5b\a3bd5688444547ec8c319bce5b6438f5\assets\image.da8e88340d.png")
OUT = ROOT / "store-assets/screenshots/en/screenshot-1-browser.png"

with Image.open(SOURCE) as opened:
    im = opened.convert("RGB")
W, H = im.size
assert (W, H) == (1080, 643), "coordinates below were calibrated for 1080x643: %s" % ((W, H),)
d = ImageDraw.Draw(im)

tab = im.getpixel((400, 10))      # #2F4359
bar = im.getpixel((730, 80))      # #C4D2E1 — a clean spot; (300,80) sits on a bookmark label
page = im.getpixel((200, 300))    # #E7EDF5

# 1) second tab ("Ask Gemini") — keep only the New Tab tab and window controls
d.rectangle((840, 0, 974, 30), fill=tab)
d.line((840, 31, 974, 31), fill=im.getpixel((900, 31)))  # keep the 1px antialiased edge
# 2) extension icons in the toolbar, up to the separator before the profile
d.rectangle((836, 36, 1000, 62), fill=bar)
d.rectangle((1020, 36, 1057, 62), fill=bar)   # right-side extension avatar; keep the three-dot menu
# 3) bookmark names/icons, keeping the apps-grid button at the far left
d.rectangle((28, 66, 734, 96), fill=bar)
# 4) profile avatar: copy each row from a clean neighbour so the page tone
#    (which varies by row) never shows a rectangular patch
for y in range(108, 142):
    clean = im.getpixel((1030, y))
    d.line((1030, y, 1076, y), fill=clean)
# 5) shortcut captions only — the three circular icons stay untouched
d.rectangle((408, 540, 690, 558), fill=page)

# Adapt the full frame to 1280x800 without bars or cropping.
im = im.resize((1280, 800), Image.Resampling.LANCZOS)
OUT.parent.mkdir(parents=True, exist_ok=True)
for attempt in range(5):
    try:
        im.save(OUT)
        break
    except OSError:                # PIL intermittently fails on this non-ASCII path
        time.sleep(0.35 * (attempt + 1))
else:
    raise OSError("could not save screenshot-1-browser.png")
assert Image.open(OUT).size == (1280, 800)
print("saved:", OUT.relative_to(ROOT), im.size)
