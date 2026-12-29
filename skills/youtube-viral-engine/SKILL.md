---
name: youtube_viral_engine
description: End-to-end YouTube growth system — outlier and keyword research, scroll-stopping hooks scored against 24 formulas, title + thumbnail packaging linted as one pair, retention-mapped scripts, edit/chapter/Shorts tools, comment triage, weekly planning, channel audit, upload package, and a CTR/retention metrics matrix with decision rules. Use for any YouTube idea, script, title, thumbnail, hook, keyword, upload, or performance review, including The Wild Instinct Doc English wildlife documentaries for a USA audience and Bengali cartoon/moral-story videos.
category: video
version: 2.0.0
---

# YouTube Viral Engine v2

One master skill routing to twelve specialist skills, six runnable
Python tools, and one shared channel profile — so every video is
researched, packaged, hooked, retention-mapped, uploaded, and
measured the same disciplined way.

## Honest promise

Never guarantee "viral". No one controls YouTube's recommendation
system. This pack maximizes the probability of a breakout and makes
winners repeatable and losers instructive. Tool scores are heuristics
that separate weak packaging from strong packaging; a high score is
not a promise, a low score is a reason to look again.

```text
Views = Impressions x CTR x Watch time per view x Session continuation
```

Impressions come from topic/outlier evidence, CTR from the
title + thumbnail pair, watch time from the hook and retention
architecture, session continuation from series, playlists, end
screens, and the next-video tease. Fix the weakest factor first.

## Shared rules (every skill in this pack)

1. **Channel profile first.** Read `templates/channel-profile.md`
   before writing anything: two channels, audiences, voice, banned
   claims, formats. A script in the wrong voice is worse than none.
2. **Never invent a number.** No invented views, search volumes,
   results, or sources. Label figures with source and date.
3. **Package before production.** Topic, keyword, title + thumbnail
   pair, hook, retention map, scorecard, build, upload, measure.
4. **The gate.** Nothing publishes itself. Every run ends with a
   copy-paste-ready block and: **ship it, or change it?** Long builds
   start only after plan approval.
5. **Honest packaging.** Promise only what the video delivers. Verify
   a signature shot exists before promising it on a thumbnail.
6. **One fix at a time.** Audits and retention reviews end in the
   single biggest fix. Change one variable, re-measure, decide.

## Master + twelve specialist skills

| Skill | Job | Tool |
|---|---|---|
| `youtube-viral-engine` | Orchestrator: route, score, decide | scorecard |
| `yt-keywords` | Professional keyword research (vidIQ + autocomplete) | - |
| `yt-viral` | Outliers ranked by multiple over channel median | `outlier.py` |
| `yt-script` | Five hooks off 24 formulas, scored; spoken script | `hookscore.py` |
| `yt-package` | Title + thumbnail as one linted pairing | `title_lint.py` |
| `yt-edit` | Transcript to edit decision list | `deadair.py` |
| `yt-chapters` | Chapters validated to actually render | `chapters.py` |
| `yt-retention` | Hook leak, cliffs, slide, one fix | `retention.py` |
| `yt-shorts` | Self-contained Shorts inside a long video | hookscore |
| `yt-seo` | Description, tags, three queries to win | - |
| `yt-comment` | Comment triage, replies in creator voice | - |
| `yt-plan` | Week sized to real hours | - |
| `yt-audit` | Whole channel, ending in ONE fix | lint + hookscore |

## Channels (defaults)

- **The Wild Instinct Doc** — English wildlife documentaries for USA
  viewers, ~5 minutes, real licence-safe stock footage, English
  narration. Country of Residence stays Bangladesh (viewer country
  drives recommendations and RPM). Never promise realistic AI video
  generation for this account; it is unavailable.
- **Bengali cartoon / moral stories** — full 2D animation, characters
  move and talk, Bengali voice and subtitles. Never a slideshow
  presented as a video.

Ask one short question only when the channel choice changes language,
packaging, or audience and is genuinely unclear.

## Workflow

1. Research (`yt-viral` + `yt-keywords`): top 3 topics with evidence,
   one recommendation.
2. Package (`yt-package`): ten titles, linted, top 3 pairs with
   thumbnail briefs, one recommended.
3. Hook + script (`yt-script`): five hooks scored, top two shown;
   beat-by-beat script with `[ON SCREEN: ...]` and runtime estimate.
4. Scorecard (`templates/scorecard.md`): /100 before building; below
   70, repackage or pick another topic.
5. Produce honestly: style, length, route, cost/time, gaps stated
   before building; verify the file plays on a phone.
6. Upload package (`yt-seo`, `yt-chapters`,
   `templates/upload-package.md`): description, chapters, credits,
   pinned comment, end screen, schedule in both timezones.
7. Measure (`yt-retention`, `docs/metrics-matrix.md`): 24h/72h/7d/28d
   against the channel's own median; one variable at a time.
8. Compound (`yt-shorts`, `yt-comment`, `yt-plan`, `yt-audit`).

## Guardrails

No bought engagement; no reused content without transformative
narration/editing; licence credits in the description; AI disclosure
where required; made-for-kids trade-off checked for cartoons;
earnings only from real Studio data; research reads public listings
and connected analytics only, never the creator's credentials.

## How to respond

Match the creator's language in conversation (Bengali/Banglish);
packaging in the channel's language. Lead with the recommendation
and evidence, show scores with reasoning, state limits early, end at
the gate: **ship it, or change it?**
