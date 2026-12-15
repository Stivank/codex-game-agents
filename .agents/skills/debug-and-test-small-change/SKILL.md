---
name: debug-and-test-small-change
description: Diagnose bugs systematically and verify a focused fix using reproducible tests without broad rewrites.
---

# debug-and-test-small-change

- Reproduce failure with exact input, command and expected/actual output. Read relevant logs and changed files; form one testable hypothesis.
- Add a minimal failing regression test where practical. Correct the root cause, not just symptoms; avoid unrelated formatting/dependency upgrades.
- Run affected tests, inspect failures and exit codes, check edge cases and report actual coverage. If tests cannot run, say why and provide manual steps.
- Use git diff to review scope; preserve user changes. Do not commit or push unless authorized.
