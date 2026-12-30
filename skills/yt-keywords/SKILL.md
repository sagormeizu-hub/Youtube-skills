---
name: yt-keywords
description: Professional keyword research for a planned YouTube video — demand, competition, and intent from vidIQ when connected, plus search autocomplete in the audience's language. Chooses one winnable primary keyword and a long-tail cluster, with placement rules for title, description, hook, and chapters.
category: video
version: 3.0.0
---

# yt-keywords — Keyword Research With Receipts

## When to use

- A topic is chosen and needs the exact phrasing viewers actually
  search for, before title and script lock it in.
- Deciding between two angles on the same subject by which one
  carries real, winnable demand.
- Refreshing an older video's description and chapters around the
  queries it is already close to winning.

## Before you write

- Read `templates/channel-profile.md` first: audience country and
  language decide everything — English/USA phrasing for The Wild
  Instinct Doc, Bengali/Bangladesh phrasing for cartoon stories.
  The channel's Country of Residence setting stays as it is;
  keyword targeting follows the viewer, not the setting.
- Never invent volumes. No search count, score, or competition
  figure appears unless a tool returned it or a listing showed it.
  Every number carries its source and the date it was collected.
- Package before production: keywords are settled before
  `yt-package` writes titles, not sprinkled on afterwards.

## Workflow

1. **Seed from the topic.** Write 5–10 seed phrases the way a
   viewer would type them, in the audience's language: the animal
   plus the action, the story plus the moral, the question behind
   the hook.
2. **Expand with vidIQ when connected.** Use its keyword-research
   tool on the seeds for demand, competition, and overall score;
   its YouTube-search and outlier tools to see what already ranks
   and in what format; and its title-scoring tool later, once
   `yt-package` has drafts. Generation tools that spend credits
   need the creator's approval before each call. Read the vidIQ
   connector doc and its live tool list first; never guess a tool
   name or a required field.
3. **Expand with autocomplete.** Type each seed into YouTube search
   in the target language/region and record the completions
   verbatim. Autocomplete is observation, not data — label it as
   such — but it is the closest free look at real viewer phrasing,
   including Bengali-script and Roman-script variants.
4. **Build the table.** One row per candidate keyword: keyword,
   demand, competition, score (exactly as returned, or "not
   measured"), search intent — watch a story, learn a fact, see a
   hunt — and the format of the top-ranking videos (length, style,
   age). A keyword whose winners are a format this channel does
   not make is a mismatch, however strong its numbers.
5. **Choose one primary.** The primary keyword is the phrase the
   video can realistically win: solid demand, beatable
   competition, exact match to the promise the packaging makes.
   Biggest is not best; a mid-demand phrase the video owns beats a
   giant phrase it will never rank for.
6. **Add the long-tail cluster.** Three to five supporting phrases
   around the primary — narrower, question-shaped, series-aware —
   for the description, chapters, and pinned comment. They catch
   the searches the primary is too broad to win.
7. **Place, don't stuff.** Primary keyword early and natural in
   the title, inside the first two lines of the description,
   spoken once in the first 30 seconds where it fits the hook,
   and echoed in chapter titles. Long-tails live in description
   and chapters. Tags receive the primary plus long-tails and
   channel terms, with no illusion: tags barely move ranking and
   are never presented as the growth lever.
8. **Hand off cleanly.** The primary keyword and cluster go to
   `yt-package` for titles and to `yt-script` for the hook line,
   so search phrasing and spoken phrasing agree from the start.

Wildlife flavour: primary "bald eagle hunting" with long-tails
"eagle catches fish", "how fast do eagles dive", "eagle talon
grip strength". Cartoon flavour: primary "বাংলা কার্টুন গল্প" with
long-tails naming the character and moral, in both Bengali and
Roman script where autocomplete shows viewers use both.

## Output

- The keyword table with demand, competition, intent, top-format,
  source, and collection date on every measured row.
- One primary keyword with the reasoning, plus the long-tail
  cluster and where each phrase will be placed.
- Anything unmeasured labelled "not measured", never estimated
  into existence.
- One fix at a time: if no keyword is winnable, name the single
  angle change that would make one winnable.

## Gate

Stop before titles are written around the keyword. Show the table
and the chosen primary, then ask: **ship it, or change it?**

## Intent, clusters, seasonality (v3)

- **Classify intent** per keyword: watch-now (entertainment),
  learn-how (tutorial), or decide (comparison). Match format to
  intent; a documentary cannot win a how-to query honestly.
- **Cluster for authority**: group keywords into the topical
  clusters `yt-growth` sequences, so each video strengthens the
  next one's Suggested chain instead of competing with it.
- **Seasonality check**: note demand timing (migration/salmon
  runs, school holidays, Ramadan/Eid for Bengali family content)
  and schedule production so the video lands just before the peak,
  not after it. Label trend figures with source and date; never
  invent a volume.
- **Opportunity = demand × winnability × our execution**: a
  smaller query we can package and deliver better beats a huge
  query owned by channels we cannot out-produce.
