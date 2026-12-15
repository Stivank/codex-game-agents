---
name: godot-save-and-qa
description: Audit Godot save persistence, deterministic gameplay tests and export behavior; use for regressions and release readiness.
---

# godot-save-and-qa

1. Identify project version, save schema, file paths, backup policy and test framework. Do not touch real player saves; use isolated temporary fixtures.
2. Test first run, save/reload, empty/corrupt/missing files, migration, backup recovery and interrupted writes. Keep valid backup until new save is validated; use atomic replacement where supported.
3. Test duplicate rewards, scene reload, invalid IDs, failed resource loads, and explicit error/assertion handling. Report actual return codes, unexpected errors and skipped tests.
4. Verify export presets and required data files. Test web persistence after reload if applicable; distinguish headless checks from browser or GUI checks.
5. Provide reproduction, evidence and risk-ranked findings; avoid broad rewrites.
