#!/usr/bin/env python3
"""Link checker for Loop & Fader (automation backlog item 1, added 21 Dec 2026 by the Operator).

Checks the BUILT site in docs/ (run build.py first; build.py also runs this at the end of every build):
  1. Internal links: every href/src that points inside the site (relative, root-relative or
     https://loopandfader.co.uk/...) resolves to a file in docs/ (anchors and query strings ignored).
  2. Affiliate links: no {{amazon:...}} / {{awin:...}} shortcode left unreplaced; every Amazon link carries
     tag=loopandfader-21, rel="sponsored" and a goatcounter click event; every Awin link carries the publisher id.
  3. Every guide page has at least one affiliate link and the "Ad" disclosure (Dylan, 20 Dec 2026: every guide
     always has Amazon links).

Usage:
  python3 tools/check_links.py              offline checks above (~1 s)
  python3 tools/check_links.py --external   also requests every external source link once (HEAD, then GET)
                                            and lists the ones that fail. Cloud runs: many hosts are refused by
                                            the proxy (403) – those are listed as "not verified", not as broken.
Exit code 1 if an offline check fails. External failures are reported but never fail the build.
"""
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DOMAIN = "loopandfader.co.uk"
TAG = "loopandfader-21"

HREF = re.compile(r'''(?:href|src)="([^"]+)"''')
A_TAG = re.compile(r"<a\b[^>]*>", re.I)


def local_target(page: Path, url: str):
    """Return the docs/ path an internal URL points to, or None if the URL is external/special."""
    url = url.replace("&amp;", "&")
    if url.startswith(("mailto:", "tel:", "javascript:", "data:", "#")):
        return None
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme in ("http", "https"):
        if parsed.netloc not in (DOMAIN, "www." + DOMAIN):
            return None
        path = parsed.path
    elif parsed.scheme or url.startswith("//"):
        return None
    else:
        path = parsed.path
    if not path:
        return None
    target = DOCS / path.lstrip("/") if path.startswith("/") else page.parent / path
    if path.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target


def offline() -> list:
    fails = []
    pages = sorted(DOCS.rglob("*.html"))
    if not pages:
        return ["docs/ has no HTML pages – run build.py first"]
    for page in pages:
        rel = page.relative_to(DOCS)
        text = page.read_text(errors="replace")
        if "{{amazon:" in text or "{{awin:" in text:
            fails.append(f"{rel}: unreplaced affiliate shortcode")
        for url in HREF.findall(text):
            target = local_target(page, url)
            if target is not None and not target.exists():
                fails.append(f"{rel}: broken internal link {url}")
        affiliate = 0
        for a in A_TAG.findall(text):
            if "amazon.co.uk" in a:
                affiliate += 1
                if f"tag={TAG}" not in a:
                    fails.append(f"{rel}: Amazon link without tag={TAG}: {a[:120]}")
                if "sponsored" not in a:
                    fails.append(f"{rel}: Amazon link without rel=sponsored: {a[:120]}")
                if "data-goatcounter-click" not in a:
                    fails.append(f"{rel}: Amazon link without a click event: {a[:120]}")
            elif "awin1.com" in a:
                affiliate += 1
                if "awinaffid=" not in a:
                    fails.append(f"{rel}: Awin link without awinaffid: {a[:120]}")
        if rel.parts[0] == "guides" and rel.name != "index.html":
            if affiliate == 0:
                fails.append(f"{rel}: guide has no Amazon/Awin link")
            if "<strong>Ad</strong>" not in text:
                fails.append(f"{rel}: guide has no Ad disclosure")
    return fails


def external() -> None:
    urls = set()
    for page in DOCS.rglob("*.html"):
        for url in HREF.findall(page.read_text(errors="replace")):
            url = url.replace("&amp;", "&")
            p = urllib.parse.urlparse(url)
            if p.scheme in ("http", "https") and DOMAIN not in p.netloc and "amazon." not in p.netloc \
                    and "awin1.com" not in p.netloc and "goatcounter" not in p.netloc \
                    and not p.netloc.startswith(("fonts.", "images.unsplash", "pagead2.")):
                urls.add(url)
    broken, unverified = [], []
    for url in sorted(urls):
        status = None
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(url, method=method, headers={"User-Agent": "Mozilla/5.0 link-check"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    status = r.status
                break
            except urllib.error.HTTPError as e:
                status = e.code
            except Exception as e:  # network refused, DNS, timeout
                status = type(e).__name__
        if status == 200 or (isinstance(status, int) and 200 <= status < 400):
            continue
        (broken if status in (404, 410) else unverified).append(f"{status} {url}")
    print(f"external: {len(urls)} links, {len(broken)} broken, {len(unverified)} not verified")
    for line in broken:
        print("BROKEN", line)
    for line in unverified:
        print("NOT VERIFIED", line)


def main():
    fails = offline()
    for f in fails:
        print("FAIL", f)
    print(f"link check: {len(list(DOCS.rglob('*.html')))} pages – " + ("OK" if not fails else f"{len(fails)} FAIL"))
    if "--external" in sys.argv:
        external()
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
