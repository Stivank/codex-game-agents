---
name: backend-auth-security
description: Review authentication, sessions, authorization, CSRF, XSS and input validation in a small web backend.
---

# backend-auth-security

- Map trust boundaries, entry points, roles and sensitive data. Use framework-supported authentication/session/CSRF mechanisms; verify installed version.
- Check password hashing, session rotation, cookie flags, access control per resource, validation and output encoding, parameterized queries, secret handling and upload restrictions.
- Test allowed and forbidden actions using isolated test users; avoid touching production accounts. Fix minimal root causes and preserve usability.
- Report severity, reproduction, proposed mitigation and residual risks. Never print secrets or claim a full security audit from a narrow review.
