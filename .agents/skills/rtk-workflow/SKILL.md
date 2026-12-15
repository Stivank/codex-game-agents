---
name: rtk-workflow
description: Use an already installed RTK command-line filter selectively for large terminal output, with raw-output fallback; no hooks required.
---

# rtk-workflow

- Check rtk --version and local documentation. If missing, continue with native targeted commands; do not install automatically. See docs/token-optimization.md for opt-in setup.
- In project execution mode, use supported explicit commands such as rtk git status or rtk git diff when the summary is sufficient. Do not wrap commands that require exact bytes or machine-readable results.
- Use the ordinary underlying command for complete output, or rtk bypass with supported versions. On failure, unexpected output, debugging or a learning request, use unfiltered output. Preserve exit status and diagnostics.
- Compare rtk gain estimates with actual task success and observed usage if available. A reduction in terminal output does not equal Plus quota savings.
- Never enable global hooks, proxy, LLM routing, telemetry or paid services. Project hooks require explicit approval; no hook should be enabled just by reading this skill.
