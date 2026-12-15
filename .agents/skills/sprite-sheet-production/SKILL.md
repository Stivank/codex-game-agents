---
name: sprite-sheet-production
description: Prepare 2D sprite sheets, animation frames and texture atlases for Godot or browser games.
---

# sprite-sheet-production

- Establish frame size, camera, pivot, padding, animation names, fps and alpha convention. Inspect source rights and engine import settings.
- Generate or draw consistent frames using local Blender, LibreSprite, Krita or available image tools; avoid frame-to-frame drift. Use nearest-neighbor only for pixel art; retain masters.
- Pack frames with correct spacing and metadata, test origin, transparent edges and timing in actual engine. Avoid automatic trimming if it breaks pivots.
- Verify gameplay visibility, idle/walk/attack loops and texture sizes; provide reproducible source-to-atlas steps.
