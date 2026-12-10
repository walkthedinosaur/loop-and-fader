# Loop & Fader – ops daily log (Operator runs Mon/Thu)

Newest entries at the bottom.

## 2026-12-07 (set-up)
- Repo scaffold built by the portfolio manager from the Saddle & Sundry architecture: build works (6 pages, 0 guides), brand check OK. Not live: no repo/domain yet (L-00, L-01).

## 2026-12-10 (Thu, Operator)
- Checks: build passes (11 pages, 5 guides, brand check OK). Last GitHub Pages deployment (fe79528, 9 Dec) = success at https://loopandfader.co.uk/ (via the deployments API – the Pages API is blocked from cloud runs). Direct 200 checks of home, /links.html and guides: **not verified** – the cloud proxy refuses loopandfader.co.uk (403).
- Numbers: none – GoatCounter not set up (L-04, waiting on Dylan for the site + read-only token).
- Growth action: seasonal featuring for Christmas set-up help (until 31 Dec). Home page now has a "New DJ controller for Christmas? Start here" strip (FLX4 set-up, software choice, first mix, legal music, controller ladder). /links.html featured list was empty – now 4 Christmas-led buttons (utm_source=social) ahead of the Social producer's first run on Sat 12 Dec. Swap to New Year "learn to DJ/produce" on 1 Jan (next Operator run after: Mon 4 Jan at the latest; Thu 31 Dec run should do it if possible).
- Note for runs: deployment health = `gh api repos/walkthedinosaur/loop-and-fader/deployments?per_page=1` then its /statuses (needs add_repo push first).
- Blocked: L-04 GoatCounter (Dylan). L-06 Search Console (Weekly review records → Dylan).
