---
name: runway-provider-evaluation
description: Evaluate or integrate optional Runway generative media workflows only when an external paid provider is explicitly requested.
---

# runway-provider-evaluation

- Check current Runway developer docs, plugin version, available models, price and rate limits. Distinguish web subscription from developer API credits and Codex quota.
- Default to planning, no network generation. Estimate cost from official pricing and requested duration/resolution; require explicit approval for spend, account setup, uploading media or generation.
- If authorized, use official SDK or plugin, secret environment variables and bounded polling/retry; track task IDs and actual credit use. Never log keys.
- Compare local/programmatic alternatives; verify output rights, consent and synthetic disclosure. Do not promise free generation.
