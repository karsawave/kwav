# Module: system

## Goal

Map the project's architecture before other audits. This module's output is context for `/kwav all`.

## Checklist

### Required

1. **Component map.** Main components (frontend, backend, worker, database, cache, storage) with folder paths.
2. **Entry points.** `index.php`, `main.ts`, `public/index.php`, `main.dart`, `main.js`, route files.
3. **Main data flows.** For the 1 to 3 most important flows (login, core transaction), list the steps from request to storage with a file path per step.
4. **External integrations.** Every external API, payment gateway, email, cloud storage. For each: call location, whether a timeout is set, what happens on failure.
5. **Risky features.** Mark present or absent: upload, public API, admin panel, fetching user-supplied URLs, payment/webhook, self-hosting. Other modules use this for their "If the feature exists" tier.

### If the feature exists

6. **Single points of failure.** Components whose failure takes the whole app down with no fallback (one database with no replica, one external API with no timeout). Only report when the project claims high availability or has real load.
7. **Module boundaries.** Cross-module coupling: module A importing module B's internals, import cycles.

### Later

8. **Riskiest areas.** 3 to 5 files that change most often (`git log --format= --name-only | sort | uniq -c | sort -rn | head`) or are longest and hold money or personal-data logic.

## Patterns to look for

- Routes: `routes/*.php`, `app/Config/Routes.php`, `*.controller.ts`, `src/pages/`, `lib/` with `MaterialApp`.
- Outbound HTTP: `curl_`, `file_get_contents('http`, `Http::`, `axios`, `fetch(`, `HttpService`, `http.get(`, `Dio`.
- Data connections: `new PDO`, `mysqli_connect`, `DB_`, `DATABASE_URL`, `createConnection`, `PrismaClient`, `Redis`.
- Jobs and cron: `queue`, `cron`, `@Cron`, `schedule`, `Bull`.
- Referenced files that do not exist (a redirect to `login.php` with no `login.php`).

## Output format

Besides findings, this module's report contains (translate labels for Indonesian reports):

```
Component map
- <component>: <path> (<technology>)

Data flows
1. <flow name>: <file> > <file> > <table/service>

External integrations
- <service>: <path:line>, timeout: yes/no, on failure: <behavior>

Risky features: upload yes/no, public API yes/no, admin yes/no, URL fetch yes/no, payment yes/no, self-host yes/no
```

Findings (integration without timeout, import cycles) use the standard finding format.

## See also

- Timeouts and retries in detail: `code.md`.
- Server backup and monitoring: `infra.md`.
