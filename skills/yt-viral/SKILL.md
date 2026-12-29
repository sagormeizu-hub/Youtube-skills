---
name: yt-viral
description: Find what is working in a niche right now by ranking videos as outliers — views as a multiple of their own channel's median, never by raw size. Uses tools/outlier.py on collected listings and vidIQ when connected. Feeds topic choice for The Wild Instinct Doc and Bengali cartoon channels.
category: video
version: 2.0.0
---

# yt-viral — Outlier Research, Ranked Honestly

## When to use

- Choosing the next topic and wanting evidence of current demand
  instead of a guess or a hunch about the algorithm.
- Checking whether a planned angle is already saturated, or whether
  a smaller channel recently broke out with a similar idea.
- Building a swipe file of packaging angles that are working in
  wildlife documentary or Bengali cartoon storytelling right now.

## Before you write

- Read `templates/channel-profile.md` first: niche, audience,
  language, and the pillars a topic must fit to be usable at all.
- Read, don't scrape. Use public listings, search results, and
  connected research tools. Never log in as the creator, never
  touch credentials, never automate around a platform's limits.
- Never invent numbers. Every view count, median, and multiple in
  the report comes from a listing actually seen, labelled with its
  source and the date it was collected.

## Workflow

1. **Define the pond.** Name the niche precisely — "English
   predator documentaries for a USA audience", not "animals";
   "Bengali moral-story cartoons", not "kids' videos". Outliers
   only mean something inside a comparable set.
2. **Collect listings.** When vidIQ is connected, use its outlier,
   trending, similar-video, and YouTube-search research first; it
   returns demand signals without manual gathering. Otherwise
   collect public listings by hand: channel, video title, views,
   publish date, and enough of each channel's recent videos to
   compute a fair median.
3. **Minimum four videos per channel.** A channel enters the ranking
   only with at least four recent videos in the sample. Fewer than
   four makes the median meaningless — one old hit or one flop
   would poison every multiple computed from it. Exclude the
   channel or gather more of its listings.
4. **Rank by multiple, not size.** Run the collection through
   `tools/outlier.py`. Each video scores views ÷ its own channel's
   median views. A 200K-view video on a channel that usually gets
   20K (10×) outranks a 2M-view video on a channel that usually
   gets 1.5M (1.3×) — the first proves an angle travelled, the
   second proves a big channel is big.
5. **Read the top outliers as packaging.** For each, note the
   title's mechanism, the thumbnail's three elements, the apparent
   hook, length, and publish timing. Replicate the mechanism in
   your own words and footage; never copy a title, thumbnail, or
   script. Honest packaging rules from `yt-package` still apply.
6. **Judge fit before excitement.** Score each candidate angle for
   this channel: pillar fit, signature moment actually obtainable
   (licence-safe footage, or animatable scene), series potential,
   and production cost. A 20× outlier the channel cannot honestly
   produce is a postcard, not a plan.
7. **Recommend, with evidence.** Present the top three angles with
   their multiples, the channels they beat, and collection dates.
   Recommend one. Package before production: the winner goes to
   `yt-package` and `yt-script`, not straight to rendering.

A necessary disclaimer, stated in every report: naming the formula
a title used — "the statistic", "versus" — is a judgement about
words you can see. It is not a claim about why the video got its
views. Timing, audience, and luck are invisible in a listing, and
this skill does not pretend otherwise.

## Output

- The ranked outlier table: video, channel, views, channel median,
  multiple, publish date, source.
- For the top entries, the packaging mechanism in one line each.
- Top three candidate angles for this channel with fit reasoning,
  one recommended.
- One fix at a time: if the niche shows no usable outlier, say so
  and name the single adjacent pond worth checking next.

## Gate

Stop before any topic is committed. Show the evidence and the
recommendation, then ask: **ship it, or change it?**
