---
name: procedural-3d-prototype
description: Prototype optional explorable 3D scenes or interactive effects with local Blender, Three.js or Godot only when explicitly requested.
---

# procedural-3d-prototype

1. Confirm target platform, existing engine, GPU constraints and small vertical slice. Never migrate an existing 2D project without approval.
2. Choose one runtime and create terrain/geometry/materials procedurally or from licensed local assets; avoid high-poly duplication, prefer instancing and LOD where applicable.
3. Implement camera and controls, collision, lighting, shadows and optional water with simple shaders. Use local audio synthesis or licensed audio.
4. Check visual results, frame time, asset sizes, load and controls; compare fallback paths for unsupported GPU features. Do not promise photorealism or a full game from a demo.
