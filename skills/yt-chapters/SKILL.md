---
name: yt-chapters
description: Build YouTube chapters from a transcript that obey YouTube's rendering rules, then retitle each chapter as a promise instead of a label.
category: video
version: 3.0.0
---

# yt-chapters — Chapters That Render and Tempt

## When to use

- A long-form video is ready and needs description chapters.
- Existing chapters do not render, or render as dull labels.
- A 5-minute documentary or story needs searchable scene markers.
- Chapters double as a retention map check before upload.

## Before you write

- Read `templates/channel-profile.md` first for language, naming
  style, and the keywords this channel actually targets.
- Never invent numbers or timings. Chapter starts come from the
  transcript or scene list the user provides.
- Package before production: chapters are part of the package.
  Write them from the script plan, then verify against the final cut.
- Honest packaging: a chapter title promises only what that segment
  truly shows. No chapter may advertise a moment that is not there.
- One fix at a time: deliver one chapter set, ready to paste.

## Workflow

1. Ask for the timed transcript, subtitle file, or scene list with
   timestamps from the final edit.
2. Run the bundled tool from this skill folder:

   ```text
   python3 tools/chapters.py <transcript.srt>
   ```

3. Enforce YouTube's chapter rules, or they silently will not render:
   - The first chapter starts at exactly `00:00`.
   - There are at least three chapters.
   - Every chapter is at least 10 seconds long.
   - Timestamps ascend in order, one per line, in the description.
4. Choose chapter boundaries at real turns: a new animal behaviour,
   a reversal, a danger arriving, a moral test beginning — not at
   every scene change. For a 5-minute video, four to seven chapters
   is usually the honest count.
5. Retitle each chapter as a promise, not a label:
   - Label: "Eagle flying" → Promise: "The 100 MPH dive begins"
   - Label: "Fox scene" → Promise: "শিয়াল মামার ফাঁদ" (the fox's trap)
   Keep titles short enough to scan on mobile, put a natural keyword
   in one or two of them, and never repeat the video title verbatim.
6. Sanity-check against retention: a chapter nobody would click is a
   scene that may not earn its place; note it for `yt-retention`
   instead of disguising it with a louder title.

## Output

- A paste-ready chapter block, `00:00` first, rules verified.
- One line per chapter explaining the turn it marks.
- Any segment flagged as weak, with the reason.
- Keyword placement note: which chapters carry search terms.

## Gate

End with the chapter block and ask: ship it, or change it?
Chapters go into the description only after the user approves.
