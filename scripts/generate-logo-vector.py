#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cobalt Letter Theme — flat vector logo candidates (SVG, headless Chromium).

Style: **flat** — solid fills only, no gradients, no highlights, no outlines.
Two or three shapes per mark, built around a letterform, a nib or paper, since
the palette itself is named after a letter.

Palette is one cool blue-grey ramp with a slate anchor, so every mark keeps a
slate element next to a pale or mid-blue one and reads on both the dark frame and
the pale page.

Playwright screenshots each SVG cell with omit_background=True (true
transparency); PIL only composes the contact sheets, the inline strip and the
official logo/logo.png exported from SELECTED.
"""
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
os.chdir(str(ROOT))                      # relative paths only (non-ASCII path safety)

SIZE = 128
CELL = 512
PREVIEW = 256
SELECTED = "04"
CAND_DIR = Path("logo/candidates")
LOGO_OUT = Path("logo/logo.png")

with open("manifest.json", "r", encoding="utf-8") as f:
    _m = json.load(f)
_C = _m["theme"]["colors"]


def hx(vals):
    return "#%02X%02X%02X" % tuple(vals)


SLATE = hx(_C["frame"])                        # #2F4359
PALE = hx(_C["ntp_background"])                # #E7EDF5
MIST = hx(_C["toolbar"])                       # #C4D2E1
COBALT = hx(_C["button_background"])           # #93AECE
INK = hx(_C["ntp_text"])                       # #2F4359
DEEP = hx(_C["ntp_link"])                      # #3E5B85


def svg_open(body, defs=""):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
            'viewBox="0 0 256 256">%s<g transform="translate(128 128) scale(0.94) '
            'translate(-128 -128)">%s</g></svg>' % (CELL, CELL, defs, body))


def circle(cx, cy, r, fill):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy, r, fill)


def rrect(x, y, w, h, r, fill):
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>'
            % (x, y, w, h, r, fill))


def letter_c(cx, cy, outer, inner, fill, gap=34):
    """A flat C: pale annulus with a slate wedge closing the right side."""
    return (circle(cx, cy, outer, fill) + circle(cx, cy, inner, SLATE) +
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>'
            % (cx, cy - gap / 2, outer + 4, gap, SLATE))


# ------------------------------------------------------------------ candidates
SVG_01 = svg_open("""
%s
%s
""" % (circle(128, 128, 96, SLATE),
       letter_c(128, 128, 62, 38, PALE)))

SVG_02 = svg_open("""
%s
%s
%s
""" % (circle(128, 128, 96, COBALT),
       letter_c(128, 124, 58, 35, PALE),
       circle(176, 186, 14, SLATE)))

SVG_03 = svg_open("""
%s
%s
%s
""" % ('<path d="M128 216 C104 190 90 160 90 124 V72 H166 V124 C166 160 152 190 128 216 Z" fill="%s"/>' % SLATE,
       circle(128, 132, 15, PALE),
       rrect(124, 132, 8, 62, 4, PALE)))

SVG_04 = svg_open("""
%s
%s
%s
""" % (rrect(48, 76, 160, 108, 12, COBALT),
       '<path d="M48 88 L128 146 L208 88 V100 L128 158 L48 100 Z" fill="%s"/>' % SLATE,
       circle(128, 158, 18, PALE)))

SVG_05 = svg_open("""
%s
%s
%s
%s
""" % (circle(128, 128, 96, SLATE),
       rrect(76, 88, 104, 16, 8, PALE),
       rrect(76, 120, 80, 16, 8, COBALT),
       rrect(76, 152, 96, 16, 8, PALE)))

SVG_06 = svg_open("""
%s
%s
%s
""" % (rrect(62, 56, 132, 148, 10, MIST),
       '<path d="M194 56 L194 100 L150 56 Z" fill="%s"/>' % SLATE,
       rrect(86, 128, 84, 14, 7, SLATE)))

CANDIDATES = [
    ("01", "letter-c", "A pale C on a slate disc — the palette's namesake", SVG_01),
    ("02", "monogram", "C on cobalt with a slate dot", SVG_02),
    ("03", "pen-mark", "Slate nib shape with a pale core", SVG_03),
    ("04", "envelope", "Cobalt envelope with a slate flap", SVG_04),
    ("05", "ledger", "Three text bars on slate — most graphic", SVG_05),
    ("06", "folio", "Mist sheet with a folded slate corner", SVG_06),
]


def font(size, bold=False):
    for name in (("segoeuib.ttf", "seguisb.ttf") if bold else ("segoeui.ttf", "segoeuisl.ttf")):
        p = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_cells():
    cells = "".join('<div id="cell%s" style="width:%dpx;height:%dpx">%s</div>' % (num, CELL, CELL, svg)
                    for num, _n, _d, svg in CANDIDATES)
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>'
            'html,body{margin:0;padding:0;background:transparent}'
            '#grid{display:flex;flex-wrap:wrap;width:%dpx}div[id^=cell]{display:block}'
            '</style></head><body><div id="grid">%s</div></body></html>' % (CELL * 3, cells))
    out = {}
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            # bundled headless shell may be missing after a Playwright update
            b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": CELL * 3, "height": CELL * 2})
        pg.set_content(html)
        for num, name, _d, _svg in CANDIDATES:
            path = CAND_DIR / ("%s-%s.png" % (num, name))
            pg.locator("#cell" + num).screenshot(path=str(path), omit_background=True)
            img = Image.open(path).convert("RGBA").resize((PREVIEW, PREVIEW), Image.LANCZOS)
            img.save(path)
            bbox = img.split()[3].getbbox()
            assert bbox, "candidate %s rendered empty" % name
            assert bbox[0] > 6 and bbox[1] > 6 and bbox[2] < PREVIEW - 6 and bbox[3] < PREVIEW - 6, \
                "candidate %s touches the canvas edge: %s" % (name, bbox)
            out[num] = img
            print("candidate %s %s -> alpha bbox %s" % (num, name, bbox))
        b.close()
    return out


def contact_sheet(rendered, bg, txt, sub, path, title):
    cols, rows = 3, 2
    cw, ch = 384, 374
    gap, margin = 28, 40
    W = margin * 2 + cols * cw + (cols - 1) * gap
    H = margin * 2 + 34 + rows * ch + (rows - 1) * gap
    sheet = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(sheet)
    f_title, f_name, f_desc, f_file = font(24, True), font(21, True), font(15), font(14)
    d.text((margin, margin), title, font=f_title, fill=txt)
    y0 = margin + 34
    for i, (num, name, desc, _svg) in enumerate(CANDIDATES):
        r, c = divmod(i, cols)
        x = margin + c * (cw + gap)
        y = y0 + r * (ch + gap)
        big = rendered[num].resize((220, 220), Image.LANCZOS)
        sheet.paste(big, (x + (cw - 220) // 2, y + 14), big)
        d.text((x + 18, y + 250), "%s · %s" % (num, name), font=f_name, fill=txt)
        d.text((x + 18, y + 280), desc, font=f_desc, fill=sub)
        thumb = rendered[num].resize((32, 32), Image.LANCZOS)
        sheet.paste(thumb, (x + 18, y + 330), thumb)
        d.text((x + 60, y + 339), "%s.png  256x256" % name, font=f_file, fill=sub)
        assert y + 300 <= y + 322, "text block collides with the thumbnail row"
    sheet.save(path)
    print("saved:", path, sheet.size)


def inline_strip(rendered, path):
    n, cell, gap, margin = len(CANDIDATES), 108, 22, 30
    W = margin * 2 + n * cell + (n - 1) * gap
    H = margin * 2 + cell + 30
    strip = Image.new("RGB", (W, H), PALE)
    d = ImageDraw.Draw(strip)
    f = font(15, True)
    for i, (num, _n, _d, _s) in enumerate(CANDIDATES):
        x = margin + i * (cell + gap)
        img = rendered[num].resize((cell, cell), Image.LANCZOS)
        strip.paste(img, (x, margin), img)
        d.text((x + cell // 2 - 8, margin + cell + 8), num, font=f, fill=SLATE)
    strip.save(path)
    print("saved:", path, strip.size)


def main():
    CAND_DIR.mkdir(parents=True, exist_ok=True)
    rendered = render_cells()
    contact_sheet(rendered, PALE, SLATE, (110, 124, 145),
                  CAND_DIR / "contact-light.png", "Cobalt Letter — flat candidates (mist)")
    contact_sheet(rendered, SLATE, PALE, (170, 186, 205),
                  CAND_DIR / "contact-dark.png", "Cobalt Letter — candidates on the slate frame")
    inline_strip(rendered, CAND_DIR / "inline-strip.png")
    sel = [c for c in CANDIDATES if c[0] == SELECTED][0]
    icon = rendered[sel[0]].resize((SIZE, SIZE), Image.LANCZOS)
    icon.save(LOGO_OUT)
    print("official icon from SELECTED=%s (%s):" % (sel[0], sel[1]), LOGO_OUT, icon.size)


if __name__ == "__main__":
    main()
