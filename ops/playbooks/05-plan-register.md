# 05 – Plan register (Loop & Fader)

Every run: do your own OPEN rows that are due, tick them in the same commit, add a row for every new commitment.
Owners: DYLAN · OPERATOR (Mon/Thu) · CONTENT (Wed/Sat) · REVIEW (Sun – growth + SEO + CEO).
Status: OPEN / DONE <date> – <evidence> / LATE / BLOCKED – <on what>.
Set up 7 Dec 2026. Launch target: **Wed 23 Dec 2026** – catch people who get a DJ controller or studio kit for
Christmas and search "how do I set it up" from 25 Dec, then New Year "learn to DJ / make music" resolutions.

| # | Item | Owner | Due | Status |
|---|---|---|---|---|
| L-00 | One setup chat (Dylan pastes ops/team/SETUP-CHAT.md into a new Claude chat with GitHub): repo created and pushed, Pages on, the 3 team tasks created, Portfolio manager covers Loop & Fader | DYLAN | Wed 9 Dec 2026 | DONE 7 Dec 2026 – repo walkthedinosaur/loop-and-fader pushed, Pages on main /docs, tasks "Loop & Fader – Content producer", "Loop & Fader – Operator", "Loop & Fader – Weekly review" created, Portfolio manager covers Loop & Fader |
| L-01 | Name + domain: approve "Loop & Fader" (or pick Cue & Crate) and buy loopandfader.co.uk on his Cloudflare account (DNS only – never proxied). Spend: yearly .co.uk fee, price not verified | DYLAN | Fri 11 Dec 2026 | DONE 8 Dec 2026 – name Loop & Fader kept; loopandfader.co.uk bought on Cloudflare (DNS only); live over HTTPS (L-02) |
| L-02 | Domain bought → DNS for GitHub Pages (4 A records + www CNAME; give Dylan the exact records if he must enter them), set DOMAIN_LIVE = True in build.py (writes docs/CNAME), custom domain set, HTTPS enforced, site returns 200 | OPERATOR | first run after L-01 | DONE 8 Dec 2026 (Cloudflare, HTTPS enforced) |
| L-03 | Amazon: create tracking ID loopandfader-21 on the shared Associates account and add loopandfader.co.uk to the account's website list (account setting → Dylan's yes; can be done by Claude in Chrome on his Mac in one chat) | DYLAN | before launch (Mon 21 Dec) | DONE 9 Dec 2026 – tracking ID loopandfader-21 created and https://loopandfader.co.uk added to the website list (Dylan asked; done in his Chrome) |
| L-04 | GoatCounter: add the site "loopandfader" on the shared GoatCounter account, create a read-only API token and paste it into the setup chat (token goes ONLY into the Operator and Weekly review task prompts, never the repo); then set GOATCOUNTER in build.py | DYLAN → OPERATOR | before launch | OPEN |
| L-05 | 8 launch guides live (3 live 8 Dec 2026: how-to-set-up-ddj-flx4, your-first-dj-mix, rekordbox-vs-serato-vs-djay-vs-virtualdj) and checked (content plan wave 1: set-up guides for the most-gifted beginner controllers, first mix, software choice, legal music, budget ladder) – links open, prices dated, specs sourced, "Ad" present | CONTENT | Sat 19 Dec 2026 | OPEN |
| L-06 | Search Console (Domain property via DNS TXT) + Bing import; sitemap submitted; IndexNow after every publish | REVIEW (records) → DYLAN (paste TXT, ~5 min) | first Sunday after L-02 | OPEN |
| L-07 | Profile picture (static/profile-picture.png, 1200×1200 from the logo) for OG images; home page "#guides" grid fills from guides | OPERATOR | Thu 10 Dec 2026 | DONE 8 Dec 2026 – static/profile-picture.png rendered from logo.svg; guides grid shows 3 guides |
| L-08 | Pinterest: Dylan creates a free business account @loopandfader (agents never create accounts); boards per content-plan pillar; claim the domain; RSS feeds per board (free route, as Saddle & Sundry) | DYLAN → OPERATOR | after launch, by Sun 10 Jan 2027 | DONE 8 Dec 2026 – @loopandfader business account + 4 boards, connected to Buffer (domain claim still to do) |
| L-09 | Standing posting permission for agents (Pinterest via RSS only to start) recorded in 00 | DYLAN | with L-08 | DONE 8 Dec 2026 – Dylan asked for the social team; posting via Buffer to L&F's 3 channels recorded in 00 |
| L-10 | Affiliate programmes beyond Amazon: list UK music retailers on Awin/other networks with terms, cookie, rate, entry requirements (opened today) → one batched recommendation; apply only after Dylan's yes and once the site has ~20 guides | REVIEW | Sun 17 Jan 2027 | OPEN |
| L-11 | Weekly review writes ops/reports/weekly-YYYY-MM-DD.md every Sunday (numbers, register, next week's plan, ONE approval list) so the Monday portfolio brief can carry it | REVIEW | every Sun from 13 Dec | OPEN |
| L-12 | Restyle pin palettes in tools/make_pins.py to the studio look (graphite/amber/teal; contrast checks pass) before the first pin | CONTENT | before L-08 | OPEN |
| L-13 | Content plan waves 2–4 (buying ladders, home studio, technique) – 2 guides a run, quality first; target 20 guides by Sat 16 Jan 2027, 40 by end of Feb | CONTENT | rolling | OPEN |
| L-14 | 3-month review: keep / change / stop, judged on Google impressions, visits, Amazon clicks and orders (first-sale target: by end of March 2027) | REVIEW | Sun 7 Mar 2027 | OPEN |
