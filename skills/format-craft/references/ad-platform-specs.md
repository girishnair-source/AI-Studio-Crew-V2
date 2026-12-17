# Platform Delivery & Safe-Zone Specifications

## Aspect Ratios & Master Resolutions
| Surface | Aspect | Recommended Master | Notes |
| --- | --- | --- | --- |
| YouTube Shorts / Reels / TikTok | `9:16` | `1080x1920` (24 or 30 fps) | Vertical native framing; stack subjects vertically |
| YouTube / Web / Broadcast | `16:9` | `1920x1080` or `3840x2160` | Standard widescreen master |
| Social Feed / LinkedIn | `1:1` or `4:5` | `1080x1080` / `1080x1350` | Reframe cleanly via `deliver.py` without slicing heads or supers |

## UI Safe Zones (Keep Text, Logos & Faces Inside)
- **Vertical `9:16` (`1080x1920`):**
  - Top margin clear: **12–15%** (~230–280 px) for platform headers/camera notch.
  - Bottom margin clear: **20–22%** (~380–420 px) for captions, audio ticker, and CTA buttons.
  - Right margin clear: **12–15%** (~130–160 px) for like/comment/share rail.
- **Widescreen `16:9` (`1920x1080`):**
  - Action safe: **5%** inset on all sides; Title safe: **10%** inset on all sides.

## Audio Loudness & True-Peak Targets (`sound-mixer`)
- **Social / Mobile / Web:** `-14.0 LUFS` integrated (`±0.5 dB`), true peak `<= -1.0 dBTP`, 48 kHz AAC/PCM.
- **Broadcast / TV:** `-23.0 LUFS` (EBU R128) or `-24.0 LUFS` (ATSC A/85), true peak `<= -1.0 dBTP`.
- **Muted autoplay readiness:** On mobile social feeds, frame 0 through second 2 must communicate the hook visually (action + readable caption/title) even with sound muted.
