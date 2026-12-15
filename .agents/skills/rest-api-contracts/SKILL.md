---
name: rest-api-contracts
description: Integrate external REST APIs and define stable contracts with error handling, caching and testable adapters.
---

# rest-api-contracts

- Inspect API docs, terms, authentication, rate limits and example payloads; avoid undocumented endpoints and leaking keys in frontend.
- Define minimal data mapping, request timeout/cancellation, failure states and bounded retries only for safe requests. Do not cache secrets or personal data.
- Mock deterministic fixtures for testing; use real API smoke requests only when allowed. Check pagination, missing fields, unknown enum values and malformed responses.
- Document data origin, schema, examples and limitations; do not make unsupported promises about availability or licensing.
