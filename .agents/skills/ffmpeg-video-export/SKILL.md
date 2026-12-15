---
name: ffmpeg-video-export
description: Inspect, edit, caption, normalize and export local short videos using FFmpeg and ffprobe.
---

# ffmpeg-video-export

1. Probe input with ffprobe -v error -show_streams -show_format -of json INPUT. Record dimensions, fps, codecs, duration and audio tracks.
2. Choose a target aspect ratio and crop/pad after inspecting framing; avoid stretching. Use explicit stream mapping, H.264/AAC MP4 when supported and yuv420p for common compatibility.
3. For cuts, subtitles, fades and audio normalization, choose filters compatible with installed FFmpeg. Use two-pass loudnorm when precise integrated loudness is required; check for clipping. Escape paths and subtitle filters correctly on Windows.
4. Preserve source, use a unique output path and no-overwrite (-n) by default. Inspect exported duration, dimensions, codec and audio; play a sample near start, middle and end.
5. Record actual commands and settings. Do not claim platform-specific compliance unless current specs were checked.
