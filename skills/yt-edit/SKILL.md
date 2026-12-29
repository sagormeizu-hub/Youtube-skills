---
name: yt-edit
description: Turn a transcript or subtitle file into an edit decision list — dead air, filler, retakes and repeated lines with timecodes — for narration and dialogue videos.
category: video
version: 2.0.0
---

# yt-edit — Transcript to Edit Decision List

## When to use

- A voiceover or dialogue track exists and the cut feels slow.
- You want every pause, filler, and retake listed before editing.
- A finished video needs a tighter second version or a Shorts source.
- Fits English wildlife narration and Bengali cartoon dialogue alike.

## Before you write

- Read `templates/channel-profile.md` first for voice, pacing, and
  the channel's usual scene length.
- Never invent numbers and never guess timings. Every timecode comes
  from the transcript file or the tool output; if the file has no
  timings, ask for a timed version instead of estimating.
- Package before production: cuts serve the promise the title and
  thumbnail made. Do not cut the payoff the packaging advertised.
- Honest packaging: if the best material does not match the title,
  flag it for `yt-package` rather than editing around the truth.
- One fix at a time: deliver one edit list, not three competing cuts.

## Workflow

1. Ask for a timed transcript or subtitle file (SRT/VTT) of the actual
   recording, plus the target length if one exists.
2. Run the bundled tool from this skill folder:

   ```text
   python3 tools/deadair.py <transcript.srt>
   ```

3. Build the edit decision list from its output, grouped by type:
   - **Dead air:** gaps where nothing is said and nothing visual is
     earning its keep. Mark long gaps for trimming to a breath.
   - **Filler and throat-clearing:** "um", false starts, repeated
     sentence openings. In Bengali dialogue, keep characterful
     interjections; cut only the ones that stall the scene.
   - **Retakes and repeats:** the same line said twice, or a fact
     restated in the next scene. Keep the stronger take, note which.
   - **Slow beats:** lines that are fine alone but stack three
     explanations before anything happens on screen.
4. Speech-cut caveat: cutting on words is not cutting on meaning.
   A pause before a strike, a reveal, or a moral line is tension,
   not dead air. Mark deliberate pauses as KEEP with a one-line
   reason so the editor does not flatten the drama.
5. For stock-footage documentaries, pair each speech cut with the
   visual that covers it; never recommend a cut that leaves narration
   describing action the footage does not show.
6. Total the recoverable time from the tool's figures only, and state
   the resulting runtime as an estimate from those figures.

## Output

- A table: timecode in–out, type, transcript excerpt, action
  (cut / trim / keep), and a short reason.
- Recoverable seconds and estimated new runtime.
- KEEP list of deliberate pauses, with reasons.
- Any packaging mismatch spotted, routed to `yt-package`.

## Gate

End with the edit list summary and ask: ship it, or change it?
No file is cut or re-rendered until the user approves the list.
