---
name: studio-protocol
description: How the AI Studio Crew runs a production - production folder, show.json, typed contracts between crew (CallSheet/ShotList/CrewReport/Escalation/SceneSummary JSON schemas + contracts.py), the bounded retake governor (MAX_AUTO_RETAKES=2, structured escalation), context-eviction rules, telemetry (spans + tokens per usable second), control modes and Autopilot. Read this before creating or touching any production.
---

# Studio Protocol

## 1. Create a production

```bash
python3 <plugin>/skills/studio-protocol/scripts/new_production.py \
  --dir ./production --title "<Show Title>" --aspect 9:16 --style "<visual style>"
```

Creates the folder tree (see `rules/AGENTS.md`) and `show.json`:

```json
{
  "title": "<Show Title>",
  "slug": "myshow",
  "aspect": "9:16",
  "resolution_draft": "720p",
  "resolution_final": "1080p",
  "style": "<visual style>",
  "control_mode": "dailies",
  "loudness_lufs": -14,
  "episodes": {}
}
```

## 2. Call sheet (1st AD) — `callsheets/<EP>_<SC>.md`

```markdown
# EP01 SC01 — "<Scene Title>"
Brief: <director's words, verbatim>
Format: 9:16 · target <N>s · mode: dailies

## Needs
- Characters: <character> (bible ✓ front ✓ voice ✓)
- Departments: <required departments>
- Not needed: <omitted departments>

## Dispatch order
1. script-supervisor → bible check
2. production-designer + casting-director → locations/style + character looks & voice fingerprints (parallel)
3. dop → <scene>.shotlist.json (durations via duration.py + performance direction + keyframes)
4. stunt-safety → lint & restage shotlist
5. camera → dailies/<scene>/ (via retake_governor.py)
6. script-supervisor + sound-mixer → continuity.md, audio/ASR QC
7. editor → cuts/<ep>_v1 + .edl/.otio
8. sound-mixer (SFX) + composer (score) → parallel
9. editor (grade) → sound-mixer (final LUFS mix) → editor (masters & delivery note)

## Decision Log
- <timestamp> AD: <decision>
```

## 3. Shot list (DOP) — `callsheets/<EP>_<SC>.shotlist.json`

Use the `shot-grammar` skill and `ShotList/1` schema (one block per shot: `id`, `duration_s`, `chain_from`, `camera`, `direction`, `action`, `dialogue`, `refs`, `staging`, plus top-level `style` and `audio`).

## 4. Dailies — `dailies/EP01_SC04/`

```
4A_take1.mp4   4A_take1_contact.png   4A_take1_last.png
4B_take1.mp4   ...
qc.json        # from dailies-qc: per take {duration, speech_end, margin, flags[]}
continuity.md  # from script-supervisor
```

## 5. Cut sheet (Editor) — `cuts/EP01_v1.md`

| # | take | in | out | trim reason | overlay |
|---|------|----|-----|-------------|---------|

## 6. Control modes

| mode | AD stops after | AD decides alone |
|---|---|---|
| directors-cut | every shot | nothing creative |
| dailies | the scene's dailies (default) | retakes for technical reasons |
| second-unit (**Autopilot**) | the episode master | takes, casting option, voice, music yes/no, trims — everything except script changes and budget overruns |

## 6a. Autopilot: a whole script, end to end

When the Director hands over a full script and says "autopilot" / "second unit" / "run it end to end":

```bash
python3 <plugin>/skills/studio-protocol/scripts/script_breakdown.py --script script.txt --episode EP01 --dir production
```

This splits the script into scenes (Fountain sluglines, "Scene N", or `##` headers), estimates seconds and clip counts from dialogue word counts, lists the cast per scene, and drafts one call sheet per scene plus `EP01_breakdown.json`. The AD then:

1. Sets `control_mode: second-unit` in `show.json` (or honours the Director's spoken instruction for this run).
2. Runs **pre-production once**: Script Sup bible check → Production Designer (locations/style) + Casting (picks **option A** unless the Director pre-approved a look, plus voice fingerprints) in parallel.
3. Runs scenes **in script order**, each through the normal dispatch chain, choosing takes itself using `qc.json` + continuity notes (fewest flags wins; ties → first take).
4. Keeps `production/reports/EP01_autopilot_log.md`: per scene — what was rolled, what was retaken and why, which take was chosen and why, cost so far.
5. **Stops and asks only if:** a scene cannot be staged within safety rules after Stunt & Safety's rewrite; a line cannot fit the clip budget without changing the script; the Producer's budget cap is hit; or a required reference (e.g. a real location/product image) is missing.
6. Delivers the episode master + the log + the budget report, then returns to `dailies` mode.

Expectations to set with the Director: a 3-scene, ~90-second episode is roughly 30–60 minutes of unattended work depending on capacity; longer scripts scale linearly. First autopilot run on a new show should be short (2–3 scenes) so the crew's judgement can be checked before trusting it with an episode.

## 7. Dispatch rules of thumb

- Production Designer / Casting only if the bible is missing or the brief adds a new location, look, or voice.
- Stunt & Safety always for thriller/action/children's content; otherwise on block.
- Composer only when the brief wants score, or at the Editor's request.
- Editor handles picture assembly, hero-matched color grade, and master delivery.
- Producer on any 401/403/capacity/budget error and at episode end.


## 7a. Durations come from the script

```bash
python3 $SP/duration.py estimate --profile dialogue --line "[slow] <dialogue line> [beat] ..."     # -> seconds needed, or a split
python3 $SP/duration.py plan --shotlist callsheets/EP01_SC01.shotlist.json --write      # fills duration_s per shot; splits lines that don't fit into chained shots
```
Model: `words ÷ wps(profile) + 0.45 s per "..." + 0.25 s per [pause]/[beat] + 0.5 s head + 0.9 s tail`, silent shots `3.5 s × action beats`, rounded up to whole seconds, bounded by the model (3–15 s). The validator rejects a ShotList whose `duration_s` is below what its words need; the governor's first fix for a clipped line is **more seconds**, not a faster read. Tunables live in `duration.py CONFIG` and should be re-calibrated from dailies (`speech_end` vs estimate) by the DOP and Sound & Mix.

## 8. Typed contracts (crew talk in JSON, not prose)

Schemas: `schemas/*.schema.json`. Tool: `scripts/contracts.py`.

| Contract | Emitted by | Consumed by | Path |
|---|---|---|---|
| `CallSheet/1` | 1st AD | everyone | `callsheets/<scene>.callsheet.json` |
| `ShotList/1` | DOP | Stunt & Safety, Camera | `callsheets/<scene>.shotlist.json` |
| `CrewReport/1` | every department | 1st AD | `dailies/<scene>/<agent>_report.json` |
| `Escalation/1` | retake governor | 1st AD → Director | `dailies/<scene>/escalations/<shot>.json` |
| `SceneSummary/1` | retake governor | 1st AD, Editor, Producer | `dailies/<scene>/scene_summary.json` |

```bash
SP=<plugin>/skills/studio-protocol/scripts
python3 $SP/contracts.py new --type ShotList > callsheets/EP01_SC04.shotlist.json   # skeleton
python3 $SP/contracts.py validate --type ShotList --file callsheets/EP01_SC04.shotlist.json
python3 $SP/contracts.py summarize --type CrewReport --file dailies/EP01_SC04/camera_report.json  # 1 line for chat
python3 $SP/contracts.py shotlist-to-manifest --shotlist callsheets/EP01_SC04.shotlist.json --bible bible --out callsheets/EP01_SC04.manifest.json
```

The validator enforces terseness (`maxLength` on every string), ≤ 2 words/sec of dialogue per shot, performance tags on every line, unique shot ids, valid chains, and `max_auto_retakes ≤ 2`. A dispatch message between agents is: contract type · input path(s) · output path · span. Nothing else.

## 9. Bounded retakes — the governor

```bash
python3 $SP/retake_governor.py run --manifest callsheets/EP01_SC04.manifest.json --scene EP01_SC04 [--max-rolls 12] [--parallel 6]
# exit 0 = all shots locked · exit 3 = one or more Escalation/1 written
```

Per shot: roll → QC → deterministic auto-fix for the reason code → roll again, **at most `MAX_AUTO_RETAKES = 2`** (hard-coded ceiling; a CallSheet may lower it, never raise it). Then it stops, writes `Escalation/1` with evidence and 2–4 lettered options, and the AD asks the Director. Safety blocks escalate immediately. A per-scene `max_rolls` budget backstops the whole scene. The governor is the only sanctioned way to roll; no agent re-rolls by hand.

## 10. Context discipline

- **Reference by URI.** Paths + one ≤160-char note. Never paste prompts, QC JSON, transcripts or images into a message.
- **Evict on lock.** After `scene_summary.json` exists, the scene is referred to only by that path and its `one_line`. The Editor reads `locked_takes` from it; nobody re-reads dailies chatter.
- Contact sheets are looked at by the agent that needs them (`read_file` on the PNG), then cited by path.

## 11. Telemetry

`scripts/telemetry.py` writes OpenTelemetry-shaped spans (trace/span/parent ids, ns timestamps, attributes, status) to `reports/trace.jsonl`; exports via OTLP too if the SDK and `OTEL_EXPORTER_OTLP_ENDPOINT` are present. The governor and camera already emit `scene → shot → camera.roll / qc` spans and record generative + LLM tokens from the API `usage` block. Propagate the parent span to subagents via `AGY_SPAN='<span json>'`.

```bash
python3 $SP/telemetry.py report --production production --episode EP01 --md > reports/EP01_efficiency.md
```
Reports usable seconds (masters), generated seconds, **yield**, rolls ok/total, LLM and generative tokens, **tokens per usable second**, and a per-department table (spans, ms, tokens, errors). The Producer owns this.
