# Changelog

## 3.0.0 — 2026-12-30

Merged the best ideas from two more MIT-licensed packs
(sergebulaev/youtube-skills, deeployCO/youtube-seo-skills) into the
v2 system, all text and code rewritten fresh:

- Five new specialists: `yt-growth` (surface strategy, topical
  clusters, session chains, one-variable experiments),
  `yt-competitor` (outlier pattern extraction, topic gaps, moats),
  `yt-channel` (channel-page conversion), `yt-community`
  (community tab, audience mining, voice loop), `yt-production`
  (1080p+ masters, -14 LUFS, captions, QC gate).
- Scroll-stopping intro hook system in `yt-script`: frame-one
  story, 0-3s scroll-stopper, restate-and-raise, 10-30s contract.
- Professional thumbnail standards in `yt-package`: 120px test,
  shelf pattern-break, consistency with novelty, Test & Compare.
- Semantic SEO in `yt-seo` (above-fold, entities, Key Moments),
  intent/clusters/seasonality in `yt-keywords`, APV/cliff
  benchmarks in `yt-retention`, Shorts loop signals in `yt-shorts`.
- Three new tested tools: `thumbcheck.py`, `seo_lint.py`,
  `loudness.py` (nine tools total). New `docs/ranking-model.md`
  and `templates/experiment-log.csv`.

## 2.0.0 — 2026-12-29

Merged and upgraded into a synchronized skill pack:

- Master orchestrator (`youtube-viral-engine`) routing to twelve
  specialist skills with shared rules, one channel profile, and one
  approval gate.
- New `yt-keywords` skill: professional keyword research with vidIQ
  evidence tables (the pack this was modelled on had no keyword
  research skill).
- Specialist skills adapted to two real channels: The Wild Instinct
  Doc (English wildlife, USA audience) and Bengali cartoon stories.
- Six original, tested Python tools (hook scoring, title/thumbnail
  lint, outlier ranking, retention reader, edit decision list,
  chapter builder) — stdlib only, JSON output, Bengali-safe.
- Templates: channel profile, /100 scorecard, upload package,
  metrics tracker CSV. Docs: workflow, metrics matrix.
- Worked example from a real eagle documentary package.

## 1.0.0 — 2026-12-29

- Initial single-file YouTube Viral Engine skill: thumbnail, keyword,
  title, hook, viral system, and metrics matrix in one SKILL.md.
