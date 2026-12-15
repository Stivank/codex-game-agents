---
name: vanilla-js-api-ui
description: Build maintainable browser JavaScript features using fetch, promises, DOM, filters, pagination and Web Storage without unnecessary frameworks.
---

# vanilla-js-api-ui

- Read HTML structure and existing JS style; use DOMContentLoaded or deferred scripts. Identify API endpoints and actual JSON shapes before coding.
- Handle loading, empty, error and success states; check response.ok before json(); use one clear async/await or then/catch pattern. Encode query values. Use textContent or safe DOM creation for external values.
- Keep state separate from render; reset pagination after filtering; avoid duplicate listeners and race conditions on rapid selections. Store only non-sensitive data in localStorage, guard malformed JSON.
- Verify network failure, empty results, filter reset and keyboard interaction in browser. Explain data flow from event to fetch to state to DOM with small functions; preserve classroom constraints.
