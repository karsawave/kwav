# Module: db

## Goal

Database schema, indexes, queries, transactions, migrations, and backup.

## Tiers

- **Required:** 1, 2, 3, 4, 5, 8.
- **If the feature exists:** 6 (aggregate/report queries), 7 (long-running servers: Node, workers), 9, 10 (migrations exist).
- **Later:** 11, 12, 13.

## Checklist

1. **Schema constraints.** Foreign keys for relations, `UNIQUE` for email/username/codes, `NOT NULL` for required columns. Look in migrations, `schema.sql`, `schema.prisma`, entities.
2. **Indexes for frequent queries.** Columns in frequent `WHERE`, `JOIN`, `ORDER BY` with no index. Name the query and the column.
3. **N+1.** Queries inside loops: `foreach (...) { $db->query(...) }`, `for (...) await repo.find(...)`, lazy relations in Blade/Twig loops. Fix: one query with `IN (...)`/`JOIN`, or the ORM's eager loading.
4. **Select only needed columns.** `SELECT *` in list endpoints or large tables, especially with heavy or sensitive columns.
5. **Pagination.** List queries with no `LIMIT`.
6. **Heavy queries.** `LIKE '%x%'` on large tables, functions on indexed columns in `WHERE` (`DATE(created_at) = ...`), correlated subqueries.
7. **Connection pooling.** A new connection per request on a long-running server, unbounded pools.
8. **Transactions** for multi-table or read-then-write operations. (If already reported under `code.md` item 3, merge.)
9. **Safe migrations.** A `down()`/rollback exists, no locking changes to large tables (adding a `NOT NULL` column with no default on old MySQL, big `ALTER` with no strategy), backup before production migrations.
10. **Migrations in the repo.** The schema is managed by migrations, not changed by hand on the server.
11. **Backup and restore tests.** See `infra.md`.
12. **Least-privilege DB user.** Not `root`, no `GRANT ALL` for the app. (Merge with `security.md` item 29 if already reported.)
13. **Correct data types.** Money uses `DECIMAL`/integer cents, not `FLOAT`. Time uses a time type with a clear time zone.

## See also

- SQL injection: `security.md` item 2.
- Measuring slow queries: `performance.md` item 1.
- Server backup: `infra.md`.
