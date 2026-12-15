---
name: token-budget-management
description: Keep coding sessions efficient by limiting repeated tool work and selecting appropriate skill and agent scope.
---

# token-budget-management

- Set a small deliverable and acceptance criteria. Use only relevant skills and independent specialist agents; default to no subagents for a small fix. Read lean-agent-orchestration when relevant.
- Avoid repeated large scans and duplicative tests; cap tool output by relevance, not arbitrary line truncation that hides errors. Preserve exact diagnostic output on failure.
- Establish stop conditions: verified deliverable, unresolved blocker, or requested checkpoint. Do not invent token counts or confuse context occupancy, cached input, output and subscription quota.
- Prefer concise progress reports for execution; keep final evidence and explanations needed by the user. Study mode takes precedence.
- Do not install plugins, change reasoning settings or bypass approval to save tokens.
