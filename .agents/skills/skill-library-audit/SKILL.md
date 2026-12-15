---
name: skill-library-audit
description: Review and organize Codex skills, custom agents and plugins for safe selective reuse across projects.
---

# skill-library-audit

- Inventory SKILL.md names, paths, agents TOML, tool/plugin dependencies and project instructions; detect duplicates and overlapping triggers.
- Check current Codex docs for format and discovery. Verify upstream owner, license, pinned version/commit, supporting files and executable scripts before import; never blindly install from a viral list.
- Separate local workflows, optional external tools and paid APIs; annotate credentials, network permissions, cost and platform needs. Prefer explicit opt-in and no global hooks.
- Validate manifest references and syntactic structure; install only selected profiles into target project after dry run. Report untested behavior and avoid overwriting existing resources.
