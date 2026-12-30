---
name: yt-seo
description: Write the upload description, honest tags, and search framing for a video, tested against the three queries it should realistically win.
category: video
version: 3.0.0
---

# yt-seo — Description, Tags, and Three Winnable Queries

## When to use

- A video is packaged and needs its upload description written.
- Search traffic matters for this topic, not only browse/suggested.
- An older video needs its description refreshed without re-uploading.
- Applies to English wildlife search and Bengali story search alike.

## Before you write

- Read `templates/channel-profile.md` first for target audience,
  language, primary keywords, and credit obligations.
- Never invent numbers. Search demand or competition figures come
  only from a research tool the user has connected, labelled as such.
- Package before production: the primary keyword is chosen with the
  title and thumbnail, then the description is written to match.
- Honest packaging: description and tags describe the video that
  exists. No keyword the footage or story does not deliver.
- One fix at a time: one description, ready to paste, per video.

## Workflow

1. Confirm the inputs: final title, primary keyword, chapter list
   (from `yt-chapters`), footage/music credits, and any disclosure
   the upload requires.
2. Write the **first two lines** as the hook plus the primary keyword
   in natural language. These lines are what search results and the
   watch page show before "…more" — they must sell the click honestly
   and stand alone without the title.
3. Follow with a short summary paragraph: what happens, who it is
   for, and the payoff, in the channel's voice. Wildlife: name the
   animal, behaviour, and place. Bengali story: name the characters,
   the problem, and the moral territory without spoiling the ending.
4. Paste the chapter block, then the credits and disclosure block
   verbatim: every licence-required attribution for stock footage
   and music, plus AI-content disclosure where YouTube requires it.
   Credits are never trimmed for neatness.
5. Tags, honestly: the primary keyword, three to five long-tail
   variants a real viewer would type, and the series/channel terms.
   Say plainly in the output that tags carry little weight now; they
   are hygiene, not a growth lever, and stuffing them helps nothing.
6. Run the **three-queries test**: name the three searches this video
   should realistically win, given its title, first two lines, and
   chapters. For each, check the words a viewer types actually appear
   in the package. If a query cannot be won honestly, drop it and
   say why instead of forcing keywords in.
7. Close with at most three relevant hashtags and one line pointing
   to the next video or playlist.

## Output

- Paste-ready description: hook lines, summary, chapters, credits
  and disclosure, hashtags, next-video line.
- Tag list with a one-line honesty note on their limited weight.
- Three-queries test result: query, where its words appear, verdict.

## Gate

End with the description block and ask: ship it, or change it?
Nothing is pasted into YouTube until the user approves.

## Semantic SEO upgrades (v3)

- **Above-fold first**: the first 150 characters are all most
  viewers (and search) see — primary keyword, the promise, and a
  reason to expand, in that order.
- **Entities, not keyword stuffing**: name 5–10 related entities a
  viewer would recognise (species, place, behaviour, series,
  character, moral) naturally across description and captions so
  the topic classification is unambiguous.
- **Chapters as Key Moments**: 0:00 first, ≥3 chapters, ≥10s
  apart, descriptive labels — validated by `tools/seo_lint.py`
  together with hashtag count (≤3), tag length (≤500 chars, first
  tag = exact primary keyword), and description length.
- **Surface honesty**: Search titles front-load the query phrase;
  Browse titles front-load emotion. Say which surface the package
  targets (`yt-growth`) instead of writing one title for both.
- **Translated metadata** only where audience data shows demand;
  captions uploaded as a real track (`yt-production`), never
  auto-captions alone.
