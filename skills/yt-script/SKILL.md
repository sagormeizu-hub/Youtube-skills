---
name: yt-script
description: Turn one approved video idea into a shootable, retention-mapped script. Draft five hooks from 24 formulas, score each with tools/hookscore.py, present the best two, then write the spoken script with on-screen beats and a runtime estimate. Built for The Wild Instinct Doc wildlife documentaries and Bengali cartoon moral stories.
category: video
version: 3.0.0
---

# yt-script — Hook-First Script Writer

## When to use

- A topic and title/thumbnail pairing are approved and the video now
  needs words: narration for a wildlife documentary, or dialogue for
  a Bengali cartoon episode.
- An existing draft feels flat in the first minute and needs a new
  opening rather than a full rewrite.
- Not for choosing the topic (use `yt-viral` / `yt-keywords`) or for
  packaging (use `yt-package`). Package before production, always.

## Before you write

- Read `templates/channel-profile.md` first: channel, audience,
  language, target length, voice, and what the channel never does.
- Confirm the promise the packaging already makes. The script must
  pay that promise off; it may not quietly become a different video.
- Never invent numbers — no made-up speeds, view counts, animal
  facts, or statistics. Use a sourced figure, soften it ("up to",
  "estimated"), or write the line without it.
- Check the signature moment exists before scripting around it:
  licence-safe footage actually located for wildlife, or a scene the
  2D animation route can genuinely stage for cartoon stories.

## Workflow

1. **Five hooks, five formulas.** Pick five different formulas from
   `hooks.json` that fit the idea and draft one hook per formula,
   each under 25 spoken words. Vary the mechanism — a statistic, a
   danger already in motion, a question loop — not just the wording.
2. **Score, don't guess.** Run every draft through
   `tools/hookscore.py`. Present the top two with their scores and
   one line each on why they work. The score is a screening panel,
   not a prophecy: a low score means rewrite, a high score is not a
   promise of views.
3. **First 15 seconds, three jobs.** Whichever hook wins, the opening
   must (a) interrupt the scroll with the strongest visual and line,
   (b) state the promise and the stakes in plain words, and (c) open
   a loop the viewer must stay to close. No logo, no greeting, no
   "welcome back" before those three jobs are done.
4. **Turn.** Around 0:30–1:00, complicate the promise: the prey
   escapes once, the moral problem gets worse, the obvious answer
   turns out wrong. Deliver one small payoff here so trust is earned
   before the next loop opens.
5. **Body in beats.** Write scene by scene. Every 60–90 seconds add
   a re-hook: a new fact, a reversal, a fresh danger, a "but then…"
   turn. Mark each beat with a timestamp range and an
   `[ON SCREEN: ...]` note describing exactly what the viewer sees
   while the line is spoken — footage, animation action, or text.
   Never narrate an action the picture does not show.
6. **Payoff.** The biggest moment lands in the final 15% of the
   runtime: the strike, the rescue, the moral choice. It must answer
   the loop opened in the first 15 seconds, visibly, not just in
   narration.
7. **Close.** Ten to twenty seconds maximum: one line that reframes
   the story, then a tease of the next video for the end screen.
   No long goodbye, no recap of everything just watched.
8. **Runtime estimate.** Count spoken words and divide by a natural
   pace — roughly 140–150 words per minute for English narration,
   120–135 for Bengali dialogue with pauses for action. Report the
   estimate against the channel's target (about 5 minutes for
   wildlife). Fill a shortfall with story beats, never stretched
   pauses; cut beats, not breath, when over.

Worked flavour, wildlife: hook — "At a hundred miles an hour, an
eagle gets exactly one chance to be right." `[ON SCREEN: dive
footage, wings folded, water rushing up]`. Turn — the first pass
misses. Payoff — the second dive, slower, lower, final.

Worked flavour, Bengali cartoon: hook — "সোনার চাবিটা পানিতে পড়তেই
শিয়াল মামা হেসে উঠল — কিন্তু কেন?" `[ON SCREEN: চাবি পানিতে ডুবছে,
শিয়ালের হাসি]`. The moral is earned by the payoff scene, never
announced in the opening.

## Output

- The two best hooks with scores, formulas used, and the rejected
  three named in one line each.
- The full script: timestamped beats, spoken lines, `[ON SCREEN:]`
  notes, re-hooks marked, payoff and close labelled.
- Word count and runtime estimate, plus any fact that still needs a
  source before recording.
- One fix at a time: if something is weak, name the single change
  that matters most instead of rewriting everything at once.

## Gate

Stop before recording or rendering. Show the hooks, the script, and
the runtime estimate, then ask: **ship it, or change it?** Nothing
is produced until the creator answers.

## The intro hook system (v3)

The hook is two hooks multiplied: the packaging hook (title +
thumbnail) earns the click, the opening hook earns the watch. A
click the first 30 seconds betrays is worse than no click — fast
click-away reads as a broken promise. Design the opening as an
intro that grabs before it explains:

- **Frame one is already the story.** No logo, no "welcome back",
  no channel trailer. Open mid-action on the exact promise the
  thumbnail made; the first spoken line lands within 2 seconds.
- **0:00–0:03 — the scroll-stopper.** One visual a thumb cannot
  pass (dive, splash, the key hitting water) plus one line with a
  number, a stake, or a contradiction. If it works muted, it works.
- **0:03–0:10 — restate and raise.** Confirm the viewer is in the
  right video by restating the title's promise in fresh words, then
  raise the stakes: the problem, the cost of failure, the twist.
- **0:10–0:30 — the contract.** Name what they will see and when
  the payoff lands ("by the end, one of them makes a mistake"),
  open the first loop, and start scene one. Never spend this window
  on credits, subscribe asks, or backstory.
- **Three opening shapes** (pair with a title formula): cold-open
  payoff tease (show the climax, rewind), question-and-contract
  (ask the title's question, promise the answer's shape), and
  restate-and-raise above. Score all candidates with
  `tools/hookscore.py`; the winner must also pass the muted test
  and the honesty test (the video really delivers it).
- Shorts compress this to 3 seconds: payoff or tension in frame
  one, on-screen text for muted viewing, ending that loops into
  the opening line (`yt-shorts`).
