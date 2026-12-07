# Module: code

## Goal

Reliability, architecture (Clean Architecture, SOLID), and maintainability.

## Tiers

- **Required:** 1 to 4, 7, 8.
- **If the feature exists:** 5, 6 (concurrency, payments, jobs), 9 (projects with a domain layer).
- **Later:** 10 to 17.

## Checklist

### Reliability

1. **Null and empty arrays.** Property or index access with no check: `$row['x']` after a `fetch()` that can return `false`, `data[0]` with no length check, `!` in Dart, missing optional chaining.
2. **Network timeouts.** HTTP clients with no timeout (`curl` without `CURLOPT_TIMEOUT`, `axios` without `timeout`, `Http::` without `timeout()`).
3. **DB transactions for multi-table operations.** Inserts/updates to two or more tables that must stay consistent, with no `beginTransaction`/`DB::transaction`/`$queryRunner`.
4. **Swallowed errors.** Empty `catch (e) {}`, a `catch` that only returns `null` with no log, `@` in PHP, `.catch(() => {})`.
5. **Race conditions.** Check-then-act with no lock (`SELECT stock` then `UPDATE stock`), balances computed in the app and then written.
6. **Retry and idempotency.** Unlimited retries or no backoff, payment operations that can double on retry.

### Architecture

7. **Business logic separated** from controllers, routing, or UI. Finding: a controller holding SQL, price calculation, and HTML rendering at once.
8. **SOLID.** Name the violated principle with evidence. Examples: SRP (one class handling auth, email, and reports), DIP (`new MysqlRepo()` directly inside a service).
9. **Clean Architecture.** The domain layer imports the framework or database.
10. **God class.** Over about 500 lines or over 20 public methods with mixed responsibilities.
11. **Overlong functions.** Over about 80 lines or nesting deeper than 4 levels.
12. **Duplication.** The same logic block in two or more places.

### Maintainability

13. **Unclear names** (`$a`, `data2`, `doStuff`).
14. **Magic numbers** for business rules (`if ($total > 150000)`).
15. **Dead code.** Uncalled functions, long commented-out blocks.
16. **Stale comments** that contradict the code.
17. **Visible tech debt.** `TODO`, `FIXME`, `HACK` on critical paths.

## Severity rules

- Items 10 to 17 are at most 🟡 unless they cause a real bug.
- Do not report style that is only taste.

## See also

- Transactions and queries: `db.md`.
- Timeouts from the performance side: `performance.md`.
- Tests for fragile paths: `test.md`.
