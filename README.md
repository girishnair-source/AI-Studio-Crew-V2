# AI Studio Crew : Let's hire your crew

> **Disclaimer:** This project is intended for demonstration purposes only. It is not intended for use in a production environment.

> **You direct. We're the crew.**

You now have a film crew that lives inside Antigravity. You don't operate any
of them. You talk to **one person i.e. the 1st AD**, the way you would on a real
set. The AD breaks down what you want, calls the right people, runs dailies,
and brings you the cut. You pick the take.

---

## 1. Hire the crew (10 minutes, once)

Think of this as the crew moving into the studio. All you need is Antigravity - Google's home grow tool that allows anyone to build in the agent-first era. Antigravity will help you to bring the crew in.

1. **Download & Install Antigravity**: https://antigravity.google/
   and sign in with your Google Cloud account.
2. **Open a new chat and paste this:**

   > Bring in my film crew. Clone **https://github.com/girishnair-source/AI-Studio-Crew-V2.git**
   > into my Antigravity plugins folder as `ai-studio-crew`, enable the plugin,
   > set `AGY_PROJECT` to my Google Cloud project `<your-project-id>`, run its tech
   > check, and tell me when the 1st AD is ready to take a brief.

   Antigravity clones the repo, switches the plugin on, runs the studio's
   `doctor` (are the cameras reachable? am I signed in?) and reports back in
   plain words. If it asks you to restart, restart.
3. **Pick the 1st AD as your main agent** in the agent picker. From now on,
   every conversation starts with the AD.

That's it. You never install or configure the individual crew members. You may have to restart anti-gravity for the plugin to activate

---

## 2. Start a show

Tell the AD what you're making — title, aspect ratio, mood/style, and any character reference images.

The AD creates the production folder and sends **Casting** to work. You get back **two options** for your lead as side-by-side casting sheets — a front portrait, a turnaround, and five expressions. Once you pick and lock a look, it lives in the show's **bible**, and every department reads the bible.

If anyone speaks in your show, **Casting** locks a verbatim voice fingerprint alongside their visual look so the voice stays consistent across every clip. Meanwhile, **Production Design** locks your recurring sets, locations, props, and visual palette into `bible/locations/` and `bible/style/look.md`.

---

## 3. Shoot a scene

Brief the AD in your own words — episode, scene, setting, mood, target runtime, and dialogue/script — and ask for dailies.

What happens behind the door (you don't have to watch):

| Who | What they do |
|---|---|
| **1st AD** | Writes the typed CallSheet, decides which departments are needed, orchestrates the crew |
| **Producer** | Owns tech readiness (`doctor`), budget caps, lane selection, token telemetry, and schedule feasibility |
| **Production Designer** | Locks recurring locations/sets (`bible/locations/`), props, lighting atmosphere, and visual palette |
| **Casting Director** | Locks character identity (`front.png`, turnaround, expressions), hair/makeup/wardrobe continuity, and voice fingerprint |
| **Script Supervisor** | Audits pre-roll bible readiness and dailies continuity (identity, props, eyelines, 180° axis, blocking) |
| **DOP** | Writes the shot list — lenses, lighting, previs keyframes, script-driven durations (`duration.py`), emotional blocking, and dialogue performance direction |
| **Stunt & Safety** | Lints every shot and restages anything that would get refused without losing the dramatic beat |
| **Camera** | Executes parallel video generation, multi-angle coverage, and last-frame chaining via the retake governor |
| **Sound & Mix** | Audits dialogue/prosody/ASR on dailies, synthesizes SFX/foley stems, and delivers the final LUFS mix |
| **Composer** | Scores original instrumental cues timed to the cut's hit points and silences |
| **Editor** | Cuts for rhythm, adds deterministic titles/captions, hero-matches the color grade, and delivers final masters + Resolve/Premiere OTIO/EDL |

Then the AD comes back to you with **dailies**: a contact sheet per take (a strip of frames you can see in chat), a one-line note per take, and a prompt to pick the takes you want or request adjustments.

---

## 4. Finish the scene

Once you've picked takes:

- **Editor** cuts it, trims to dialogue/beats, adds deterministic titles/captions, matches the color grade across shots, and delivers the final masters + OTIO/EDL timelines for Resolve or Premiere.
- **Sound & Mix** lays in SFX, foley, and room tone, balances dialogue/music/effects with slow-release ducking, and normalizes loudness for phones or broadcast.
- **Composer** writes and maps original instrumental cues timed to the cut's hit points (and keeps music off dialogue unless asked).

You get: the cut, the master, and a short delivery note. Every version is
kept; nothing is overwritten.

---

## 5. How to talk to the crew

- **Talk to the AD** in normal language. Scene, mood, length, what matters.
- **You can call anyone by name** when you want to direct a specific department (e.g., colorist, editor, mixer). They answer you directly and tell the AD afterwards.
- **Choose how much you want to approve** by telling the AD once:
  - *"Director's cut"* — show me every shot before you move on.
  - *"Dailies"* (default) — shoot the whole scene, then show me.
  - *"Second unit"* — just bring me the finished scene.
- **The crew has opinions.** The DOP will push back on a whip-pan in vertical;
  Sound & Mix will refuse to fade over a clipped word and ask for a retake.
  You always get the final say — say "do it anyway" and they do.
- **You'll only be interrupted for creative or money questions.** Which take,
  what tone, over budget. Anything technical — a refused shot, a slow server,
  a sign-in problem — the crew handles and tells you afterwards.

---

## 5a. Autopilot — hand over the whole script

You don't have to work scene by scene. Give the AD the entire script and say:

> *"Here's Episode 1. Run it on autopilot and bring me the master."*

The AD breaks the script into scenes, does pre-production once (casting,
voices), shoots every scene in order, picks the takes itself, cuts, scores,
mixes and delivers the episode — with a log of every decision it made and why.
It will only stop to ask you if a beat can't be staged within the studio's
rules, a line won't fit without changing your script, the budget cap is hit,
or a reference is missing.

**Tip:** try it on a 2–3 scene script first. A ~90-second episode takes
roughly 30–60 minutes unattended. Prefer to approve things yourself? Say
*"director's cut"* (every shot) or *"dailies"* (every scene).

---

## 6. Things that will happen (and what they mean)

| You see | It means | What to do |
|---|---|---|
| "Stunt & Safety restaged shot 3" | The original staging would have been refused by the studio's content rules. The beat is kept, the staging changed. | Nothing, unless you dislike the new staging — say so. |
| "Camera is queued — the lot is busy" | The video service is overloaded right now. The Producer has switched lanes or is retrying. | Wait, or ask for drafts at lower quality. |
| "Two takes, both with a clipped last word" | The line was slightly too long for one clip. | The DOP will shorten or split it across chained shots; approve the new split. |
| "Please sign in to your Google account" | Your session expired. | Do the sign-in the AD describes; say "go again". |
| "Face drifted between takes" | A character was shot without a front-facing reference. | Let Casting make the front portrait (one minute), then re-shoot. |

---

## 6a. Guardrails you can rely on

- **No runaway retakes.** At most two automatic retakes per shot. On the third failure the crew stops and asks you a two-to-four-option question ("split the line / accept and trim / cut the clause?").
- **No chatter.** Crew talk to each other in short structured notes, not paragraphs — so the budget goes into pictures, not conversation.
- **Everything is traced.** Every hop is timed and token-counted; the Producer's episode report shows **tokens per usable second** of finished video, by department.

## 7. Where your work is

Everything for a show is in one folder called `production/`:

```
bible/        your cast, voices and look — the show's memory
callsheets/   what the AD planned, and the decision log
dailies/      every take, with contact sheets and notes
cuts/         every version of every cut (+ timelines for Resolve/Premiere)
music/ sfx/   cues and effects
masters/      finished files
reports/      what it cost, what was re-shot and why
```

Copy that folder and you have copied the show — cast, voices, look and all.
Next episode, the crew already knows your characters.

---

## 8. Your first ten minutes — a script

1. "1st AD, run a tech check."
2. "Start a new production called **[title]**, vertical, **[mood]**. Here's my lead." *(images)*
3. Pick a casting option.
4. "Episode 1, scene 1 — **[one paragraph of what happens]**. Under **[N]** seconds. Bring me dailies."
5. Pick takes.
6. "Finish it. Deliver a master for phones."

Welcome to the lot.

---

## Appendix — for the people who maintain the lot

**The crew (11 agents):** `first-ad` (main) · `producer` · `production-designer` · `casting-director` · `script-supervisor` · `dop` · `stunt-safety` · `camera` · `editor` · `sound-mixer` · `composer`

**Skills / tools:** `model-cards` (living per-model knowledge: Omni 1.2 Flash/1.1, Veo 3.1, Nano Banana 2.1, Lyria — verified vs documented, failures + workarounds, observations log) · `format-craft` (studio-native editorial playbooks across 12 formats plus editing, captions, cost discipline, safe zones, and finishing QC) · `studio-protocol` · `camera-roll` (`camera_roll.py`) · `casting-sheet` · `shot-grammar` · `safety-staging` (`prompt_lint.py`, `triggers.json`) · `composer-cue` (`lyria_cue.py`) · `sound-sfx` (`sfx_synth.py`) · `dailies-qc` · `editor-assemble` (`assemble.py`, `title_reveal.py`, `grade.py`, `deliver.py`) · `mixer` (`mix.py`)

**Configuration lives in one place:** `skills/camera-roll/scripts/camera_roll.py` → `CONFIG` (model IDs, hosts, projects, lanes, clip cap). Env overrides: `AGY_LANE`, `AGY_FALLBACK_LANE`, `AGY_PROJECT`, `AGY_ACCESS_TOKEN`, `AGY_PRODUCTION_DIR`. Tech check: `python3 skills/camera-roll/scripts/camera_roll.py doctor`.

**Requirements:** Python 3.9+, `numpy`, `Pillow`, `ffmpeg`/`ffprobe`, and Google Cloud authentication (`gcloud auth login` or `AGY_ACCESS_TOKEN`) with Vertex AI enabled on your project (`AGY_PROJECT`). See `requirements.txt` and `SECURITY.md`.

**Manual install:** clone into `~/.gemini/config/plugins/ai-studio-crew/` and restart Antigravity.

**Status:** v0.1 — full crew pipeline, Vertex AI backends (Omni / Veo / Nano Banana / Lyria), Studio Hub & Dailies Board UI, ASR & visual continuity QC, and automated test suite.
