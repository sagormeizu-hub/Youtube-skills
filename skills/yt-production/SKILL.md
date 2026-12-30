---
name: yt-production
description: Video quality and high-resolution production standards — resolution/bitrate targets, audio loudness at -14 LUFS, captions, colour/contrast checks, phone-playable encoding, and a pre-upload technical QC gate with a loudness tool. Use before rendering or uploading any video, or when quality looks/sounds off.
category: video
version: 3.0.0
---

# yt-production — Quality Viewers Can Feel

## When to use

- Before rendering/exporting any video in this pack.
- "Quality is not good / not HD / sound is low" complaints.
- Setting export presets for either channel.

## Standards

### Picture

- **Master at the highest honest resolution.** Render/upload
  **1920×1080 minimum** for long-form; 2560×1440 or 3840×2160 when
  source footage supports it (YouTube gives higher resolutions a
  better codec). Never upscale a soft source and call it 4K —
  upscale only as an encode choice, and say so.
- Shorts: **1080×1920** vertical, subject safe from bottom UI.
- Export: H.264 (or H.265/AV1 where the pipeline supports it),
  `yuv420p`, progressive, source frame rate (24/25/30; 50/60 only
  for fast action), bitrate generous enough to avoid banding in
  skies/water — roughly 12–20 Mbps at 1080p, 35–45 Mbps at 4K for
  uploads; YouTube re-encodes anyway, so feed it a clean master.
- Contrast and saturation checked at phone size in daylight;
  subtitles burned in or uploaded as captions, never both doubled.
- Faststart (`moov` before `mdat`) so previews start instantly;
  verify with ffprobe before delivery.

### Sound

- **Integrated loudness −14 LUFS** (YouTube's normalisation
  target), true peak ≤ −1 dBTP. Quieter than −16 LUFS feels weak
  next to every other video and correlates with early exits.
- Narration clear above music (music ducked −12 to −18 dB under
  voice); no clipping, no pumping limiter artefacts.
- Measure, do not guess: `tools/loudness.py` wraps ffmpeg's
  loudnorm analysis and reports integrated LUFS, true peak, and
  loudness range with a pass/fix verdict.

### Captions and metadata hygiene

- Upload a real caption track (`.srt`/`.vtt`) in the narration
  language; auto-captions alone lose search and accessibility.
  Translated captions/metadata only where the audience data shows
  demand — for The Wild Instinct Doc, English first.
- Correct category, audio language, and default language set;
  made-for-kids flag truthful (it disables comments/end screens —
  a real trade-off for cartoons, decided before upload, not after).
- Altered/synthetic content disclosure where YouTube requires it;
  licence credits for stock footage in the description, always.

## QC gate (run before every upload)

1. ffprobe: resolution, fps, codec, pixel format, duration.
2. Loudness tool: −14 LUFS ±1, true peak ≤ −1 dBTP.
3. Extract frames at hook, middle, payoff: subtitle legibility,
   nothing important clipped, thumbnail frame exists in the video.
4. Play the first 30 seconds on a phone: hook lands, audio clear,
   no black frames, no frozen slideshow moments.
5. File named and archived with its upload package and credits.

## Output

- QC report: each check, measured value, pass/fix.
- The exact re-export settings when something fails — one fix at a
  time, re-measure after.

## Gate

A video that fails QC does not upload. Show the report and ask:
**ship it, or change it?**
