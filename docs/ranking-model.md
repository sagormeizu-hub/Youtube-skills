# Ranking model — what each surface rewards

Synthesised for this pack from YouTube's public creator guidance and
observed recommender behaviour. Benchmarks are heuristics; the
channel's own median is always the verdict.

## Surfaces

| Surface | Objective | Dominant signals | Our lever |
|---|---|---|---|
| Browse | Session watch time, return rate | CTR, retention, persona match, freshness | `yt-package`, broad topic |
| Suggested | Next-video watch time | Topical adjacency, session chains | Clusters, end screens (`yt-growth`) |
| Search | Query satisfaction | Entity/keyword match, APV for the query, chapters | `yt-keywords`, `yt-seo` |
| Shorts | Low swipe-away, loops | First-frame hook, loop design, captions | `yt-shorts` |
| Notifications | First-hour opens | Subscriber affinity, community warmth | `yt-community` |

## Signal tiers (rough order)

1. **Watch time and session**: APV/AVD, 0:30 retention (~70%
   target), cliffs, session continuation, returning viewers.
2. **Packaging**: surface-specific CTR; title/thumbnail as one
   honest promise; Test & Compare by watch-time share.
3. **Engagement velocity**: first-hour comments and replies, pinned
   comment replies, shares, playlist adds, subscribe-per-1000-views.
4. **Metadata semantics**: above-fold description, entities,
   chapters/Key Moments, captions, correct language/category.
5. **Channel signals**: topical authority concentration, cadence
   consistency, playlist binge-ability, community activity.
6. **Technical and safety**: 1080p+ master, −14 LUFS, truthful
   made-for-kids flag, AI disclosure, licence credits, no claims
   capping reach.

## Suppressors

Over-promising titles (fast click-away), slow intros, keyword
stuffing, misleading thumbnails, random uploads with no cluster,
Shorts and long-form with no through-line, quiet audio, reused
content without transformation.

## Amplifiers

Flat or rising mid-video retention, chapters, end screens that
continue the session, recognisable packaging style, first-hour
comment replies, winners repeated with variation while warm.
