# Studio Roll Economics & Cost Discipline

Local post-production edits (trimming, grading, mixing, captioning) cost pennies of CPU time. Generative video, image, and audio rolls cost real quota and money — estimate, cap, and draft before promoting to hero resolution.

## Mandatory Spend Guardrails
1. **Price before rolling (`producer` + `first-ad`):** Estimate total roll count from the validated `ShotList/1` and write `budget.max_rolls` into `CallSheet/1` before calling `retake_governor.py`.
2. **Draft low, promote selects (`camera` + `producer`):** Explore blocking, timing, and dialogue reads at draft resolution (`360p` / `--draft`) or fast lanes (`veo-3.1-fast`, `veo-3.1-lite`). Promote *only* Director-approved locked takes to `1080p` / `4K` via `camera_roll.py promote`.
3. **Never loop blindly:** `retake_governor.py` caps automatic retries at `MAX_AUTO_RETAKES = 2` per shot and escalates safety blocks immediately with zero wasted retries.
4. **Fix the upstream cause first:** If a take fails continuity, lip-sync, or monotony, fix the bible portrait, voice fingerprint, or DOP dialogue budget — never burn extra rolls on an unchanged prompt hoping for luck.
5. **Measure yield every episode:** Track every roll in `production/reports/ledger.csv` and publish `tokens_per_usable_second` and keep-rate via `telemetry.py report` so the Director sees exact cost per approved minute.
