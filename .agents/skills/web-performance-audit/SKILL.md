---
name: web-performance-audit
description: Audit and improve an existing web project's loading speed, asset weight and runtime performance without redesigning it.
---

# web-performance-audit

1. Inspect stack, routes, existing measurements and asset sizes. Record baseline on representative desktop and mobile viewports using the same build and throttling.
2. Locate LCP, CLS, render blocking, excessive JS and redundant media requests. Prioritize measured bottlenecks, not speculative rewrites.
3. Optimize images (AVIF/WebP where supported, dimensions, srcset, loading priority), fonts, CSS/JS and caching individually. Preserve approved art, navigation and animations.
4. Re-run measurements and smoke tests; compare before/after with exact conditions. Report regressions, sizes and remaining constraints. Never invent Lighthouse scores.
5. Keep changes scoped; do not introduce backend, frameworks or paid services unless requested.
