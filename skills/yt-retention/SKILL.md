---
name: yt-retention
description: Read a YouTube audience-retention export to find where viewers actually leave, name the one biggest fix, and route packaging problems to yt-package.
category: video
version: 3.0.0
---

# yt-retention — Where Viewers Actually Leave

## When to use

- A video has enough views for a retention curve worth reading.
- Views arrive but average view duration or percentage viewed is weak.
- You want evidence, not opinion, about which scene loses people.
- Works for The Wild Instinct Doc documentaries and Bengali cartoons.

## Before you write

- Read `templates/channel-profile.md` first; judge against this
  channel's own history, not internet benchmarks.
- Never invent numbers. Every figure comes from the export the user
  provides or from the tool output below, labelled with its source.
- Package before production: retention fixes feed the next video's
  packaging and hook, they do not rescue a misleading title.
- Honest packaging only. A curve that crashes after the click usually
  means the promise and the opening disagree.
- One fix at a time. This skill ends with a single biggest fix.

## Workflow

1. Ask for the retention export (CSV from YouTube Studio) plus the
   video's title, thumbnail text, length, and transcript or scene list.
   If there is no export, say so and stop; do not estimate a curve.
2. Run the bundled tool from this skill folder:

   ```text
   python3 tools/retention.py <retention.csv>
   ```

3. Read the curve in three zones:
   - **Hook leak (0:00–0:30):** how much of the audience survives the
     opening. A steep early drop means the hook, the first visual, or
     the title/thumbnail promise failed — not the middle of the video.
   - **Cliffs:** sudden step-downs at a timestamp. Match each cliff to
     what is on screen and being said at that second: a slow stock
     shot, a repeated fact, a scene change in the cartoon, a long
     pause before a payoff.
   - **The slide:** a steady bleed with no cliffs. That points to
     pacing overall — scenes too long, payoffs too far apart, no
     re-hook every 60–90 seconds.
4. Compare shape, not just totals: a 5-minute wildlife film and a
   5-minute moral story should hold differently, and a Shorts-fed
   audience behaves differently from search traffic. Note the traffic
   source if the user provides it.
5. Decide the route:
   - Hook leak with decent later retention → packaging problem.
     Send it to `yt-package` with the exact mismatch named.
   - Cliffs at specific scenes → production problem. Name the scene,
     the second, and the replacement beat for the next video.
   - Uniform slide → structure problem. Shorten scenes, move the
     first payoff earlier, add re-hooks.
6. Pick ONE biggest fix: the change expected to recover the most
   watch time on the next upload. Everything else goes in a short
   "later" list, unranked, so it does not dilute the fix.

## Output

- Three-zone reading: hook leak, cliffs (timestamp + what was
  happening), slide, each tied to a number from the export.
- The single biggest fix, stated as an action for the next video.
- Route note: stay here, or hand to `yt-package` and why.
- A short "later" list of secondary observations.

## Gate

End with the one fix and ask: ship it, or change it?
Nothing is edited or re-uploaded until the user decides.

## Benchmarks and cliffs (v3)

- Read APV against length-matched expectations, then against the
  channel's own median — the median is the verdict, benchmarks are
  only a sanity check. For ~5-minute videos, ≥55% APV is strong,
  45–55% healthy, under 35% a structural problem.
- **0:30 retention** is the hook's report card: target roughly
  70% still watching. Below that, re-cut the opening (`yt-script`
  intro system) before touching anything later.
- A **cliff** — a drop of ~10 points within a few seconds — marks
  a scene, not a statistic: name the second, what was on screen,
  and the replacement beat. Flat slide means pacing; cliff means
  a broken promise or a boring shot.
- Judge CTR by surface (Browse ≠ Search ≠ Suggested) and never
  fix retention with a stronger title — that buys click-aways.
