---
name: clip-selection-and-edit
description: Turn authorized long-form source footage into coherent short vertical clips using local transcription, FFmpeg and editorial review.
---

# clip-selection-and-edit

1. Inventory source permissions, audience, platform, duration and desired narrative. Preserve originals; reject footage without permission for intended reuse.
2. Transcribe with installed local Whisper-compatible tooling if available; keep timestamps and confidence flags. If absent, use supplied transcript or ask before installing/downloading models.
3. Select self-contained excerpts with a truthful hook, setup, payoff and enough context; record exact in/out timecodes. Avoid deceptive cuts and unsupported claims.
4. Crop/reframe for 9:16 using subject-aware review, maintain safe areas, add readable captions and consistent audio. Make an edit decision list before rendering.
5. Render a short preview, review timing, cuts, audio and captions; export with FFmpeg using the export skill. Do not publish automatically.
