# Metrics matrix and decision rules

Track every video in `templates/metrics-tracker.csv`. Review at 24h,
72h, 7d, and 28d. Judge against the channel's own median, not
internet benchmarks; the ranges below are diagnostic starting points.

| Metric | What it tells you | Healthy signal (diagnostic) |
|---|---|---|
| Impressions | Is YouTube testing the video? | Growing over 72h |
| CTR | Packaging strength | ~4–10% browse; below own median = fix packaging |
| Retention at 0:30 | Hook strength | Majority still watching; hook leak under ~25% |
| Avg. view duration / % viewed | Retention architecture | ~40–60%+ of length on a 5-min video |
| Watch hours | Monetization progress | Steady accumulation |
| Views velocity (24h/48h) | Breakout signal | Accelerating, not flat |
| Traffic source | Browse vs Search vs Suggested vs Shorts | Suggested/Browse growth = recommendation fit |
| Audience geography | USA share (wildlife channel) | Rising USA % confirms targeting |
| Subs per 1,000 views | Channel promise clarity | Compare across own videos |
| Likes/comments/shares per 1,000 | Emotional trigger worked | Shares = strongest viral signal |
| RPM / revenue | Earnings quality | Only from real Studio data |

## Decision rules (one variable at a time)

- **Low CTR + high retention** → packaging is weak: swap thumbnail
  first, then title. Keep the video.
- **High CTR + low 0:30 retention** → packaging over-promises or the
  hook is slow: fix hook/promise match next video; consider a more
  honest thumbnail on this one.
- **Low impressions + good CTR/retention** → topic demand or audience
  fit: strengthen outlier research and series linkage.
- **Good views + low subs/1k** → one-off topic, weak channel promise:
  add series framing and a next-video tease.
- **Shorts high + long-form flat** → funnel broken: tighten the
  Short's tease and pinned link to the full video.
- Never delete a slow video in its first weeks; packaging swaps and
  suggested traffic often revive it. Never judge on <24h data.
