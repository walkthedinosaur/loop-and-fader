#!/usr/bin/env python3
"""Build the Loop & Fader static site.

Content lives in content/ as HTML fragments with a small header block:

    title: Page title
    description: One-line summary for search and Pinterest
    seo_title / seo_description (optional): shorter <title> (<=60) and meta description (<=155) for search
    kind: guide | page | home
    card: sw-sage            (guides only: card colour)
    date: 2026-10-10         (guides only)
    ---
    <p>Body HTML...</p>

Run `python3 build.py`; output goes to docs/, which GitHub Pages serves.
"""
import html
import json
import re
import shutil
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
# ---- Brand config (edit here only) ----
SITE = "https://loopandfader.co.uk"   # domain bought 8 Dec 2026 (Cloudflare Registrar)
BRAND = "Loop &amp; Fader"          # HTML-escaped
BRAND_PLAIN = "Loop & Fader"
TAGLINE = "Plain-English gear and how-to guides for new DJs and producers"
DOMAIN = "loopandfader.co.uk"
DOMAIN_LIVE = True  # loopandfader.co.uk bought 8 Dec 2026 (Cloudflare), DNS set; writes docs/CNAME (L-02)
INSTAGRAM = ""   # set when an account exists (not planned before launch)
PINTEREST = ""   # set when the account exists (register L-08)
GOATCOUNTER = "loopandfader"  # L-04 done 17 Dec 2026
ADSENSE_CLIENT = "ca-pub-3744296624924588"  # e.g. "ca-pub-1234567890123456"; set when Dylan's AdSense account exists. Adds the AdSense head code to every page (Tempokey included) and writes ads.txt.
PIN_VERIFY = "95c9bb53e4cd89f8bc5ee4eb8210d6c3"   # Pinterest domain claim (Loop & Fader account, 21 Dec 2026)
# Pinterest RSS feeds: one feed per board (board id -> short name). Empty until the account exists.
PIN_FEEDS = {}
# ---------------------------------------
LOGO = (ROOT / "static" / "logo.svg").read_text()

DISCLOSURE = (
    '<p class="disclosure"><strong>Ad</strong> – this guide contains affiliate links. '
    'If you buy through them we may earn a small commission, at no extra cost to you. '
    '<a href="/disclosure.html">How we make money</a>.</p>'
)


AMAZON_TAG = "loopandfader-21"  # created 9 Dec 2026 on the shared Associates account (register L-03)
SHORTCODE = re.compile(r"\{\{amazon:([^|}]+)\|([^}]+)\}\}")
# {{awin:<advertiser id>|<destination url>|<label>}} -> Awin tracked deep link
AWIN_PUBLISHER = "3120264"  # shared publisher account; loopandfader.co.uk is its own promotional space (9 Dec 2026)
AWIN_SHORTCODE = re.compile(r"\{\{awin:(\d+)\|([^|}]+)\|([^}]+)\}\}")


def amazon_link(m, slug="site"):
    query = urllib.parse.quote_plus(m.group(1).strip())
    label = html.escape(m.group(2).strip())
    url = f"https://www.amazon.co.uk/s?k={query}&tag={AMAZON_TAG}"
    # GoatCounter click event (register #82) – count.js picks up data-goatcounter-click
    return (f'<a href="{url}" rel="sponsored nofollow noopener" target="_blank" '
            f'data-goatcounter-click="amazon-{slug}">{label} →</a>')


def awin_link(m, slug="site"):
    mid, dest, label = m.group(1), m.group(2).strip(), html.escape(m.group(3).strip())
    url = ("https://www.awin1.com/cread.php?awinmid=" + mid + "&amp;awinaffid=" + AWIN_PUBLISHER
           + "&amp;ued=" + urllib.parse.quote(dest, safe=""))
    return (f'<a href="{url}" rel="sponsored nofollow noopener" target="_blank" '
            f'data-goatcounter-click="awin-{mid}-{slug}">{label} →</a>')


def hero_src(h, absolute=False):
    """hero may be a file in static/photos/ or a full https URL (Unsplash hotlink – cloud runs can't download images)."""
    if h.startswith("http"):
        return h
    return f"{SITE if absolute else ''}/photos/{h}"


def season(raw, today=None):
    """Dated copy: <!--until:YYYY-MM-DD-->…<!--/until--> shows up to and including that London date,
    <!--from:YYYY-MM-DD-->…<!--/from--> from that date on. The swap happens on the first build after the date."""
    import datetime
    from zoneinfo import ZoneInfo
    today = today or datetime.datetime.now(ZoneInfo("Europe/London")).date().isoformat()
    raw = re.sub(r"<!--until:(\d{4}-\d\d-\d\d)-->(.*?)<!--/until-->\n?",
                 lambda m: m[2] if today <= m[1] else "", raw, flags=re.S)
    return re.sub(r"<!--from:(\d{4}-\d\d-\d\d)-->(.*?)<!--/from-->\n?",
                  lambda m: m[2] if today >= m[1] else "", raw, flags=re.S)


def parse(path):
    slug = "home" if path.stem == "index" and path.parent == CONTENT else path.stem
    raw = SHORTCODE.sub(lambda m: amazon_link(m, slug), season(path.read_text()))
    raw = AWIN_SHORTCODE.sub(lambda m: awin_link(m, slug), raw)
    raw = re.sub(r"^\s*<!--.*?-->\s*", "", raw, count=1, flags=re.S)  # drop the photos note above the front-matter
    head, body = raw.split("\n---\n", 1)
    meta = {}
    for line in head.strip().splitlines():
        key, _, val = line.partition(":")
        meta[key.strip()] = val.strip()
    if meta.get("hero") and "." not in meta["hero"] and not meta["hero"].startswith("http"):
        meta["hero"] += ".jpg"
    meta["body"] = body
    rel = path.relative_to(CONTENT).with_suffix(".html")
    meta["url"] = "/" + str(rel).replace("index.html", "")
    meta["out"] = OUT / rel
    return meta


SOCIAL_LINKS = " ".join(x for x in [
    f'<a href="{INSTAGRAM}" rel="me">Instagram</a>' if INSTAGRAM else "",
    f'<a href="{PINTEREST}" rel="me">Pinterest</a>' if PINTEREST else ""] if x)
GC_SCRIPT = (f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
             if GOATCOUNTER else "")


def page(meta, inner):
    title = meta["title"]
    full_title = title if meta.get("kind") == "home" else f"{title} | {BRAND_PLAIN}"
    if meta.get("seo_title"):  # optional short search title (SEO run, 2 Dec 2026); brand added only if it fits in 60
        st = meta["seo_title"]
        full_title = st if len(f"{st} | {BRAND_PLAIN}") > 60 else f"{st} | {BRAND_PLAIN}"
    desc = html.escape(meta.get("description", ""))
    meta_desc = html.escape(meta.get("seo_description") or meta.get("description", ""))
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{meta_desc}">
{f'<meta name="p:domain_verify" content="{PIN_VERIFY}"/>' if PIN_VERIFY else ""}
<link rel="canonical" href="{SITE}{meta['url']}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{'article' if meta.get('kind') == 'guide' else 'website'}">
<meta property="og:url" content="{SITE}{meta['url']}">
<meta property="og:site_name" content="{BRAND}">
{f'<meta property="og:image" content="{hero_src(meta["hero"], True)}">' if meta.get("hero") else f'<meta property="og:image" content="{SITE}/profile-picture.png">'}
{jsonld(meta)}
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body class="k-{meta.get('kind', 'page')}">
<header class="site-header"><div class="wrap">
  <a class="brand" href="/">{LOGO}<span>{BRAND}</span></a>
  <nav class="nav" aria-label="Main">
    <a href="/#guides">Guides</a>
    <a href="/tempokey/">Key &amp; BPM finder</a>
    <a href="/about.html">About</a>
    <a href="/disclosure.html">How we make money</a>
  </nav>
</div></header>
<main>
{inner}
</main>
<footer class="site-footer"><div class="wrap">
  <div>© 2026 {BRAND} · {TAGLINE}<br>As an Amazon Associate we earn from qualifying purchases.</div>
  <nav aria-label="Footer">
    <a href="/about.html">About</a>
    <a href="/disclosure.html">Affiliate disclosure</a>
    <a href="/editorial-policy.html">Editorial policy</a>
    <a href="/privacy.html">Privacy</a>
    <a href="mailto:walkthedinosaur+tempokey@gmail.com">Contact</a>
    {SOCIAL_LINKS}
  </nav>
</div></footer>
{GC_SCRIPT}
</body>
</html>
"""


GROUPS = [("rug",), ("hat", "body-protector", "air-vest", "hi-vis", "safety"), ("gift", "stocking", "christmas"),
          ("boots", "jodhpur", "breeches", "wear", "lesson", "back-into", "beginner")]


def group_of(url):
    for i, keys in enumerate(GROUPS):
        if any(k in url for k in keys):
            return i
    return -1


def jsonld(meta):
    org = {"@type": "Organization", "name": BRAND_PLAIN, "url": SITE + "/",
           "logo": SITE + "/profile-picture.png",
           "sameAs": [x for x in (INSTAGRAM, PINTEREST) if x]}
    if meta.get("kind") == "guide":
        data = [{
            "@context": "https://schema.org", "@type": "Article",
            "headline": meta["title"], "description": meta.get("description", ""),
            "datePublished": meta.get("date", ""), "dateModified": meta.get("updated", meta.get("date", "")),
            "image": [hero_src(meta['hero'], True)] if meta.get("hero") else [],
            "author": org, "publisher": org,
            "mainEntityOfPage": SITE + meta["url"],
        }, {
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": meta["title"], "item": SITE + meta["url"]},
            ],
        }]
    elif meta.get("kind") == "home":
        data = [dict(org, **{"@context": "https://schema.org"}),
                {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND_PLAIN, "url": SITE + "/"}]
    else:
        return ""
    return "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in data)


def related_block(g, guides):
    mine = group_of(g["url"])
    others = [o for o in guides if o["url"] != g["url"]]
    others.sort(key=lambda o: (group_of(o["url"]) != mine, o.get("date", "")), reverse=False)
    same = [o for o in others if group_of(o["url"]) == mine]
    rest = [o for o in others if group_of(o["url"]) != mine]
    pick = (same + rest)[:3]
    def thumb(o):
        return (f'<img src="{hero_src(o["hero"])}" alt="" loading="lazy" width="600" height="400">'
                if o.get("hero") else '<span class="rel-swatch"></span>')
    items = "\n".join(f'<li><a href="{o["url"]}">{thumb(o)}<span class="rel-text"><span class="rel-title">{html.escape(o["title"])}</span> <span class="rel-desc">{html.escape(o["description"])}</span></span></a></li>' for o in pick)
    follow = (f'<p class="follow">New guides every week – follow us on {SOCIAL_LINKS}.</p>' if SOCIAL_LINKS else "")
    return f'<section class="related"><h2>More guides for new DJs and producers</h2><ul class="related-list">{items}</ul>{follow}</section>'


def anchor_ids(body):
    def add(m):
        slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^\d+\.\s*", "", m.group(1)).lower()).strip("-")
        return f'<h3 id="{slug}">{m.group(1)}</h3>'
    return re.sub(r"<h3>([^<]+)</h3>", add, body)


IDEA_IMG = re.compile(r'<img\b(?=[^>]*\bclass="idea-img")[^>]*>')
IDEA_OPEN = re.compile(r'<div class="idea(?: [^"]*)?"')
DIV_TAG = re.compile(r'<div\b|</div>')


def _div_end(body, start):
    """Index just after the </div> that closes the <div> opening at `start` (balanced)."""
    depth = 0
    for m in DIV_TAG.finditer(body, start):
        depth += 1 if m.group(0).startswith("<div") else -1
        if depth == 0:
            return m.end()
    return len(body)


def visual_blocks(body):
    """Visual standard (19 Nov 2026). Wraps .idea-img in a figure with an
    'Illustrative photo' note, tags image cards, gives every card a running
    accent colour, and groups consecutive .idea cards into <div class="ideas">
    so CSS can lay them out as a grid. h3 text and ids are left untouched."""
    body = IDEA_IMG.sub(lambda m: f'<figure class="idea-fig">{m.group(0)}'
                        '<figcaption class="idea-note">Illustrative photo</figcaption></figure>', body)
    out, pos, n = [], 0, 0
    while True:
        m = IDEA_OPEN.search(body, pos)
        if not m:
            out.append(body[pos:])
            break
        out.append(body[pos:m.start()])
        run, cur = [], m.start()
        while True:
            end = _div_end(body, cur)
            card = body[cur:end]
            extra = f" k{n % 5}" + (" has-img" if 'class="idea-fig"' in card else "")
            card = IDEA_OPEN.sub(lambda c: c.group(0)[:-1] + extra + '"', card, count=1)
            run.append(card)
            n += 1
            nxt = IDEA_OPEN.match(body, re.compile(r"\s*").match(body, end).end())
            if not nxt:
                pos = end
                break
            cur = nxt.start()
        kind = "ideas solo" if len(run) == 1 else "ideas"
        out.append(f'<div class="{kind}">' + "\n".join(run) + "</div>")
    return "".join(out)


def render_guide(g, guides=()):
    hero = (f'<img class="hero" src="{hero_src(g["hero"])}" alt="{html.escape(g.get("hero_alt", g["title"]))}" width="1200" height="800" loading="eager">'
            if g.get("hero") else "")
    return f"""<article class="guide{' has-hero' if hero else ''}"><div class="guide-wrap">
<header class="guide-head"><div class="guide-intro">
<p class="eyebrow">Guide</p>
<h1>{html.escape(g['title'])}</h1>
<p class="standfirst">{html.escape(g['description'])}</p>
{'' if g.get('ads') == 'none' else DISCLOSURE}
</div>
{hero}
</header>
<div class="guide-body">
{visual_blocks(anchor_ids(g['body']))}
{related_block(g, guides)}
</div>
</div></article>"""


def render_page(p):
    return f"""<article><div class="narrow">
<h1>{html.escape(p['title'])}</h1>
{p['body']}
</div></article>"""


def render_links(p, guides):
    """Link-in-bio page for Instagram: featured links from the page body, then the 12 newest guides."""
    items = "\n".join(
        f'<li><a class="linkbtn" href="{g["url"]}?utm_source=social&amp;utm_medium=bio">{html.escape(g["title"])}</a></li>'
        for g in guides[:12])
    return f"""<article><div class="narrow linkspage">
<h1>{html.escape(p['title'])}</h1>
{p['body']}
<h2>Newest guides</h2>
<ul class="linklist">
{items}
</ul>
<p><a href="/?utm_source=social&amp;utm_medium=bio">All guides →</a></p>
</div></article>"""


# Country palette (30 Nov 2026): leather, moss, brass, claret, lichen, slate, oat – (colour, text on it)
POP = [("#6b4226", "#fdf8ee"), ("#4e6a3d", "#fdf8ee"), ("#b8893f", "#2e2419"), ("#7a2e2a", "#fdf8ee"),
       ("#a9b07c", "#2e2419"), ("#4a5560", "#fdf8ee"), ("#c8b48a", "#2e2419")]


def label_colour(label, order):
    """Stable earthy colour per topic label (same as the Instagram 'country' palette)."""
    return POP[order.index(label) % len(POP)] if label in order else POP[0]


def render_home(home, guides):
    counts = {}
    for g in guides:
        counts[g.get("label", "Guide")] = counts.get(g.get("label", "Guide"), 0) + 1
    order = sorted(counts, key=lambda k: (-counts[k], k))
    chips = '<button class="chip on" data-f="">All guides</button>' + "".join(
        f'<button class="chip" data-f="{html.escape(l)}" style="--c:{label_colour(l, order)[0]};--t:{label_colour(l, order)[1]}">{html.escape(l)}</button>'
        for l in order[:7])
    cards = "\n".join(
        f"""<a class="card{' feat' if n == 0 else ''}" href="{g['url']}" data-label="{html.escape(g.get('label', 'Guide'))}" style="--c:{label_colour(g.get('label', 'Guide'), order)[0]};--t:{label_colour(g.get('label', 'Guide'), order)[1]}">
  <div class="swatch {g.get('card', 'sw-sage')}"{f' style="background:url({hero_src(g["hero"])}) center/cover"' if g.get("hero") else ""}><span>{html.escape(g.get('label', 'Guide'))}</span></div>
  <div class="body"><h3>{html.escape(g['title'])}</h3><p>{html.escape(g['description'])}</p><span class="go">Read the guide →</span></div>
</a>"""
        for n, g in enumerate(guides)
    )
    head, _, tail = home['body'].partition("<!--GUIDES-->")
    return f"""{head}
<section class="wrap" id="guides">
<h2 class="section-title">Latest guides</h2>
<div class="chips" role="group" aria-label="Filter guides by topic">{chips}</div>
<div class="grid">
{cards}
</div>
</section>
<script>
document.querySelectorAll('.chip').forEach(function(b){{b.addEventListener('click',function(){{
  var f=b.getAttribute('data-f');
  document.querySelectorAll('.chip').forEach(function(x){{x.classList.toggle('on',x===b)}});
  document.querySelectorAll('.grid .card').forEach(function(c){{c.style.display=(!f||c.getAttribute('data-label')===f)?'':'none'}});
}})}});
</script>
{tail}"""


def pin_feeds():
    """Write one RSS 2.0 feed per Pinterest board from released rss-channel pins (see PIN_FEEDS)."""
    import datetime
    from email.utils import format_datetime
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    pins = json.loads((ROOT / "tools" / "pins.json").read_text())
    feeds = {name: [] for name in PIN_FEEDS.values()}
    for p in pins:
        if p.get("channel") != "rss" or not p.get("release") or p["release"] > today:
            continue
        name = PIN_FEEDS.get(p.get("board"))
        if name:
            feeds[name].append(p)
    (OUT / "feeds").mkdir(exist_ok=True)
    esc = lambda t: html.escape(t, quote=True)
    for name, items in feeds.items():
        items.sort(key=lambda p: (p["release"], p["slug"]))
        rows = []
        for p in items:
            d = datetime.datetime.fromisoformat(p["release"] + "T09:00:00+00:00")
            img = f"{SITE}/pins/{p['slug']}.png"
            rows.append(
                "<item>"
                f"<title>{esc(p['title'])}</title>"
                f"<link>{esc(p['guide'])}</link>"
                f"<description>{esc(p['description'])}</description>"
                f'<guid isPermaLink="false">{esc(p["slug"])}</guid>'
                f"<pubDate>{format_datetime(d)}</pubDate>"
                f'<enclosure url="{img}" type="image/png" length="0"/>'
                f'<media:content url="{img}" medium="image" type="image/png"/>'
                "</item>")
        (OUT / "feeds" / f"pins-{name}.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel>'
            f"<title>{BRAND} – {name} pins</title><link>{SITE}/</link>"
            f"<description>{esc(TAGLINE)}</description><language>en-gb</language>"
            + "".join(rows) + "</channel></rss>\n")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "static", OUT, dirs_exist_ok=True)

    items = [parse(p) for p in sorted(CONTENT.rglob("*.html"))]
    # L-15: hold back guides dated in the future (London date), so the one-a-day rule holds.
    # They publish on the first build on/after their date (each Operator run rebuilds).
    import datetime
    from zoneinfo import ZoneInfo
    today = datetime.datetime.now(ZoneInfo("Europe/London")).date().isoformat()
    held = [i for i in items if i.get("kind") == "guide" and str(i.get("date", "")) > today]
    for h in held:
        print(f"Held back (future date {h['date']}): {h['url']}")
    items = [i for i in items if i not in held]
    guides = sorted((i for i in items if i.get("kind") == "guide"),
                    key=lambda g: g.get("date", ""), reverse=True)

    for item in items:
        kind = item.get("kind")
        if kind == "home":
            inner = render_home(item, guides)
        elif kind == "guide":
            inner = render_guide(item, guides)
        elif kind == "links":
            inner = render_links(item, guides)
        else:
            inner = render_page(item)
        item["out"].parent.mkdir(parents=True, exist_ok=True)
        item["out"].write_text(page(item, inner))

    if DOMAIN_LIVE:  # a CNAME file makes GitHub Pages use the custom domain; off until L-02
        (OUT / "CNAME").write_text(DOMAIN + "\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /social/\n\n"
        "# Search and AI answer engines are welcome\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: Bingbot\nAllow: /\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n")
    urls = "\n".join(
        f"  <url><loc>{SITE}{i['url']}</loc>"
        + (f"<lastmod>{i.get('updated', i['date'])}</lastmod>" if i.get("date") else "")
        + "</url>" for i in items)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n  <url><loc>{SITE}/tempokey/</loc></url>\n</urlset>\n"
    )
    pin_feeds()
    if ADSENSE_CLIENT:
        pub = ADSENSE_CLIENT.removeprefix("ca-")
        tag = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" '
               'crossorigin="anonymous"></script>')
        for f in OUT.rglob("*.html"):
            t = f.read_text()
            if "adsbygoogle.js" not in t and "</head>" in t:
                f.write_text(t.replace("</head>", tag + "\n</head>", 1))
        (OUT / "ads.txt").write_text(f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n")
    print(f"Built {len(items)} pages ({len(guides)} guides) into {OUT}")
    # Brand guard (S-14): old sister-site brand/accounts, neon or unreadable palettes, unknown pin/post themes.
    import subprocess, sys
    if subprocess.run([sys.executable, str(ROOT / "tools" / "check_brand.py")]).returncode:
        sys.exit("Brand check failed – fix the FAIL lines above before pushing (tools/check_brand.py)")
    # Link check (automation backlog 1): internal links, affiliate tags/labels, every guide has an affiliate link.
    if subprocess.run([sys.executable, str(ROOT / "tools" / "check_links.py")]).returncode:
        sys.exit("Link check failed – fix the FAIL lines above before pushing (tools/check_links.py)")


if __name__ == "__main__":
    main()
