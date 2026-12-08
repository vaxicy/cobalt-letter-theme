<p align="center">
  <img src="logo/logo.png" width="128" alt="Cobalt Letter Theme logo">
</p>

<h1 align="center">Cobalt Letter Theme</h1>

<p align="center">
  A minimal, moody Chrome theme in cobalt, cool grey-blue and a slate anchor.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/manifest-v3-2f4359" alt="Manifest V3">
  <img src="https://img.shields.io/badge/version-1.0.0-c4d2e1" alt="Version 1.0.0">
  <img src="https://img.shields.io/badge/colors-only-e7edf5" alt="Solid colors">
  <img src="https://img.shields.io/badge/license-non--commercial-93aece" alt="Non-commercial license">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/vaxicy/cobalt-letter-theme/main/store-assets/promo/1400x560.png" alt="Cobalt Letter Theme promo" width="700">
</p>

## Overview

Cobalt Letter is a quiet, moody window into a grey-blue afternoon: a deep slate frame, a cool grey-blue toolbar, and a misty blue New Tab Page. One letterform icon, four tones, nothing extra.

## Design Concept

The palette is one cool blue-grey ramp. The two mid tones look close on paper but behave very differently under text:

| Color | Hex | RGB | Role |
|---|---|---|---|
| Slate | `#2F4359` | 47, 67, 89 | Frame, text, icons |
| Mist | `#E7EDF5` | 231, 237, 245 | New Tab page |
| Grey Blue | `#C4D2E1` | 196, 210, 225 | Toolbar |
| Cobalt | `#93AECE` | 147, 174, 206 | Buttons |
| Deep Slate Blue | `#3E5B85` | 62, 91, 133 | Links |

Three choices keep it legible:

1. **Dark frame, light page** — blush-light ink `#E7EDF5` on `#2F4359` reaches 8.6:1, and deep slate ink on the page does the same.
2. **The toolbar skips the middle** — `#C4D2E1` holds deep-slate text at 6.6:1; `#93AECE` would only reach 4.4:1 and `#55749A` just 2.1:1.
3. **Links go deeper, not brighter** — `#3E5B85` clears 5.9:1 on the page, while the prettier mid-blue `#55749A` falls short at 4.1:1.

## Features

- Pure color, no wallpaper, no textures, no gradients
- Deep slate frame with a cool grey-blue toolbar
- Slate ink on a misty page — roughly 8.6:1 contrast
- Cobalt buttons and a deeper slate-blue for links
- Transparent 128×128 envelope icon
- No scripts, no permissions, no data collection

## Screenshots

| Browser | Introduction |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/vaxicy/cobalt-letter-theme/main/store-assets/screenshots/en/screenshot-1-browser.png" width="420" alt="Cobalt Letter new tab"> | <img src="https://raw.githubusercontent.com/vaxicy/cobalt-letter-theme/main/store-assets/screenshots/en/screenshot-2-introduction.png" width="420" alt="Cobalt Letter palette"> |

The first screenshot is the real installed Chrome window. The AI Mode chips in the address bar and search pill, the two AI suggestion cards and other non-theme overlays are covered with matching colours, while the browser frame, address bar, native new-tab layout and the three shortcut icons stay untouched. The Google Doodle is preserved exactly as Chrome rendered it.

## Installation

### Load unpacked (development)

1. Download or clone this repository.
2. Open `chrome://extensions` in Chrome.
3. Enable **Developer mode** in the top right.
4. Click **Load unpacked** and select this folder (`cobalt-letter-theme`).
5. The theme is active immediately.

### Package for the Chrome Web Store

The upload zip contains `manifest.json` and `logo/logo.png`:

```
cobalt-letter-theme-1.0.0.zip
```

## Store listing copy

Suggested description:

> Cobalt Letter is a minimal, moody Chrome theme with a deep slate frame, a cool grey-blue toolbar and a misty blue New Tab Page. Slate ink keeps every tab, bookmark and toolbar icon readable, with cobalt buttons and a deeper slate-blue for links. Solid colors only, no wallpaper.

## Project structure

| File | Purpose |
|---|---|
| `manifest.json` | Theme definition (inlined `theme` field, solid colors only) |
| `logo/logo.png` | 128×128 transparent store icon — a cobalt envelope with a slate flap |
| `store-assets/screenshots/en/screenshot-1-browser.png` | Redacted real-browser screenshot (1280×800) |
| `store-assets/screenshots/en/screenshot-2-introduction.png` | Palette introduction (1280×800) |
| `store-assets/promo/1400x560.png` | Marquee promo tile |
| `store-assets/promo/440x280.png` | Small promo tile |
| `scripts/generate-logo-vector.py` | Render logo candidates and export the 128×128 icon |
| `scripts/prepare-native-screenshot.py` | Deterministic redaction of the real screenshot |
| `scripts/generate-store-assets.py` | Render the introduction and promo tiles with Playwright |
| `LICENSE` | Non-Commercial License (English / 中文) |

## Regenerating assets

```bash
py -3 scripts/generate-logo-vector.py       # icon candidates, export SELECTED
py -3 scripts/prepare-native-screenshot.py  # redact the real screenshot -> 1280x800
py -3 scripts/generate-store-assets.py      # introduction + promo tiles
```

The redaction script covers non-theme overlays with matching fills and stretches the browser window to 1280×800 without letterbox bars; the promo script embeds that same redacted screenshot with no shadow or backing plate.

## License

Cobalt Letter Theme is released under the Non-Commercial License. See `LICENSE` for full text (English / 中文).
