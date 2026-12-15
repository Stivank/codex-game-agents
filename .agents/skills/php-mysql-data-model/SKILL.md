---
name: php-mysql-data-model
description: Design small relational schemas and migrations for PHP/MySQL or MariaDB applications; audit SQL and CRUD data integrity.
---

# php-mysql-data-model

- Identify entities, relationships, keys, nullable fields, constraints and access patterns. Keep schema compatible with installed DB version; use utf8mb4 and explicit types.
- Use versioned migrations and test fixtures, parameterized SQL/Query Builder, appropriate indexes and transactions. Never interpolate untrusted values or expose real data.
- Validate CRUD, foreign keys, duplicate rows, deletion policy and rollback on isolated test DB. Use EXPLAIN for measured slow queries, not speculative indexes.
- Return a compact schema diagram or table, migration order, example queries, test evidence and assumptions. Do not execute destructive SQL without approval.
