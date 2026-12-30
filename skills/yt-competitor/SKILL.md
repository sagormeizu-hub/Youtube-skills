---
name: yt-competitor
description: Competitor pattern extraction — what rival channels' outliers share (topic, title shape, thumbnail language, hook, length, cadence), entity/topic gaps nobody covers, and format-market fit for our two channels. Evidence-labelled, never copied. Use for niche research or before entering a topic.
category: video
version: 3.0.0
---

# yt-competitor — Patterns, Not Copies

## When to use

- Entering a niche or topic; choosing the next cluster.
- "What are the big channels doing that we are not?"
- Before a series: is there a gap worth owning?

## Method

1. **Pick 5–8 true competitors**: same viewer promise, similar or
   larger size, active in the last 90 days. For wildlife: English
   animal-documentary channels aimed at USA viewers. For cartoons:
   Bengali animated story channels. Name why each qualifies.
2. **Collect their outliers, not their averages.** Each channel's
   top videos by multiple over its own median (use
   `yt-viral/tools/outlier.py`). A 50k-view video on a 5k-median
   channel teaches more than a 2M video on a 2M-median channel.
3. **Extract the pattern per outlier**: topic angle, title formula,
   thumbnail language (subject, text words, colours), first-30s
   hook shape, length, upload slot, series or standalone. Table it;
   label every figure with source and date.
4. **Find the gaps**: entities/topics viewers search for that no
   competitor covers well; formats everyone uses badly (e.g. strong
   topic, weak thumbnail); audiences underserved (e.g. USA viewers
   for lesser-known predators; Bengali moral stories with real
   animation instead of slideshows).
5. **Judge format-market fit for us**: can we produce this format
   honestly with our route (licence-safe footage / 2D animation),
   at our cadence, better packaged? A pattern we cannot execute is
   trivia, not strategy.
6. **Moat check**: what would still be ours if everyone copies the
   topic — voice, series characters, packaging style, upload slot,
   community. Recommend the angle with a moat, not just a gap.

## Rules

- Patterns are fair game; scripts, thumbnails, and footage are not.
  Never copy a competitor's title verbatim, trace their thumbnail,
  or reuse their clips. Transform or do not ship.
- Public listings and connected analytics only. No scraping behind
  logins, no bought data, no invented competitor numbers.

## Output

- Competitor table: channel, size, median, outlier multiple, date.
- Pattern summary: the 3–5 shared traits of the outliers.
- Gap list ranked by (demand evidence × our ability to execute).
- One recommended angle with its moat, handed to `yt-growth` for
  the cluster plan and `yt-package` for packaging.

## Gate

End with the recommended angle and ask: **ship it, or change it?**
