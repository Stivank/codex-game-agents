---
name: blender-to-2d-assets
description: Use local Blender Python rendering to create original 2D sprites, icons, backgrounds or sprite sheets from temporary 3D assets.
---

# blender-to-2d-assets

1. Confirm target art direction, output dimensions, camera angle, lighting, transparency and target engine. A 3D source asset does not require a 3D game.
2. Use Blender background mode with bpy scripts, e.g. blender -b --python script.py (check installed binary/version). Keep scripts, source .blend files and render outputs separate.
3. Build simple procedural geometry or use explicitly licensed models. Use orthographic camera, coherent lighting and consistent origin; render a small preview before full batch.
4. Render PNG sequences with alpha if required, assemble atlas and metadata using local tools. Verify alpha, clipping, silhouette, frame order and scale in target Godot/Web scene.
5. Record reproducible commands, seed, asset rights and dependencies; do not call paid model services by default.
