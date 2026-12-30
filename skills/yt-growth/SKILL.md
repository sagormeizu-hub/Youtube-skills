---
name: yt-growth
description: Sophisticated growth strategy — which surface each video is built for (Browse, Suggested, Search, Shorts), session chains, topical authority clusters, cadence the creator can hold, funnel roles for long-form vs Shorts, and one-variable experiments with a decision date. Use for channel strategy, growth plans, why growth stalled, or planning a series.
category: video
version: 3.0.0
---

# yt-growth — Strategy Before Uploads

## When to use

- "How do I grow faster / get more views / go viral?"
- Planning a series, a month of uploads, or a new channel direction.
- Growth stalled and packaging/retention already look healthy.

## The honest model

YouTube does not rank "views". Each surface predicts satisfied
watch time per impression, and the surfaces want different things:

| Surface | Wins on | Build for it with |
|---|---|---|
| Browse (home) | CTR × retention, persona match | Packaging (`yt-package`), broad-appeal topic |
| Suggested | Session continuation, topical adjacency | Series, end screens, next-video tease |
| Search | Query satisfaction, chapters | Keywords/entities (`yt-keywords`, `yt-seo`) |
| Shorts feed | Swipe-away rate, loops | First-frame hook, loop design (`yt-shorts`) |
| Notifications | First-hour open rate | Returning-viewer loyalty, community posts |

A video strong on one surface can be dead on another. Name the
primary surface before production; judge results on that surface's
metric, not on raw views. Fast growth is a probability game played
repeatedly: more well-packaged attempts, measured honestly, winners
repeated with variation. No strategy guarantees virality.

## Method

1. **Read the profile and the last 10 uploads.** Median views, CTR,
   APV, returning-viewer share, traffic-source split. Strategy from
   the channel's own baseline, never from guru benchmarks alone.
2. **Pick the growth lever.** Exactly one per cycle:
   impressions (topic/outlier evidence), CTR (packaging), watch time
   (hook/retention), session (series/playlists), or returning
   viewers (community/cadence). The weakest factor in
   `Impressions × CTR × Watch time × Session` goes first.
3. **Build topical clusters, not random uploads.** 4–8 videos around
   one viewer promise (e.g. "deadly North American predators",
   "ছোট্ট প্রাণীর নৈতিক গল্প") so Suggested can chain them and the
   channel reads as an authority on that promise. Each video links
   forward: end screen + pinned comment + playlist order.
4. **Assign funnel roles.** Shorts = discovery (reach, new faces);
   long-form = depth, revenue, loyal subscribers. A Shorts
   subscriber is not worth the same watch time; track the two
   separately and never let Shorts views inflate the growth story.
5. **Cadence the creator can hold 12 weeks.** Consistency beats
   volume: e.g. 1 long-form + 3 Shorts weekly, published a few hours
   before the audience's peak (USA evening for The Wild Instinct
   Doc; Bangladesh evening for cartoons). State both timezones.
6. **Experiments, one variable at a time.** Every growth claim gets
   a test: hypothesis, the single change, the metric, the sample
   (e.g. next 4 uploads), and a decision date. Log it in
   `templates/experiment-log.csv`. Thumbnail Test & Compare counts
   as an experiment, not a vibe.
7. **Double down on evidence.** When a video beats the channel
   median by 2×+, the next two uploads are variations on its topic,
   packaging angle, or format — while it is still warm. When three
   in a row miss, change the lever, not the channel.

## Output

- Current baseline (median CTR/APV/views, source split) with dates.
- The one lever chosen and why, in one paragraph.
- A 4-week plan: cluster, per-video surface, funnel role, publish
  slot in both timezones, experiment attached to each upload.
- What success looks like in numbers, and the decision date.

## Gate

Strategy is advice, not an upload. End with the plan and ask:
**ship it, or change it?** Nothing is scheduled until the creator
approves the plan.
