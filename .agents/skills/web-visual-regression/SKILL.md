---
name: web-visual-regression
description: Validate responsive layouts, navigation, transitions and accessibility with browser screenshots and Playwright.
---

# web-visual-regression

1. Identify approved visual references, routes, breakpoints and interaction states. Capture baseline screenshots using fixed viewport, deterministic data and reduced motion where needed.
2. Use existing browser tooling or Playwright. Check keyboard navigation, focus, overflow, console errors, links, motion preferences and mobile touch targets.
3. Compare before/after at matching dimensions; distinguish expected differences from regressions. For animation test both start/end states and route changes.
4. Fix only authorized regressions. Keep evidence paths, commands, dimensions and untested states in the report. Do not claim a visual check without opening screenshots.
