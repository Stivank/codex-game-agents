---
name: remotion-motion-video
description: Create original programmatic motion-graphics and educational videos in React with local Remotion rendering.
---

# remotion-motion-video

1. Inspect existing Node/React/Remotion versions and package scripts. Prefer the upstream Remotion plugin for version-specific guidance; check current license for the intended use before rendering commercially.
2. Create a composition with explicit dimensions, fps and duration; use frame-driven deterministic animation (interpolate, spring, sequences), not wall-clock timers.
3. Separate scenes and reusable components; keep audio/captions aligned to frames, use licensed fonts and media, and design for safe areas and mobile readability.
4. Preview in Remotion Studio if available, render short samples locally, inspect frames and audio, then export final video with the existing CLI. Keep source and editable timing data.
5. Do not enable cloud rendering, paid APIs or external generation without authorization. Remotion generates motion graphics via code; it is not inherently a photorealistic video model.
