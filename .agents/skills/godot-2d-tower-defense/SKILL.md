---
name: godot-2d-tower-defense
description: Implement or refine a 2D Godot 4 tower-defense loop, keeping existing architecture and art direction.
---

# godot-2d-tower-defense

1. Inspect existing project.godot, scenes, resources, game-state and save architecture; map the current game loop before coding.
2. Keep simulation data separate from presentation: paths, enemy waves, towers, targeting, effects, gold and progression. Follow current resource/data conventions.
3. Make one small playable vertical slice; use deterministic seeded tests where feasible. Handle pause, victory/defeat, targeting edge cases and overlapping UI.
4. Test wave completion, purchase/sell rules, economy, save/reload and reset. Run Godot headless where supported and manually verify a playable scene.
5. Keep art 2D unless explicitly requested; use original assets, do not copy copyrighted game sprites or replace the engine.
