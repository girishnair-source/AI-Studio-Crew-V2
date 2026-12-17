# Pre-Delivery Finishing QC Checklist

Run before `editor` closes any delivery via `deliver.py` and hands masters to the Director:

1. **Frame 0 & Tail Hygiene:** Verify zero unintended black, frozen, or corrupted frames at head (`0.00 s`) or tail; confirm cold-open hook lands immediately on frame 0 where required.
2. **Resolution, Aspect & Reframe:** Confirm every master matches its target spec (`1080x1920`, `1920x1080`, `1080x1080`) with zero unintended letterboxing, stretching, or cropped faces.
3. **Safe Zones & Captions:** Verify burned captions, lower-thirds, and end cards sit cleanly inside `ad-platform-specs.md` margins, stay `<= 20` chars/sec, and have zero typos or missing glyphs.
4. **Visual Continuity & Color:** Confirm every scene matches its hero grade cleanly with no sudden exposure pops, color-temperature flips, or burned-in model text artifacts.
5. **Audio & Loudness (`mix_report.json`):** Confirm zero clipped last words (end margin `>= 0.4 s`), zero masking music/SFX under dialogue, integrated loudness within `±0.5 dB` of target (`-14 LUFS` social / `-23 LUFS` broadcast), and true peak `<= -1.0 dBTP`.
6. **Handoff Artifacts:** Confirm SHA-256 checksums (`*_manifest.json`), `.otio` + `.edl` timelines, and `<show>_<ep>_delivery_note.md` are all present in `production/masters/`.
