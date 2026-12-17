---
name: format-craft
description: Editorial and production craft playbooks per video format for AI Studio Crew (shorts, micro-drama, short-film, news-bulletin, talking-head, commercial, ads, explainer, launch-video, product-video, interview-cut, intro-logo) plus cross-format guides for editing, captions, roll economics, platform safe zones, and finishing QC. Every CallSheet selects one format; crew members read that format's reference before designing, rolling, cutting, or mixing.
---

# Format Craft (AI Studio Crew)

Generative tools execute what you specify, not what the genre demands. Every `CallSheet/1` names one `format`, and every department reads `references/<format>.md` alongside the relevant studio craft guide before spending a single roll.

## Studio Format Playbooks

| Format | Target length | Reference |
| --- | --- | --- |
| Vertical social short | 15–60 s | `references/shorts.md` |
| Episodic vertical drama | 60–120 s | `references/micro-drama.md` |
| Narrative short film | 2–10 min | `references/short-film.md` |
| Anchor-led news bulletin | 2–30 min | `references/news-bulletin.md` |
| Presenter / talking head | 30 s–3 min | `references/talking-head.md` |
| Brand commercial | 15–60 s | `references/commercial.md` |
| Direct-response performance ad | 6–30 s | `references/ads.md` |
| Concept / product explainer | 45–120 s | `references/explainer.md` |
| Launch announcement film | 45–90 s | `references/launch-video.md` |
| Product showcase / demo | 30–90 s | `references/product-video.md` |
| Documentary / interview cut | 1–5 min | `references/interview-cut.md` |
| Brand intro / logo sting | 3–8 s | `references/intro-logo.md` |

## Cross-Format Studio Craft Guides

- `references/editor-craft.md` — Assembly rhythm, meaning-gated cuts, hero-matched color grade, and sound restraint (`editor`, `sound-mixer`, `composer`).
- `references/captions.md` — Deterministic post-production typography, reading-speed ceiling (`<= 20` chars/sec), and safe-zone framing (`dop`, `editor`).
- `references/cost-rule.md` — Draft-to-hero economics, roll caps, and token discipline (`producer`, `first-ad`, `camera`).
- `references/ad-platform-specs.md` — Aspect ratios, UI chrome safe zones, and delivery loudness targets (`editor`, `sound-mixer`).
- `references/check-your-video.md` — Final pre-delivery QC gate before shipping masters (`editor`, `sound-mixer`).

## How Crew Departments Apply This Skill

- **`first-ad`**: Picks one `format` in `CallSheet/1`, sets `target_seconds`, `scene_purpose`, and `turning_point`, and logs roll budgets.
- **`producer`**: Enforces `cost-rule.md` (draft low-res/fast lanes first, promote approved selects only).
- **`production-designer` & `casting-director`**: Align location plates, palette, and character framing to the format's aspect ratio and visual language.
- **`dop`**: Enforces opener rules (no greetings or logo bumpers unless `format == "intro-logo"`), script-driven clip durations (`duration.py`), and dialogue pacing.
- **`editor`**: Cuts to `editor-craft.md`, draws post-production captions per `captions.md`, checks `ad-platform-specs.md`, and clears `check-your-video.md`.
- **`sound-mixer` & `composer`**: Follow the format's sound-restraint, dialogue-clarity, and loudness targets (`-14 LUFS` social, `-23 LUFS` broadcast).
