---
name: token-usage-benchmark
description: Evaluate whether a context optimization improves comparable tasks using observed evidence and no fabricated savings.
---

# token-usage-benchmark

- Compare a baseline and one intervention at a time on equivalent tasks, starting commits, model/settings, tool permissions and acceptance tests. Use isolated copies and avoid unnecessary repeat runs.
- Capture available usage metrics (input, cached input, output, duration, tool calls, task success); record RTK estimated savings separately. If only Plus quota percentage is visible, label it coarse and do not infer exact tokens.
- Compare correctness and rework, not just fewer bytes; include missed diagnostics and failed tests. No claim of guaranteed savings or fixed percentage.
- Avoid costly benchmarks unless user approves. Recommend retaining a tool only if measured benefit and task quality justify it.
