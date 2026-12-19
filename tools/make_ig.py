#!/usr/bin/env python3
"""Render Loop & Fader Instagram posts (1080x1350 PNG slides) with Pillow – studio look (15 Dec 2026, register L-12).

Posts live in ops/social/ig_posts.json (ops/instagram/posts.json is the old sister-site format, kept empty).
Each post: {"slug", "week" (YYYY-MM-DD), "theme" (studio | teal), "label", "headline", "sub",
            "slides": [{"title", "text", "diagram"?}, ...] (3-6), "guide"? (full URL), "guide_label"?, "caption"}
  diagram (optional, drawn by hand – no third-party artwork):
    {"type": "mixer", "a": {"hi":.5,"mid":.5,"low":.5,"fader":1}, "b": {...}, "note"?: "..."}
      optional "filter" knob per deck (0.5 = off, 1 = high-pass, 0 = low-pass)
      knob values 0..1 (0.5 = 12 o'clock / flat, 0 = fully cut), fader 0..1
    {"type": "big", "text": "?"} – one huge word/number, e.g. "1" or "VS"
Output: static/social/<week>/<slug>/01.png ... + caption.txt  (build.py copies static/ → docs/, so they go live at
        https://loopandfader.co.uk/social/<week>/<slug>/01.png – robots-disallowed)
Photos (15 Dec 2026, Dylan: posts need "more pictures and photos"):
  post "photo": Unsplash photo id (e.g. "1618409698966-6caa2b95733a") → full-bleed photo cover.
  slide "photo": same → photo on the top half of a tip slide (ignored on mixer-diagram slides).
  Every id must already be listed in static/photos/CREDITS.md (free Unsplash licence) – the script refuses others.
  Look at each photo before using it (wrong-brand gear rule). Cached in tools/photos/<id>.jpg.
  Aim: the cover plus at least half the tip slides carry a photo.
Run: python3 tools/make_ig.py [slug ...]      (Pillow only; fonts in tools/fonts from npm @fontsource, OFL)
"""
import json
import math
import sys
from pathlib import Path

import urllib.request

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "social"
POSTS = ROOT / "ops" / "social" / "ig_posts.json"
FONT_DIR = Path(__file__).resolve().parent / "fonts"
W, H = 1080, 1350

# Brand (00-standing-context): graphite, amber, teal. Constant names are read by tools/check_brand.py.
GRAPHITE = "#1d1f22"
CREAM = "#fbf6ea"
AMBER = "#c46a12"        # fills/strokes only – too dark for text on graphite
AMBER_LIGHT = "#e3a54a"  # text/accent on graphite (softened #e0a030 so it passes the no-neon rule)
TEAL = "#1f6f6b"
THEMES = {  # (accent, dark panel) – cream text sits on the dark panel, keep >= 4.5:1
    "studio": ("#e3a54a", "#1d1f22"),
    "teal": ("#e3a54a", "#1f6f6b"),
}
COUNTRY = [  # tip-slide (background, text) cycle – name kept for check_brand.py; studio colours now
    ("#1d1f22", "#fbf6ea"),
    ("#1f6f6b", "#fbf6ea"),
    ("#2a2d31", "#fbf6ea"),
]
SPOOKY = []  # retired seasonal cycle (sister site); kept empty so check_brand.py still finds the name
CYCLES = {"studio": COUNTRY, "teal": COUNTRY}


PHOTOS = Path(__file__).resolve().parent / "photos"
CREDITS = ROOT / "static" / "photos" / "CREDITS.md"


def photo(pid, w, h):
    """Credited Unsplash photo, cropped to w x h."""
    if pid not in CREDITS.read_text():
        sys.exit(f"Photo {pid} is not in static/photos/CREDITS.md – add its credit line first")
    PHOTOS.mkdir(exist_ok=True)
    f = PHOTOS / f"{pid}.jpg"
    if not f.exists():
        url = f"https://images.unsplash.com/photo-{pid}?fm=jpg&q=80&w=1400&auto=format&fit=crop"
        f.write_bytes(urllib.request.urlopen(url, timeout=60).read())
    return ImageOps.fit(Image.open(f).convert("RGB"), (w, h), Image.LANCZOS)


def shade(im, top, bottom, y0=0, y1=None):
    """Vertical graphite gradient over im (alpha top→bottom) for readable text on photos."""
    y1 = y1 or im.height
    g = Image.new("L", (1, y1 - y0))
    for y in range(y1 - y0):
        g.putpixel((0, y), int(top + (bottom - top) * y / max(1, y1 - y0 - 1)))
    layer = Image.new("RGB", (im.width, y1 - y0), "#16181b")
    im.paste(layer, (0, y0), g.resize((im.width, y1 - y0)))


def font(name, size):
    files = {"head": "manrope-latin-800-normal.woff", "head7": "manrope-latin-700-normal.woff",
             "body": "inter-latin-400-normal.woff", "semi": "inter-latin-600-normal.woff",
             "bold": "inter-latin-700-normal.woff"}
    return ImageFont.truetype(str(FONT_DIR / files[name]), size)


def wrap(d, text, f, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def block(d, xy, text, f, fill, width, gap=1.18):
    x, y = xy
    for ln in wrap(d, text, f, width):
        d.text((x, y), ln, font=f, fill=fill)
        y += int(f.size * gap)
    return y


def fit(d, text, name, size, width, max_lines, minimum=44):
    while size > minimum:
        f = font(name, size)
        if len(wrap(d, text, f, width)) <= max_lines:
            return f
        size -= 4
    return font(name, minimum)


def logo(d, x, y, s=64):
    """The site logo (static/logo.svg) redrawn: loop ring + fader cap."""
    k = s / 64
    d.rounded_rectangle([x, y, x + s, y + s], radius=14 * k, fill=GRAPHITE, outline="#3a3d42", width=2)
    d.ellipse([x + 12 * k, y + 20 * k, x + 36 * k, y + 44 * k], outline="#e0a030", width=max(3, int(5 * k)))
    d.rounded_rectangle([x + 42 * k, y + 12 * k, x + 47 * k, y + 52 * k], radius=2.5 * k, fill="#5b6068")
    d.rounded_rectangle([x + 37 * k, y + 34 * k, x + 52 * k, y + 42 * k], radius=2 * k, fill=AMBER)


def footer(d, n=None, total=None):
    logo(d, 72, H - 132, 60)
    d.text((150, H - 124), "Loop & Fader", font=font("head", 30), fill=CREAM)
    d.text((150, H - 84), "loopandfader.co.uk", font=font("body", 24), fill="#c9ccd1")
    if n:
        t = f"{n}/{total}"
        d.text((W - 72 - d.textlength(t, font=font("semi", 28)), H - 108), t, font=font("semi", 28), fill="#c9ccd1")


def fader_motif(d, x, y, h, pos, colour):
    d.rounded_rectangle([x - 5, y, x + 5, y + h], radius=5, fill="#3a3d42")
    cy = y + h * (1 - pos)
    d.rounded_rectangle([x - 30, cy - 16, x + 30, cy + 16], radius=6, fill=colour)
    d.line([x - 22, cy, x + 22, cy], fill=GRAPHITE, width=3)


def photo_cover(post):
    acc, bg = THEMES[post.get("theme", "studio")]
    im = photo(post["photo"], W, H)
    shade(im, 70, 0, 0, 380)
    shade(im, 0, 245, 380, H)
    d = ImageDraw.Draw(im)
    lab = post["label"].upper()
    lf = font("bold", 28)
    lw = d.textlength(lab, font=lf)
    hf = fit(d, post["headline"], "head", 96, 936, 4)
    lines = len(wrap(d, post["headline"], hf, 936))
    y = H - 300 - lines * int(hf.size * 1.08) - 70
    d.rounded_rectangle([72, y - 90, 72 + lw + 48, y - 34], radius=28, fill=acc)
    d.text((96, y - 79), lab, font=lf, fill=GRAPHITE)
    y = block(d, (72, y), post["headline"], hf, CREAM, 936, 1.08)
    sf = font("semi", 34)
    d.text((72, y + 26), "Swipe", font=sf, fill=acc)
    ax = 72 + d.textlength("Swipe", font=sf) + 18
    d.line([ax, y + 48, ax + 50, y + 48], fill=acc, width=5)
    d.polygon([(ax + 50, y + 36), (ax + 66, y + 48), (ax + 50, y + 60)], fill=acc)
    footer(d)
    return im


def cover(post):
    if post.get("photo"):
        return photo_cover(post)
    acc, bg = THEMES[post.get("theme", "studio")]
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    for i, p in enumerate((0.85, 0.35, 0.6)):  # decorative channel faders
        fader_motif(d, 840 + i * 75, 140, 300, p, AMBER if i != 1 else ("#5b6068" if bg == TEAL else TEAL))
    lab = post["label"].upper()
    lf = font("bold", 28)
    lw = d.textlength(lab, font=lf)
    d.rounded_rectangle([72, 150, 72 + lw + 48, 206], radius=28, fill=acc)
    d.text((96, 161), lab, font=lf, fill=GRAPHITE)
    hf = fit(d, post["headline"], "head", 104, 936, 5)
    y = block(d, (72, 500), post["headline"], hf, CREAM, 936, 1.08)
    block(d, (72, y + 36), post["sub"], font("body", 40), "#d7dade", 900, 1.3)
    d.text((72, H - 220), "Swipe", font=font("semi", 32), fill=acc)
    ax = 72 + d.textlength("Swipe", font=font("semi", 32)) + 18
    d.line([ax, H - 200, ax + 50, H - 200], fill=acc, width=5)
    d.polygon([(ax + 50, H - 212), (ax + 66, H - 200), (ax + 50, H - 188)], fill=acc)
    footer(d)
    return im


def knob(d, cx, cy, r, val, label, hot):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#2a2d31", outline="#5b6068", width=4)
    ang = math.radians(225 - 270 * val)  # 0 = 7 o'clock (fully cut), 0.5 = 12 o'clock (flat), 1 = 5 o'clock
    x2, y2 = cx + (r - 8) * math.cos(ang), cy - (r - 8) * math.sin(ang)
    d.line([cx, cy, x2, y2], fill=AMBER_LIGHT if hot else CREAM, width=7)
    lf = font("semi", 20)
    d.text((cx + r + 12, cy - 12), label, font=lf, fill="#c9ccd1")


def mixer(d, x, y, spec):
    """Two hand-drawn channel strips (A, B): HI/MID/LOW knobs above a channel fader."""
    for i, ch in enumerate(("a", "b")):
        s = spec[ch]
        cx = x + 130 + i * 290
        d.rounded_rectangle([cx - 115, y, cx + 115, y + 600], radius=18, fill="#141618", outline="#3a3d42", width=2)
        tf = font("head", 32)
        t = f"DECK {ch.upper()}"
        d.text((cx - d.textlength(t, font=tf) / 2, y + 18), t, font=tf, fill=AMBER_LIGHT if ch == "a" else "#7fc4bf")
        bands = ("hi", "mid", "low", "filter") if "filter" in s else ("hi", "mid", "low")
        r, step = (28, 80) if len(bands) == 4 else (34, 100)
        for j, band in enumerate(bands):
            v = s.get(band, 0.5)
            knob(d, cx - 45 if len(bands) == 4 else cx - 20, y + 110 + j * step, r, v, band.upper(), abs(v - 0.5) > 0.05)
        fy = y + 420
        d.rounded_rectangle([cx - 5, fy, cx + 5, fy + 150], radius=5, fill="#3a3d42")
        cy = fy + 150 * (1 - s.get("fader", 1))
        d.rounded_rectangle([cx - 30, cy - 14, cx + 30, cy + 14], radius=5, fill=AMBER)
    if spec.get("note"):
        block(d, (x, y + 620), spec["note"], font("semi", 26), "#c9ccd1", 580, 1.25)


def photo_tip(post, i, n, slide):
    acc = THEMES[post.get("theme", "studio")][0]
    im = Image.new("RGB", (W, H), "#1d1f22")
    im.paste(photo(slide["photo"], W, 760), (0, 0))
    shade(im, 0, 170, 520, 760)
    d = ImageDraw.Draw(im)
    d.ellipse([72, 710, 172, 810], fill=acc)
    t = str(i)
    nf = font("head", 54)
    d.text((122 - d.textlength(t, font=nf) / 2, 726), t, font=nf, fill=GRAPHITE)
    tf = fit(d, slide["title"], "head", 60, 936, 3, 40)
    y = block(d, (72, 850), slide["title"], tf, CREAM, 936, 1.1)
    block(d, (72, y + 22), slide["text"], fit(d, slide["text"], "body", 34, 936, 4, 26), "#e4e6e9", 936, 1.36)
    footer(d, i, n)
    return im


def tip(post, i, n, slide):
    dia0 = slide.get("diagram")
    if slide.get("photo") and not (dia0 and dia0["type"] == "mixer"):
        return photo_tip(post, i, n, slide)
    cyc = CYCLES[post.get("theme", "studio")]
    bg, fg = cyc[(i - 1) % len(cyc)]
    acc = THEMES[post.get("theme", "studio")][0]
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.text((72, 100), f"{i:02d}", font=font("head", 96), fill=acc)
    tf = fit(d, slide["title"], "head", 64, 936, 3, 40)
    y = block(d, (72, 240), slide["title"], tf, fg, 936, 1.1)
    dia = slide.get("diagram")
    if dia and dia["type"] == "mixer":
        block(d, (72, y + 30), slide["text"], font("body", 31), "#e4e6e9", 330, 1.36)
        mixer(d, 430, y + 30, dia)
    else:
        y2 = block(d, (72, y + 30), slide["text"], font("body", 40), "#e4e6e9", 936, 1.36)
        if dia and dia["type"] == "big":
            bf = font("head", 240)
            t = dia["text"]
            d.text((W - 72 - d.textlength(t, font=bf), max(y2 + 20, 760)), t, font=bf, fill=acc)
        else:  # hand-drawn tick for checklist slides
            d.line([(760, 930), (830, 1000), (980, 820)], fill=acc, width=28, joint="curve")
    footer(d, i, n)
    return im


def end(post):
    acc, bg = THEMES[post.get("theme", "studio")]
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    logo(d, 72, 200, 150)
    y = block(d, (72, 420), "Follow @loopandfader for more", font("head", 88), CREAM, 936, 1.08)
    block(d, (72, y + 30), "Beginner DJ and home-studio help, in plain English.", font("body", 40), "#d7dade", 900, 1.3)
    if post.get("guide"):
        d.rounded_rectangle([72, 950, 1008, 1120], radius=22, fill=acc)
        d.text((110, 975), "Full guide – link in bio", font=font("bold", 30), fill=GRAPHITE)
        block(d, (110, 1022), post.get("guide_label", ""), font("head", 36), GRAPHITE, 860)
    else:
        d.text((72, 1000), "Save this · Send it to a DJ mate", font=font("semi", 36), fill=acc)
    footer(d)
    return im


def render(post):
    out = OUT / post["week"] / post["slug"]
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"):
        old.unlink()
    n = len(post["slides"])
    slides = [cover(post)] + [tip(post, i + 1, n, s) for i, s in enumerate(post["slides"])] + [end(post)]
    for k, im in enumerate(slides, 1):
        im.save(out / f"{k:02d}.png", optimize=True)
    (out / "caption.txt").write_text(post["caption"] + "\n")
    return out, len(slides)


def main():
    posts = json.loads(POSTS.read_text())
    want = {a for a in sys.argv[1:] if not a.startswith("-")}
    for p in posts:
        if want and p["slug"] not in want:
            continue
        out, k = render(p)
        print(f"{p['slug']}: {k} slides → {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
