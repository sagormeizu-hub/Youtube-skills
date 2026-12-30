---
name: yt-package
description: Package a video as one title-plus-thumbnail pairing, never as two separate artefacts. Draft ten titles, lint each against its thumbnail text with tools/title_lint.py, and keep the top three pairs with a mobile-first thumbnail design brief. For The Wild Instinct Doc wildlife documentaries and Bengali cartoon stories.
category: video
version: 3.0.0
---

# yt-package — Title and Thumbnail as One Pairing

## When to use

- A topic is chosen and needs its click surface: the title and
  thumbnail a viewer sees together in the feed.
- An uploaded video has healthy retention but weak click-through,
  and the packaging — not the video — is the suspect.
- Before production, always: package before production, so the
  script is written to a promise that already survived linting.

## Before you write

- Read `templates/channel-profile.md` first: audience, language,
  series naming, thumbnail style the channel is recognised by.
- Confirm the signature moment exists — licence-safe footage located
  for wildlife, a stageable scene for cartoon — before any pair
  promises it. Honest packaging only: the thumbnail shows a moment
  the video truly contains, the title asks a question it answers.
- Never invent numbers for a title. A speed, weight, or count must
  be sourced or softened, exactly as in the script.

## Workflow

1. **Write ten titles.** Ten genuinely different angles, not ten
   rewordings: statistic, stakes, versus, question, myth, first
   time. One idea per title, primary keyword natural and early,
   specific nouns over vague hype. English for wildlife, Bengali for
   cartoon stories, series label last if the channel uses one.
2. **Pair each with thumbnail text.** For every title, write the
   0–4 words that would sit on the thumbnail. The pair is one unit:
   the thumbnail shows or teases what the title does not say. If the
   thumbnail text repeats the title, one of them is wasted space.
3. **Lint every pair.** Run all ten through `tools/title_lint.py`
   with title and thumbnail text together. The linter flags:
   - **Truncation** — titles beyond roughly 55 characters risk
     cutting off on mobile feeds; the important words must survive
     inside the first 40.
   - **Duplication** — thumbnail words already present in the title.
   - **Vagueness** — hype words with no concrete noun, number, or
     stake ("amazing", "incredible", "you won't believe").
   - **Shouting** — more than one ALL-CAPS word, emoji spam,
     stacked punctuation.
   Fix flagged pairs or drop them; do not argue with the linter
   without a reason you can state in one sentence.
4. **Keep the top three pairs.** Rank survivors by clarity at a
   glance, curiosity gap, and honesty to the footage. Recommend
   one; keep the runner-up ready as the swap candidate if
   click-through disappoints after upload.
5. **Thumbnail design brief.** For the recommended pair, specify:
   - **Three elements only:** one huge focal subject filling 60%+
     of the frame, one emotion or intrigue element (expression,
     scale contrast, before/after), and the thumbnail text — huge,
     bold, outlined — or no text at all.
   - **Mobile-120px test:** describe how it reads shrunk to about
     120 pixels wide in a phone feed, in light and dark mode. If
     the subject or text is not readable instantly, simplify until
     it is. High contrast, saturated colour, clean background.
   - **Composition:** subject side, gaze or motion direction toward
     the text, safe margins so duration badges and channel avatars
     cover nothing important. 1280×720 minimum, under 2 MB.
   - **Channel identity:** the font, colour treatment, and layout
     zone from the channel profile, so returning viewers recognise
     the video before they read it.
6. **Sanity-check the promise.** Read the winning pair aloud and
   state, in one sentence, what a viewer expects to see. If the
   planned video would disappoint that expectation, the pair is
   clickbait — rewrite it, however well it linted.

Wildlife flavour: title "The Bald Eagle's 100 MPH Death Dive",
thumbnail text "ONE CHANCE" over a folded-wing dive frame.
Cartoon flavour: title "ছোট্ট মাছরাঙা আর সোনার চাবি | বাংলা কার্টুন
গল্প", thumbnail text "চাবিটা কোথায়?" beside the kingfisher's
worried face and the fox grinning behind.

## Output

- All ten titles with their thumbnail text and lint results, briefly.
- The top three pairs ranked, one recommended with its reasoning.
- The thumbnail design brief for the recommended pair, including
  the mobile-120px reading.
- One fix at a time: if packaging is the weak point, name the
  single change to make first.

## Gate

Stop before the thumbnail is rendered or the title is set. Show the
three pairs and the brief, then ask: **ship it, or change it?**

## Thumbnail standards (v3)

- **One focal point, one emotion, ≤4 words** — and the words add
  the angle the title left out; title and thumbnail never repeat
  the same words (the lint flags duplication).
- **The 120px test is binding.** Shrink to phone-feed width: one
  subject and the text must still read. Run
  `tools/thumbcheck.py thumbnail.jpg` for dimensions (1280×720),
  the 2 MB limit, and contrast spread before judging by eye.
- **Pattern-break against the shelf**: check the top-10 thumbnails
  for the target query; pick the dominant colour/composition they
  are NOT using. Looking like the niche is invisible; looking
  unrelated is unclickable.
- **Consistency with novelty**: same colour/framing language every
  upload so returning viewers spot us; fresh subject and emotion
  every time so the click stays earned.
- **Always 2–3 concepts** varying one big element (subject vs
  text-led, colour, emotion) for Studio Test & Compare, judged by
  watch-time share, not raw CTR. Log the winner in the experiment
  log (`yt-growth`).
- Faceless formats (wildlife, cartoon): the animal/character face
  is the face — close crop, eyes and expression readable, result
  or danger visible. A signature shot promised here must exist in
  the video; verify before rendering.
