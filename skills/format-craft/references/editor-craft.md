# Studio Editor, Color & Sound Craft

## Picture Assembly (`editor`)
- **Cut for meaning and momentum, in order:** Emotion first, story clarity second, rhythm third, eye-trace fourth. Drop any shot that only repeats information already landed.
- **Hard cuts are the default.** Transitions communicate narrative shifts: use `dissolve` only when time visibly passes (`time_passed: true`) and `fade_black` only at chapter or episode ends (`ended: true`).
- **Protect intentional holds.** Never trim a turning-point reaction (`is_turning_point`) or deliberate stillness beat (`stillness_accent`) flush to the final consonant.
- **Use J-cuts to glue dialogue.** Bring the next speaker's voice in `0.2–0.4 s` ahead of the picture cut (`audio_lead_s`) so conversations flow instead of feeling stitched.
- **Keep punch-ins purposeful.** Apply subtle eased `punch_in` moves on a single stressed revelation or beat change; never ping-pong zoom every sentence.
- **Cache unchanged clips.** Verify `<out>.changes.json` confirms re-cuts only re-render modified segments.

## Hero-Matched Color (`editor`)
- **Define the look in three words first** (for example: *warm tungsten noir*, *crisp daylight editorial*).
- **Strict order:** Balance exposure and white balance → Match every shot in a scene to **one hero frame** (`grade.py match-scene`) → Apply one unified show look/LUT → Subtle framing shape.
- **Skin tones anchor the scene.** Never chain color matches clip-to-clip (error compounds); judge legibility at mid-brightness on a phone screen.

## Sound & Score Restraint (`sound-mixer`, `composer`)
- **Spoken words win every mix.** High-pass dialogue at 80 Hz, add gentle 3 kHz clarity, control sibilance, and use light 2:1 compression.
- **Room tone under every cut.** Continuous ambient tone prevents jarring digital silence drops across hard cuts.
- **SFX punctuate, never wallpaper.** Place impacts, foley, and transitions *between* spoken consonants; a whoosh on every cut advertises a weak edit.
- **Music breathes around speech.** Side-chain duck score with a slow release (`~700 ms`) so it glides smoothly instead of pumping, and pull music out `0.3 s` ahead of the scene's decisive line.
