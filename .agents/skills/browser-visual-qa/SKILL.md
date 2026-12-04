---
name: browser-visual-qa
description: Use when validating a responsive static website or interactive front end with real browser screenshots, keyboard and accessibility checks.
---

# browser-visual-qa

1. Identify the actual runtime and available browser tooling; use existing browser automation or install a documented, pinned dev-only tool when authorized. Never expose credentials or publicize a local project.
2. Serve locally if needed; test direct-file use too when promised. Capture screenshots at 320, 390, 768 and 1440 px and inspect them, not just DOM metrics.
3. Test every route and navigation action, keyboard tab order, focus, reduced motion, no JS, back/forward, storage errors, console errors and missing assets. Check contrast, zoom, accessible names and target sizes.
4. Exercise each animation at start/middle/end and the skip/cancel path. Compare actual timings and loading measurements under a documented environment; distinguish observed results from estimates.
5. Record expected vs actual, reproducible steps, evidence and severity; fix blockers and rerun regression tests. Document unavailable browsers/tools and manual checks rather than inventing passes.
