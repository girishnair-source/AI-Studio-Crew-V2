# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in AI Studio Crew, please report it privately via GitHub Security Advisories (or open a private report to the repository maintainer) rather than posting exploit details in a public issue.

## Security Model & Trust Boundaries

1. **Local Studio Hub (`studio_board.py serve`):**
   - Binds to `127.0.0.1` only (never expose directly to untrusted networks).
   - Enforces a per-session CSRF token (`X-Studio-Token`), `Origin` validation, `application/json` content-type checks, and a 256 KiB payload size cap on `POST /api/notes`.
   - Restricts `GET` requests to safe media/HTML extensions and blocks `.scratch/`, `reports/`, dotfiles, and directory listings.
2. **Vertex AI Credentials (`camera_roll.py`, `casting_sheet.py`, `lyria_cue.py`, `dailies_qc.py`):**
   - Access tokens (`AGY_ACCESS_TOKEN` or `gcloud`) are only transmitted over HTTPS to `*.aiplatform.googleapis.com` with HTTP redirects disabled.
   - Local configuration (`~/.config/ai-studio-crew/config.json`) is written outside the git repository with `0600` permissions.
3. **Agent Execution Policy (`agents/*.md`):**
   - Crew agents are configured with `commandExecutionPolicy: auto` to run local studio scripts (`ffmpeg`, `ffprobe`, Python tools) smoothly during production runs.
   - **Treat scripts, ShotLists, CutSheets, and `director_notes.json` as trusted inputs.** Do not run Autopilot or load untrusted third-party JSON/scripts into a workspace without reviewing them first.
