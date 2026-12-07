# Module: performance

## Goal

Find causes of slowness that are measured or clearly visible in code.

## Over-engineering warning

Never recommend Redis, load balancing, multi-region, or a CDN without evidence of load (traffic data, slow logs, measurements). Without evidence, put the item under "Not checked" or leave it out.

## Tiers

- **Required:** 1, 2, 3 (measurement), 18, 19, 20, 22 (API & server), and N+1 via `db.md`.
- **If the feature exists:** web frontend 6 to 17, long lists 11, AI features 9, external APIs 21.
- **Later:** 4, 5, 23, 24, 25 to 28.

## Checklist

### Measure first

Always measure first. If no measurement data is available, put it under "Not checked" and give the user a command to run.

1. **Slow query log** enabled or slow query data available. Commands: `SET GLOBAL slow_query_log = 'ON'; SET GLOBAL long_query_time = 0.5;` (MySQL), `log_min_duration_statement = 500` (PostgreSQL).
2. **PageSpeed/Lighthouse** for public web, target LCP at most 2.5 seconds. Command: `npx lighthouse <url> --only-categories=performance --form-factor=mobile`.
3. **Trace slow requests.** OpenTelemetry, APM, or at least request duration logs.
4. **RUM.** Real user speed data (web-vitals, analytics).
5. **Test on cheap phones and weak signal.** "Slow 4G" and 4x CPU throttling in DevTools.

### Perceived speed

6. **Skeleton loading** for async content.
7. **Optimistic UI must roll back** when the request fails. Optimistic with no rollback = finding.
8. **Unnecessary re-renders.** Global state re-rendering the whole page, new objects/functions in props every render on large lists.
9. **Stream AI responses per token** (if there is an AI feature).
10. **Debounce search** on inputs that call the API per keystroke.
11. **Virtualize long lists** (hundreds of items or more).

### Images

12. **WebP/AVIF formats.**
13. **Sized for display** (`srcset`, `sizes`, the framework's Image component).
14. **Lazy load below the fold** (`loading="lazy"`).
15. **Top (LCP) image is not lazy loaded**, ideally `fetchpriority="high"`.

### JS & static files

16. **Per-page JS splitting, SSR/SSG** for content pages.
17. **Third-party scripts loaded late** (`defer`, `async`, after interaction).
18. **Brotli/gzip compression and browser caching** for static assets (hashed file names, long `Cache-Control: max-age`).

Others (check when there is evidence): self-hosted fonts with limited weights, unused dependencies, bundle size analysis, preload/preconnect for critical assets, CDN for static assets.

### API & server

19. **Prevent duplicate calls.** The same request fired twice (double useEffect, no client cache).
20. **Pagination.** List endpoints with no `LIMIT` or pagination.
21. **Timeouts on external APIs.** Calls with no timeout can hang workers.
22. **Parallel independent requests.** Sequential `await` for requests that do not depend on each other (`Promise.all`, `Future.wait`).
23. **Slow tasks in background jobs** with retry and idempotency (email, PDF generation, AI calls).
24. **HTTP caching** (ETag, Cache-Control) for public resources.

### Large scale (only when proven necessary)

25. Load balancing.
26. Regions close to users.
27. Redis with a clear invalidation strategy.
28. App servers close to the database.

## See also

- N+1, indexes, column selection, heavy queries: `db.md`.
- Skeletons and loading states from the UX side: `ui.md`.
- Core Web Vitals for SEO: `seo.md` points here.
