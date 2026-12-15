---
name: lean-agent-orchestration
description: Plan scoped Codex work with minimal token waste and delegate only independent tasks that benefit from parallelism.
---

# lean-agent-orchestration

1. Read only relevant existing instructions and files. Identify acceptance criteria, risk and tools; reuse existing workflows.
2. Default to one agent for small tasks. For complex work, use at most two specialist subagents at once unless the user asks for more; prefer read-only audits and tests that can run independently.
3. Assign disjoint write scopes and require concise evidence-based returns. Avoid duplicate scans, model-specific hardcoding and broad repeated test suites.
4. Implement a small change, test affected behavior and stop at the agreed checkpoint. Escalate cost, large downloads, irreversible changes or uncertainty instead of silently expanding scope.
5. Report changed files, commands/results, untested areas and remaining work; do not invent token counts.
