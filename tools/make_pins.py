#!/usr/bin/env python3
"""Render Loop & Fader pin graphics (1000x1500 PNG) from tools/pins.json with Pillow – studio look (15 Dec 2026, L-12).

Each pin entry: slug, headline, sub, label, guide (full URL), board, description ("Ad – " first when the guide has
affiliate links), layout (poster | checklist | numbered | frame | overlay | split; the last two need photo: a credited Unsplash id), palette (PALETTES key), font (FONTS key);
checklist needs points [3-4 short strings], numbered needs num.
Output: static/pins/<slug>.png → live at https://loopandfader.co.uk/pins/<slug>.png after python3 build.py + push.
Run: python3 tools/make_pins.py [slugs]   then  python3 tools/check_pin_variety.py  and  python3 tools/check_brand.py
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_ig import photo, shade  # noqa: E402 – same credit check and cache as Instagram

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "pins"
FONT_DIR = Path(__file__).resolve().parent / "fonts"
W, H = 1000, 1500

# Legacy theme names (retired layouts) – studio colours so check_brand.py stays meaningful: (a, b, light, dark)
THEMES = {
    "sage": ("#e3a54a", "#1f6f6b", "#fbf6ea", "#1d1f22"),
    "clay": ("#e3a54a", "#1d1f22", "#fbf6ea", "#1d1f22"),
    "oat":  ("#e3a54a", "#2a2d31", "#fbf6ea", "#1d1f22"),
    "pine": ("#e3a54a", "#174f4c", "#fbf6ea", "#1d1f22"),
}
PALETTES = {  # studio palette (15 Dec 2026): graphite, amber, teal, warm off-white – no neon. (bg, ink, accent, tint)
    "graphite": ("#1d1f22", "#fbf6ea", "#e3a54a", "#2a2d31"),
    "teal":     ("#1f6f6b", "#fbf6ea", "#f0c27a", "#185955"),
    "amber":    ("#e3a54a", "#1d1f22", "#1d1f22", "#f0c27a"),
    "paper":    ("#f4efe6", "#1d1f22", "#1f6f6b", "#e8e1d4"),
    "deepteal": ("#174f4c", "#fbf6ea", "#e3a54a", "#1f6f6b"),
    "slate":    ("#2f3338", "#f4efe6", "#e3a54a", "#3a3d42"),
}
LIGHT_BG = {"#e3a54a", "#f4efe6"}  # backgrounds that carry dark text
FONTS = {  # heading face, size scale
    "manrope": ("manrope-latin-800-normal.woff", 1.0),
    "manrope7": ("manrope-latin-700-normal.woff", 1.0),
    "inter": ("inter-latin-700-normal.woff", 0.94),
}


def f(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), int(size))


def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def block(d, x, y, text, font, fill, width, gap=1.12):
    for ln in wrap(d, text, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += int(font.size * gap)
    return y


def render_photo(p, lay, im, bg, ink, acc, face, scale):
    """Photo pins: overlay = full-bleed photo, split = photo on the top half."""
    if lay == "overlay":
        im.paste(photo(p["photo"], W, H), (0, 0))
        shade(im, 0, 240, 350, 900)
        shade(im, 240, 250, 900, H)
        ink, y = "#fbf6ea", 800
    else:
        im.paste(photo(p["photo"], W, 720), (0, 0))
        y = 800
    d = ImageDraw.Draw(im)
    lf = f("inter-latin-700-normal.woff", 30)
    lab = p["label"].upper()
    d.rounded_rectangle([80, y - 110, 130 + d.textlength(lab, font=lf), y - 50], radius=30, fill=acc)
    d.text((105, y - 98), lab, font=lf, fill="#fbf6ea" if acc == "#1d1f22" else "#1d1f22")  # amber palette: dark pill, light text
    y = block(d, 80, y, p["headline"], f(face, 84 * scale), ink, 840)
    block(d, 80, y + 24, p.get("sub", ""), f("inter-latin-400-normal.woff", 40), ink, 840, 1.3)
    d.text((80, 1390), "loopandfader.co.uk", font=f("inter-latin-700-normal.woff", 40), fill=acc)
    return im


def render(p):
    bg, ink, acc, tint = PALETTES[p.get("palette", "graphite")]
    face, scale = FONTS[p.get("font", "manrope")]
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    lay = p.get("layout", "poster")
    if lay in ("overlay", "split"):
        return render_photo(p, lay, im, bg, ink, acc, face, scale)
    if lay == "frame":
        d.rounded_rectangle([40, 40, W - 40, H - 40], radius=36, outline=acc, width=10)
    d.rounded_rectangle([80, 110, 80 + d.textlength(p["label"].upper(), font=f("inter-latin-700-normal.woff", 30)) + 50, 170],
                        radius=30, fill=tint)
    d.text((105, 122), p["label"].upper(), font=f("inter-latin-700-normal.woff", 30), fill=ink if bg not in LIGHT_BG else "#1d1f22")
    y = 260
    if lay == "numbered":
        d.text((80, 220), str(p["num"]), font=f(FONTS["manrope"][0], 300), fill=acc)
        y = 560
    hf = f(face, 96 * scale)
    y = block(d, 80, y, p["headline"], hf, ink, 840)
    y = block(d, 80, y + 30, p.get("sub", ""), f("inter-latin-400-normal.woff", 42), ink, 820, 1.3)
    if lay == "checklist":
        y += 40
        for pt in p.get("points", []):
            d.rounded_rectangle([80, y + 6, 120, y + 46], radius=8, outline=acc, width=6)
            d.line([(88, y + 26), (98, y + 38), (114, y + 14)], fill=acc, width=6)
            y = block(d, 150, y, pt, f("inter-latin-600-normal.woff", 40), ink, 760, 1.25) + 18
    # fader motif + footer
    for i, pos in enumerate((0.7, 0.3, 0.55)):
        x = 760 + i * 70
        d.rounded_rectangle([x - 5, 1120, x + 5, 1330], radius=5, fill=tint)
        cy = 1120 + 210 * (1 - pos)
        d.rounded_rectangle([x - 26, cy - 14, x + 26, cy + 14], radius=5, fill=acc)
    d.text((80, 1300), "loopandfader.co.uk", font=f("inter-latin-700-normal.woff", 40), fill=ink)
    return im


def main():
    want = [a for a in sys.argv[1:] if not a.startswith("-")]
    OUT.mkdir(parents=True, exist_ok=True)
    for p in json.loads((ROOT / "tools" / "pins.json").read_text()):
        if want and p["slug"] not in want:
            continue
        render(p).save(OUT / f"{p['slug']}.png", optimize=True)
        print("pin:", p["slug"])


if __name__ == "__main__":
    main()
