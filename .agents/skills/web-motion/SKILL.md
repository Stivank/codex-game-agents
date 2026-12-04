---
name: web-motion
description: Use when implementing cinematic onboarding, SVG routes, CSS transitions, layered parallax, page navigation or animated interactive editorial experiences.
---

# web-motion

1. Storyboard only meaningful motion beats; record durations, triggers, exits and reduced-motion behavior.
2. Build an accessible static route first. Use real links, buttons, keyboard controls, readable status updates and visible skip/cancel. No forced animations or navigation delays for ordinary browsing.
3. Prefer CSS transform/opacity and a single requestAnimationFrame loop for path following; use SVG getPointAtLength for position and tangent for orientation. Separate images, route overlay and effects. Cancel timers/frames, prevent duplicate navigation and reset state on pageshow.
4. Use WebGL or third-party animation libraries only if a measured browser comparison justifies their cost, with a working 2D fallback and cleanup. Avoid perpetual motion, flashing, autoplay audio and scroll hijacking.
5. Verify full route, skip, reduced motion, back/forward, mobile and no-JS. Report observed performance and any untested cases; do not claim a browser test without running it.
