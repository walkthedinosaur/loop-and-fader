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

## 2026-12-14 (Mon, Operator)
- Checks: build passes (13 pages, 7 guides, brand check OK). **Last Pages deployment (b5787b6, weekly review 13 Dec) FAILED** – the "Deploy to GitHub Pages" step hit GitHub's 10-minute timeout (build and upload were fine; run 49151856244). The previous deploy (ffa0b99, 12 Dec) succeeded, so the site should still be serving the 12 Dec build; the 13 Dec internal-link changes were not live. This run's push (b8a19e0) redeployed successfully, so the 13 Dec changes are now live too. Direct 200 checks of home, /links.html and guides: **not verified** – the cloud proxy refuses loopandfader.co.uk (403).
- Numbers: none – GoatCounter not set up (L-04, waiting on Dylan for the site + read-only token).
- Growth action: L-15 (past-due today) done – build.py now holds back guides with a future `date`, so the Content producer can queue guides ahead and they publish one a day on the next build on/after their date.
- Blocked: L-04 GoatCounter, L-06 Search Console, L-16 Buffer connector – all on Dylan (weekly-2026-12-13.md approval list).

- 14 Dec 2026: Tempokey free key & BPM finder added at /tempokey/ (static/tempokey/index.html, built into docs). Nav link + sitemap entry in build.py. Amazon links use loopandfader-21 with Ad label. Pro section is a "coming soon" teaser only (no payments).

## 2026-12-17 (Thu, Operator)
- L-04 done: GOATCOUNTER = "loopandfader" in build.py; count script checked in docs/index.html, /links.html, guides and /tempokey/ (added to the static Tempokey pages, with amazon-tempokey click events). Register ticked; 00 updated (task replacement, Buffer, 14 Dec money decisions).
- Checks: build passes (15 pages, 9 guides incl. bedroom-dj-producer-speakers-uk, now past its 17 Dec date – L-05 follow-up confirmed in the build; brand check OK). Deployment status checked after push (see below). Direct 200 checks: **not verified** (proxy refuses the domain).
- Numbers: **not verified** – the cloud network policy refuses loopandfader.goatcounter.com (403), so the GoatCounter API can't be read from runs until Dylan allows that host in the project's cloud environment. Counting itself starts from this deploy.
- Growth action: /links.html featured list gets the £200–£300 controller guide (Christmas money, Dylan's gear priority) and the Hercules Inpulse 300 MK2 set-up guide, ahead of Christmas Day set-ups. Swap to New Year "learn to DJ/produce" from 1 Jan.
- Blocked: GoatCounter API host (Dylan, environment network setting); L-06 Search Console (Dylan).

## 2026-12-21 (Mon, Operator)
- Checks: build passes (17 pages, 11 guides, brand check OK, new link check OK). Last 3 Pages runs succeeded (latest 66f2389, weekly review 20 Dec). Direct 200 checks: **not verified** (the cloud proxy refuses the domain).
- Numbers (GoatCounter API, 15–21 Dec, includes our own checks): 18 visits (17 Dec 8, 19 Dec 1, 20 Dec 9, others 0). Top pages: home 5, bedroom-dj-producer-speakers-uk 3, your-first-dj-mix 2, five other guides 1 each. Amazon click events 3 (best-beginner-dj-controllers-uk, how-to-set-up-numark-mixtrack-pro-fx, bedroom-dj-producer-speakers-uk). Referrers: 12 unknown, 4 own site, 1 Facebook, 1 l.meta.ai.
- Register: no OPERATOR rows open. L-05 (full launch) already DONE 16 Dec.
- Growth action: automation backlog item 1 done – tools/check_links.py, now run at the end of every build (fails the build on a broken internal link, an unreplaced shortcode, an Amazon link without tag/sponsored/click event, or a guide with no affiliate link or Ad line). Tested by injecting a broken link and an untagged Amazon link (4 FAILs caught). External run: only 2 outside links in the built pages (Instagram, AdSense script), both refused by the cloud proxy, so not verified.
- Next run (Thu 24 Dec): improve the most-visited guide (bedroom-dj-producer-speakers-uk). New Year featuring swap from 1 Jan.
- Blocked/on Dylan: L-06 sitemap submit + Bing import; Pinterest domain claim; close stale PR #1 (weekly-2026-12-20.md approval list).

## 2026-12-24 (Thu, Operator)
- Checks: build passes (19 pages, 13 guides, brand and link checks OK). Last 3 Pages runs before this one succeeded (latest 5867da2, 23 Dec). Home, /links.html and 3 guides (gear ladder, DDJ-FLX4 set-up, headphones) loaded normally through the web reader; exact 200 codes **not verified** (the cloud proxy refuses direct requests to the domain).
- Numbers (GoatCounter API, 18–24 Dec, 24 Dec part-day to about 09:35, may include our own checks): 50 page visits (GoatCounter's total of 52 includes 2 click events). Top pages: home 15, dj-gear-ladder-bedroom-to-club 8, where-to-get-music-to-dj-with-legally-uk 5, how-to-set-up-ddj-flx4 4, bedroom-dj-producer-speakers-uk 4. Amazon click events 2 (best-beginner-dj-controllers-uk, how-to-set-up-numark-mixtrack-pro-fx). Referrers: Facebook 18, unknown 16, own site 17, l.meta.ai 1.
- Register: no OPERATOR rows open (L-05 done 16 Dec). L-06 note updated: sitemap and Bing import are done.
- Growth action: improved the gear ladder, now the most-visited guide (it had taken over from the speakers guide named on 21 Dec, 8 visits to 4, with no Amazon clicks). Added a "Which step are you on?" box near the top with DDJ-FLX4 and XDJ-AN Amazon links and a link to the turntables guide. Prices reuse the 19 Dec checks.
- Also published by this build: dj-controller-vs-all-in-one-vs-turntables (held to today). /links.html: "Buying a controller as a gift?" reworded, since gift buying is over.
- Next run (Mon 28 Dec): bedroom-dj-producer-speakers-uk (buy links higher up). Swap home and /links.html from Christmas to New Year "learn to DJ/produce" from 1 Jan – first run after that is Mon 4 Jan.
- Blocked: nothing on Dylan from this run.

## 2026-12-28 (Mon, Operator)
- Checks: build passes (21 pages, 15 guides, brand and link checks OK). Last 3 Pages runs before this one succeeded (latest f3efba1, 27 Dec). Home, /links.html, speakers and audio interface guides loaded normally through the web reader (2 guides checked, not 3); exact 200 codes **not verified** (the cloud proxy refuses direct requests to the domain).
- Numbers (GoatCounter API, 21–28 Dec, 28 Dec part-day to about 09:35, may include our own checks): 60 page views, 0 so far on 28 Dec. Top pages: home 21, gear ladder 9, then controller vs all-in-one vs turntables, DDJ-FLX4 set-up and music legally 4 each. Amazon click events 0. Referrers: Facebook 28, unknown 16, own site 15, Yahoo 1.
- L-25 (Operator part) done: click tracking has worked on the live site – GoatCounter holds 3 amazon-* events (speakers 17 Dec, controllers and Numark 20 Dec) and the link and count code in build.py hasn't changed since the first scaffold. So the 0 clicks since 21 Dec look like no clicks rather than broken tracking. No test click was made. The count script itself (gc.zgo.at) can't be loaded from the cloud, so today's behaviour is inferred, not tested.
- Growth action: bedroom-dj-producer-speakers-uk now has a "Which pair suits you?" box straight after the short answer, with Amazon links for the Eris 3.5, DM-40D-BT and HS5 (the first buy link used to be more than halfway down). It replaces the single-pick box lower down. Prices reuse the 16 Dec checks; none were re-dated. Phone layout checked.
- Next run (Thu 31 Dec): rebuild, publish anything held back, prepare the New Year wording for home ("Got a controller for Christmas?") and /links.html (two Christmas lines). It goes live on Mon 4 Jan.
- Blocked: L-24 (AdSense reason) is with Dylan, due 3 Jan. Nothing new.

## 2026-12-31 (Thu, Operator)
- Checks: build passes (23 pages, 17 guides, brand and link checks OK). Latest finished Pages run before this one succeeded (0dc16ed, 30 Dec). Home, /links.html and 3 guides (turntables, Numark set-up, MIDI keyboards) loaded normally through the web reader; exact 200 codes **not verified** (the cloud proxy refuses direct requests to the domain).
- Numbers (GoatCounter API, 24–31 Dec, 31 Dec part-day to about 09:35, may include our own checks): 26 page views, 8 of them since 28 Dec. Top pages: home 12, controller vs all-in-one vs turntables 4, Numark set-up 3, your first DJ mix 2, five other guides 1 each. Amazon click events 0. Referrers: Facebook 14, unknown 9, Yahoo 1, Pinterest 1, own site 1.
- Also published by this build: best-microphone-home-vocals-podcasts-uk (held to today).
- Growth action: New Year swap for home and /links.html is built in and dated. build.py now understands `<!--until:DATE-->…<!--/until-->` and `<!--from:DATE-->…<!--/from-->`, so the Christmas wording stays today and the New Year wording ("Learn to DJ in 4 steps", "Start making music", first mix and home studio at the top of /links.html) appears on the first build from 1 Jan – normally Sat 2 Jan's content run, not Mon 4 Jan. Checked by building as 2 Jan (phone and desktop). Christmas wording in the FLX4 set-up guide and the £200–£300 controller guide title made evergreen.
- Next run (Mon 4 Jan): confirm the New Year wording is live; then remove the expired `until` blocks and add a buy box or clearer links to the most-visited guide that lacks one (Numark set-up looks next).
- Blocked: L-24 (AdSense reason) is with Dylan, due 3 Jan. Nothing new.
