# One-time setup chat for Loop & Fader (register L-00)

Dylan: open a NEW Claude chat that can use GitHub (the same kind of chat you used to set up Saddle & Sundry), attach
**loop-and-fader.zip**, paste everything below the line, and approve what it asks. About 10 minutes.

---

Please set up my new site Loop & Fader from the attached loop-and-fader.zip. It's built and ready; you just need to
put it on GitHub and start its team. Use only the walkthedinosaur GitHub account.

1. Create a new PUBLIC repo walkthedinosaur/loop-and-fader (public is needed for free GitHub Pages). Add it to this
   chat's repositories with push access.
2. Unzip the attachment: it holds one folder, loop-and-fader/, whose contents are the repo root, run `python3 build.py` (it must end with
   "brand check … OK"), commit as "Loop & Fader agents" <walkthedinosaur@users.noreply.github.com> with the message
   "Initial scaffold (portfolio manager, 7 Dec 2026)", and push to main.
3. Turn on GitHub Pages for main /docs (GitHub API). Don't set a custom domain yet – the domain isn't bought.
4. Create three scheduled tasks, each running in the cloud with push access to walkthedinosaur/loop-and-fader. Copy
   each prompt EXACTLY from the "## Prompt" section of these files in the repo, with the schedule shown at the top of
   each file:
   - ops/team/content-producer.md → "Loop & Fader – Content producer"
   - ops/team/operator.md → "Loop & Fader – Operator"
   - ops/team/weekly-review.md → "Loop & Fader – Weekly review"
   Don't create any other tasks.
5. Change ONE existing task, "Portfolio manager – Monday brief", so it covers the new site (keep everything else in
   its prompt word for word):
   - In "PROJECTS IN SCOPE", after project 4, add: `5. Loop & Fader (planned domain loopandfader.co.uk; beginner
     DJs/producers; set up 7 Dec 2026) – repo walkthedinosaur/loop-and-fader; tasks named "Loop & Fader – …". It has
     NO CEO task: its Sunday "Weekly review" writes ops/reports/weekly-YYYY-MM-DD.md with its approval list, and YOU
     carry that to Dylan. Dylan's time budget for it is 2–3 hours a week at most – keep its asks batched and small.`
   - In step 2, add walkthedinosaur/loop-and-fader to the repos it clones (read-only), and say that for Loop & Fader it
     reads weekly-*.md instead of ceo-*.md, and a newest commit within 4 days counts as active.
   Give it read access to walkthedinosaur/loop-and-fader. Don't change any other task.
6. In ops/playbooks/05-plan-register.md mark L-00 DONE with today's date and the three task names, commit and push.
7. Tell me in three lines: the repo link, the github.io preview link, and the three new tasks with their next run times (and that the Portfolio manager now covers Loop & Fader).
