---
name: semantic-code-search
description: Locate definitions and references through native search or optional Serena language-aware MCP without indiscriminate file reads.
---

# semantic-code-search

- Identify language, repo roots and target symbol. Use rg and existing LSP/index first; if Serena is already enabled and supports the language, use its symbol and reference tools.
- Read only the definition, callers and relevant tests; expand when dynamic dispatch, templates or framework routing make static results incomplete.
- Confirm changes against exact files and runtime behavior. Do not assume index completeness for PHP, JS or GDScript; use text search fallback.
- Do not install or enable MCP without approval. Use read-only navigation unless explicitly assigned a write; verify work with focused tests.
