---
name: yt-audit
description: Audit the whole channel in a fixed order — titles as a set, thumbnails at feed size, opening seconds, consistency, retention shape — ending in one fix, not twenty.
category: video
version: 3.0.0
---

# yt-audit — The Whole Channel, One Fix

## When to use

- The channel feels stuck and the cause is not obvious.
- A monthly or quarterly review is due before planning more uploads.
- Individual videos look fine but the channel as a whole does not.
- Audit one channel at a time: wildlife and Bengali cartoon differ.

## Before you write

- Read `templates/channel-profile.md` first for the channel's
  promise, audience, pillars, and intended cadence.
- Never invent numbers. Metrics come from data the user provides or
  a connected analytics tool, labelled with source and date.
- Package before production: audit packaging before blaming topics
  or production quality. Weak packaging hides good videos.
- Honest packaging is an audit criterion: flag any title or
  thumbnail the video itself does not deliver.
- One fix at a time is the whole point. The audit ends in ONE fix.

## Workflow

Audit in this order, and do not skip ahead:

1. **Last ten titles as a set.** Read them together, not one by one.
   Do they promise one clear channel? Are they specific, varied in
   formula, and free of repetition? Would a stranger know who this
   channel is for? Note truncation and keyword stuffing.
2. **Thumbnails at feed size.** Shrink them mentally to mobile feed
   width, in dark mode. One focal subject, readable text, honest
   moment, recognisable channel style? Flag clutter, tiny text, and
   thumbnails that repeat their title word for word.
3. **First 15 seconds of the recent three.** Watch or read the
   openings. Is there a pattern interrupt, a promise, and an open
   loop — or a greeting, a logo, and a slow warm-up? Compare what
   the packaging promised with what the opening delivers.
4. **Consistency.** Upload cadence against the profile, series and
   playlist structure, description and chapter hygiene, pinned
   comments, end screens pointing somewhere sensible.
5. **Retention shape.** Across recent videos, using provided data
   only: hook leak, cliffs, or slide as the recurring pattern?
   Route the detail to `yt-retention`; here, name the pattern.
6. Weigh the findings by expected impact, not by how easy they are
   to list. Packaging faults outrank production polish; a broken
   opening outranks a weak description.

## Output

- Findings in audit order, each tied to evidence actually seen.
- **ONE fix:** the single highest-impact change, as a concrete
  action for the next upload or the next week.
- **Three things already working,** named specifically so they are
  protected, not accidentally dismantled.
- **What not to do yet:** tempting changes the evidence does not
  support, deferred on purpose.

## Gate

End with the one fix and ask: ship it, or change it?
No channel changes are made until the user chooses the fix.

## Audit order additions (v3)

After the existing pass, check: channel page conversion
(`yt-channel` scorecard), community warmth between uploads
(`yt-community`), competitor gaps (`yt-competitor`), production
QC compliance (`yt-production`: resolution, −14 LUFS, captions),
and whether the last 10 uploads form clusters with session chains
or random singles (`yt-growth`). Still ends in ONE fix.
