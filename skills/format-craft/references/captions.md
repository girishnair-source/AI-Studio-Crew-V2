# Captions & Deterministic Post Typography

## Core Principle
Never rely on generative video models to spell critical dialogue captions, prices, URLs, or legal supers. Render all readable typography deterministically in post (`assemble.py` ASS/drawtext overlays or `title_reveal.py`).

## Reading Speed & Chunking
- **Ceiling:** `<= 20` characters per second (enforced by `contracts.py validate`). If a line exceeds 20 CPS, tighten the wording or extend the card hold — never force viewers to speed-read.
- **Card length:** Keep short-form social captions to 2–5 words per card (1–2 lines max) and widescreen subtitles to `<= 42` characters per line.
- **Sync to speech:** Cut caption cards on spoken phrase boundaries and stressed words; never leave a finished sentence lingering into the next speaker's shot.

## Placement & Legibility
- **Respect platform chrome:**
  - `9:16` vertical feeds: keep captions inside the safe middle-lower zone (clear of the bottom 20% description/handle chrome, right-edge action icons, and top 12% header).
  - `16:9` widescreen: sit cleanly in the lower-third safe zone (at least 10% above the bottom edge), never colliding with lower-third speaker chyrons.
- **Never cover faces or eyes.** Shift captions slightly above or below mouth/eye lines when framing tight close-ups.
- **High contrast everywhere:** Use bold sans-serif typography with a crisp dark outline or subtle translucent box so text remains readable over both bright skies and dark interiors.
- **Verify script & glyphs:** Confirm the chosen font supports every character, numeral, currency symbol, and non-Latin script before rendering masters.
