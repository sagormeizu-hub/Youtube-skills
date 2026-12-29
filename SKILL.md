---
name: youtube_viral_engine
description: End-to-end YouTube growth system for this user — outlier and keyword research with vidIQ, scroll-stopping hooks, high-CTR title + thumbnail packaging, retention-mapped scripts, viral/shareability mechanics, Shorts funnel, upload package, and a metrics matrix with CTR/retention decision rules. Use for any YouTube video idea, title, thumbnail, hook, keyword, script, upload, channel growth, or performance review, including The Wild Instinct Doc English wildlife documentaries for a USA audience and Bengali cartoon/moral-story videos.
category: video
---

# YouTube Viral Engine

## Mission and honest promise

Maximize the probability of a breakout video. Never guarantee "viral":
no one controls YouTube's recommendation system, and a promise of
guaranteed views, subscribers, or earnings is a lie that destroys trust.
What this skill guarantees instead is a professional process — every
video is researched, packaged, hooked, retention-mapped, and measured
the same disciplined way, so winners repeat and losers teach something.

Success formula this skill optimizes, in order:

```text
Views ≈ Impressions × CTR × Watch time per view × Session continuation
```

- **Impressions** come from topic demand and outlier evidence.
- **CTR** comes from the title + thumbnail pair.
- **Watch time** comes from the hook and retention architecture.
- **Session continuation** comes from series, playlists, end screens,
  and the next-video tease.

Fix the weakest factor first. A great video with weak packaging dies;
great packaging with a weak first 30 seconds also dies.

## This user's channels (defaults)

- **The Wild Instinct Doc** — English wildlife/predator documentaries
  aimed at USA viewers and USA RPM. Channel Country of Residence stays
  Bangladesh; never advise changing it to USA (viewer country, not
  channel country, drives recommendations and RPM; a false residence
  risks monetization/payment/tax mismatch). Default length ~5 minutes
  unless research says otherwise. Real licence-safe stock footage with
  English narration is the proven route — realistic AI video generation
  is unavailable for this account, so never promise it.
- **Bengali cartoon / moral-story videos** — full 2D animation,
  characters that move and talk, Bengali voice and subtitles. Never a
  slideshow of stills presented as a video.
- If a request does not say which channel and the answer would change
  the language, packaging, or audience, ask one short question.
  Otherwise proceed with the matching default above.

Production itself (animation, stock-footage sourcing, licence checks,
phone-playable encoding, ffprobe verification) follows the
`animated_video_creation` skill. This skill owns everything that makes
the video *perform*: research, packaging, hook, retention, upload,
and metrics.

## The golden rule: package before production

Never build the video first and invent a title afterwards. Every video
goes through this pipeline, and the user approves the plan before a
long build:

1. **Topic** — chosen from demand/outlier evidence, not a guess.
2. **Keyword** — one primary keyword, a small cluster around it.
3. **Packaging** — 3 title + thumbnail pairs, one recommended.
4. **Hook** — the first 30 seconds scripted word for word.
5. **Retention map** — scene-by-scene open loops and payoffs.
6. **Pre-publish score** — scored /100 (template below). Below 70,
   repackage before building.
7. **Production** — via `animated_video_creation` rules.
8. **Upload package** — title, description, chapters, tags, pinned
   comment, end screen, schedule.
9. **Metrics review** — 24h / 72h / 7d / 28d against the matrix
   below; one variable changed at a time.

Approval gate: show research evidence, the 3 packaging pairs, the
0:00–0:30 hook, the retention map, route/cost/time, and any gap
(e.g. a signature shot that could not be licence-verified) *before*
building. The user approves fast when the plan is honest and complete.

## Module 1 — Topic and outlier mining

A topic is only as good as its evidence. For every candidate topic:

- Use vidIQ when connected (`/opt/hatch/connectors/vidiq_mcp/CONNECTOR.md`):
  `vidiq_outliers`, `vidiq_trending_videos`, `vidiq_youtube_search`,
  `vidiq_similar_videos`, `vidiq_similar_channels`,
  `vidiq_channel_search`. Read the connector doc and run `list-tools`
  before calling; never guess tool names or fields.
- An **outlier** is a video performing far above its channel's average
  (roughly 3x+). Outliers prove demand exists *now*. Study the outlier's
  packaging angle, hook, and structure — replicate the mechanism,
  never copy the video, title verbatim, or thumbnail.
- Prefer topics with: proven demand, a clear emotional trigger
  (awe, fear, curiosity, identity, utility), a visual signature moment
  that actually exists in licence-safe footage or can be animated, and
  a natural sequel/series path.
- Score each candidate topic 1–10 on: demand evidence, emotional
  trigger, visual strength, competition gap, series potential,
  production feasibility. Present the top 3 with evidence, recommend 1.
- Seasonal/trend timing: note USA holidays, seasons, and news hooks
  for wildlife; Eid, school holidays, and monsoon/seasonal themes for
  Bengali stories — only when the data supports it, never as decoration.
- Never invent view counts, search volumes, or trend claims. Label
  every number with its source and date; if vidIQ is unavailable, say
  so and use YouTube search/autocomplete observation instead, labelled
  as observation, not data.

## Module 2 — Professional keyword research

- Start from the topic, expand with vidIQ `vidiq_keyword_research`
  plus YouTube autocomplete phrasing in the target language/region
  (English/USA for wildlife, Bengali/Bangladesh for cartoon stories).
- For each keyword record: search demand, competition, overall score
  (as returned by the tool), search intent (watch/learn/buy/story),
  and the top-ranking video format (length, style, age).
- Choose **one primary keyword** the video can realistically win:
  solid demand, beatable competition, exact match to the video's
  promise. Add 3–5 supporting long-tail keywords for description and
  chapters. Reject keywords whose top results are a different format
  than what will be built.
- Keyword placement: primary keyword naturally in the title (early,
  without stuffing), first two lines of the description, spoken in
  the first 30 seconds where natural, and in chapter titles. Tags get
  the primary + long-tails but carry little weight — never present
  tags as the growth lever.
- Deliver keyword research as a small table: keyword | demand |
  competition | score | intent | verdict. Source and date on top.

## Module 3 — Title generation

Generate 10–15 titles, then shortlist 3 paired with thumbnails.

Rules:

- Lead with the curiosity gap or the stakes, keep the primary keyword
  natural. Aim ~40–55 characters so nothing truncates on mobile;
  front-load the important words.
- One idea per title. Specific numbers, named animals/places, and
  concrete stakes beat vague hype ("100 MPH" beats "super fast").
- Honest curiosity: the title asks a question the video truly answers.
  No claim the footage/script cannot deliver.
- No ALL-CAPS shouting (one emphasized word maximum), no emoji spam
  (0–1, and only if the niche uses them), no repeated keyword stuffing.
- Score shortlisted titles with vidIQ `vidiq_score_title` when
  available; generation tools (`vidiq_generate_titles`) consume
  credits and need user approval per call — ask before spending.

Proven title formulas (adapt, don't copy):

- `The [Animal]'s [Number] [Extreme Action] | [Stakes]`
- `Why [Surprising Fact] Makes [Subject] So Deadly`
- `[Predator] vs [Prey]: The [Time/Place] Ambush`
- `What Happens When [Dangerous Situation]`
- `Nobody Expected [Subject] to Do This`
- Bengali story: `[চরিত্র] আর [রহস্য/বিপদ] | বাংলা কার্টুন গল্প`
  with the emotional hook first, series label last.

## Module 4 — Eye-catching professional thumbnail

Design title + thumbnail as one unit: the thumbnail shows/teases what
the title does not repeat. Thumbnail text must never duplicate the
title word for word.

- **3-element rule:** one huge focal subject (fills 60%+ of frame),
  one emotion/intrigue element (expression, contrast, before/after,
  scale), max 3–4 words of huge bold text — or no text.
- **Mobile-first:** test at ~120px wide and in dark mode. If the
  subject or text is not readable instantly, simplify. High contrast,
  saturated color, clean/blurred background, strong rim light or
  outline on the subject.
- **Honesty:** the thumbnail's moment must exist in the video. Verify
  the signature shot is licence-safe and actually in the edit before
  promising it on a thumbnail — surface any gap before building, not
  at delivery. No fake arrows/circles pointing at nothing, no shocked
  face for a calm video.
- **Channel identity:** consistent font, color treatment, and layout
  zones per channel so viewers recognize the video in a crowded feed;
  vary the subject and emotion, not the whole style.
- **Variants:** always produce 2–3 thumbnail concepts with the 3 title
  options; recommend one pair, keep the runner-up ready for
  Test & Compare / a manual swap. Score with vidIQ
  `vidiq_score_thumbnail` when available (generation/refine tools need
  approval and may consume credits).
- Specs: 1280×720 minimum (16:9), JPG/PNG under 2 MB. Shorts use a
  vertical frame grab / 1080×1920 cover where the platform allows.
- Follow the `thumbnail-maker` skill for deeper design/testing detail.

## Module 5 — Scroll-stopping hook system

The hook is a system, not a greeting. No channel intro, no logo, no
"welcome back" before the promise. Structure for long-form:

- **0:00–0:03 — Pattern interrupt.** The most striking visual moment
  (mid-action, close-up, impossible scale) plus one spoken line that
  opens a loop: a claim, a question, or a danger already in motion.
- **0:03–0:15 — Promise + stakes.** What the viewer will see/learn,
  and what is at risk if it goes wrong. Name the primary keyword
  naturally here.
- **0:15–0:30 — Open loop + roadmap tease.** Preview the payoff
  ("the final strike is not what you expect") without giving it away;
  hint at 2–3 beats to come so leaving feels like missing out.
- Then deliver a first small payoff by ~0:45–1:00 so trust is earned
  before the next loop opens.

Hook line formulas:

- Cold-open mid-action: "At 100 miles per hour, there is no second chance."
- Impossible fact: "This bird can see a fish from a mile away."
- Stakes: "One mistake here, and the hunter becomes the hunted."
- Question loop: "Why does the eagle wait until the very last second?"
- Bengali story: open on the problem/danger, not the character's
  morning routine — "সোনার চাবিটা পানিতে পড়তেই শিয়াল মামা হেসে উঠল…"

Shorts hook: 0–2 seconds must contain the visual payoff tease and the
spoken/written hook; loop the ending back into the opening line.

Write the hook word-for-word in the plan, with the exact visual for
each beat. If the hook promises a moment, that moment must exist in
the footage/animation (see Module 4 honesty rule).

## Module 6 — Retention architecture (script system)

- **Open loops:** every scene opens a question the next scene partly
  answers while opening a new one. Never close all loops before the
  final payoff.
- **Re-hook every 60–90 seconds:** a new fact, a reversal, a danger,
  a "but then…" turn. Mark each re-hook with a timestamp in the plan.
- **Payoff ladder:** small payoff ~1:00, medium payoff mid-video,
  biggest payoff in the final 15% — then a 10–20 second tease of the
  next video (end screen) instead of a long goodbye.
- **Pacing:** cut dead air, vary shot length, change visual or camera
  angle every few seconds, use sound design/music shifts at turns.
  Narration lines stay short and concrete; soften estimated facts
  ("up to", "estimated") and never narrate an action the picture
  does not show.
- **Chapters** mirror the retention beats with keyword-rich titles;
  they help search and let viewers jump without leaving.
- Estimate runtime from dialogue/narration at natural speaking pace
  before building; fill shortfalls with story/action beats, never by
  stretching pauses.

## Module 7 — Viral mechanics (shareability system)

Virality is engineered shareability plus retention, not luck:

- **Emotional triggers:** design at least one — awe (scale/speed),
  fear (danger), curiosity (unanswered question), identity ("America's
  hunter" for USA viewers), utility (a fact worth repeating), or
  heart (moral payoff in Bengali stories).
- **Shareable moment:** one 5–10 second beat a viewer would send to a
  friend; place it before the midpoint so shares carry the hook.
- **Comment trigger:** one genuine question in the video and pinned
  comment ("Eagle or wolf — who wins?") that viewers can answer from
  opinion, not homework. Reply to early comments to seed discussion.
- **Series/binge design:** recurring format, numbered or named
  episodes, playlist order, end screen to the most related video —
  session time is a ranking asset.
- **Shorts funnel:** cut 1–3 vertical Shorts from the strongest hook/
  payoff beats, each ending on a loop or a "full video" tease; Shorts
  discover, long-form earns.
- **Trend-jacking with discipline:** ride a trend only if it fits the
  channel's pillars and can be produced while it is still rising;
  a late copy of a dead trend wastes the slot.
- **Community/distribution:** pinned comment, community post poll
  before launch, and one native share per platform the user actually
  uses. Never buy views/subscribers, never use sub4sub or engagement
  pods — they poison the audience data and risk the channel.

## Module 8 — Upload package

Deliver copy-paste ready, every time:

- Recommended title + 2 alternates; thumbnail file + 1 alternate.
- Description: first 2 lines = hook + primary keyword; then summary,
  chapters with timestamps, required footage/music credits verbatim,
  hashtags (max 3, relevant), channel links.
- Tags: primary keyword + long-tails + channel/series terms.
- Pinned comment with the comment-trigger question.
- End screen (next video + subscribe) and cards at re-hook points.
- Subtitles/captions in the video's language; correct language and
  category settings; audience setting (made-for-kids only when truly
  applicable — it disables comments/end screens, so flag the trade-off
  for cartoon content).
- AI-content disclosure where YouTube requires it; licence credits for
  every stock clip/track pasted into the description.
- Schedule for the audience's prime time, stated in both timezones
  (e.g. USA Eastern evening = next morning Asia/Dhaka); upload early
  and schedule rather than publishing in a rush. State the exact date
  and time taken to be meant so the user can correct it in one word.

## Module 9 — Metrics matrix and decision rules

Track every video in one table (template below). Review at 24h, 72h,
7d, and 28d. Judge against the channel's own median, not internet
benchmarks; ranges below are diagnostic starting points only.

| Metric | What it tells you | Healthy signal (diagnostic) |
|---|---|---|
| Impressions | Is YouTube testing the video? | Growing over 72h |
| CTR | Packaging strength | ~4–10% browse; below channel median = fix packaging |
| Retention at 0:30 | Hook strength | Majority still watching |
| Avg. view duration / % viewed | Retention architecture | ~40–60%+ of length on 5-min video |
| Watch hours | Monetization progress | Steady accumulation |
| Views velocity (24h/48h) | Breakout signal | Accelerating, not flat |
| Traffic source | Browse vs Search vs Suggested vs Shorts | Suggested/Browse growth = recommendation fit |
| Audience geography | USA share for wildlife channel | Rising USA % confirms targeting |
| Subs per 1,000 views | Channel promise clarity | Compare across own videos |
| Likes/comments/shares per 1,000 | Emotional trigger worked | Shares = strongest viral signal |
| RPM / revenue | Earnings quality | Only from real Studio data, never estimated as fact |

Decision rules (change one variable, then re-measure):

- **Low CTR + high retention** → video is good, packaging is weak:
  swap thumbnail first, then title. Keep the video.
- **High CTR + low 0:30 retention** → packaging over-promises or hook
  is slow: fix hook/promise match on the next video; consider a more
  honest thumbnail on this one.
- **Low impressions + good CTR/retention** → topic demand or audience
  fit problem: strengthen outlier research and series linkage
  (playlist, end screen, suggested-video targeting).
- **Good views + low subs/1k** → one-off topic, weak channel promise:
  add series framing and next-video tease.
- **Shorts views high + long-form flat** → funnel broken: tighten the
  Short's tease and pinned link to the full video.
- Never delete a slow video in the first weeks; packaging swaps and
  suggested traffic often revive it. Never judge on <24h data.

### Metrics tracker template

```text
Video | Publish date | Topic/keyword | Title used | Thumbnail used
Impressions | CTR | Retention 0:30 | AVD | % viewed | Views 24h/72h/7d
Traffic source top | USA % (wildlife) | Subs/1k | Shares/1k
Verdict | One change made | Result of change
```

## Module 10 — Pre-publish scorecard (/100)

Score before building; below 70 = repackage or pick another topic.

```text
Topic demand / outlier evidence     /20
Keyword winnability                 /10
Title (clarity + curiosity + honesty) /15
Thumbnail (mobile-readable, 3-element) /20
Hook 0:00–0:30 (interrupt+promise+loop) /15
Retention map (loops, re-hooks, payoff) /10
Shareability + series potential     /10
TOTAL                               /100
```

Show the score with one line of reasoning per row. A low row names
exactly what to fix — that is the point of the score.

## Module 11 — Weekly operating system

- Content pillars: 3–5 per channel (wildlife: apex predators, hunting
  mechanics, animal vs animal, extreme adaptations, USA wildlife;
  Bengali: moral stories, animal fables, family/vegetable characters,
  festival/seasonal stories).
- Portfolio mix: ~70% proven formats, ~20% variations on winners,
  ~10% experiments. Double down on formats the metrics bless.
- Sustainable cadence beats bursts: pick a schedule the production
  route can hold (e.g. 2 long-form + 3 Shorts/week) and protect it.
- Batch research: one session mines 10 topics, scores them, and queues
  the top 3 with packaging drafts, so production never waits on ideas.
- Monthly review: top/bottom 3 videos by CTR, retention, and subs/1k;
  refresh packaging on high-impression underperformers first; retire
  pillars with repeated low impressions despite good packaging.

## Policy and trust guardrails

- No misleading titles/thumbnails, no reused-content uploads without
  transformative narration/editing, no copyrighted footage/music
  without licence + credits, no bought engagement.
- Keep narration factual; label estimates; correct errors in a pinned
  comment when found.
- Kids/cartoon content: check made-for-kids implications before
  upload and tell the user the trade-off plainly.
- Earnings talk: viewer-country RPM logic only; never promise income
  numbers. Real revenue figures come only from the user's Studio data.

## How to respond when this skill is used

- **"Video baniye dao" / new video request:** present the plan first —
  topic evidence, keyword table, 3 title+thumbnail pairs, word-for-word
  0:30 hook, retention map, scorecard, route/cost/time, honest gaps —
  and build on approval. Match the user's language (Bengali/Banglish)
  in conversation; video packaging stays in the channel's language.
- **Title/thumbnail/hook only:** deliver options with scores and one
  clear recommendation, not an unranked list.
- **Keyword/trend research:** evidence table with source + date,
  top-3 topics, one recommendation.
- **Performance review:** fill the metrics matrix from data the user
  provides or vidIQ channel analytics (label own-channel data vs
  research), apply the decision rules, name the one next change.
- **Channel strategy:** pillars, cadence, portfolio mix, and the next
  3 videos queued with packaging drafts.

Keep casual replies short and warm in the user's register; go thorough
on the plan, the evidence, and the numbers. State limits plainly and
early — style, length, cost, and anything that cannot be verified.
