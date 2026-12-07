# Stack: Next.js

## Detection

`next` in `package.json` and a `next.config.*` file, or an `app/` or `pages/` folder.

## Key locations

- Config: `next.config.*`
- App Router: `app/` (`page.tsx`, `layout.tsx`, `route.ts`, server actions with `"use server"`)
- Pages Router: `pages/`, API routes in `pages/api/`
- Middleware: `middleware.ts`
- Env: `.env*`, variables with the `NEXT_PUBLIC_` prefix are sent to the browser

## Typical findings

- Secrets in `NEXT_PUBLIC_*` variables (exposed in the client bundle).
- Server actions and `route.ts` handlers with no auth check or input validation. A server action is a public POST endpoint.
- Auth checked only in `middleware.ts` (a matcher gap leaves routes open), not in the action or handler itself.
- `dangerouslySetInnerHTML` with user or CMS data.
- Data fetched in a client component with `useEffect` that could be fetched on the server.
- `fetch` in server components with no caching decision for user-specific data (one user's data cached for another).
- `<img>` for large images instead of `next/image`.
- `"use client"` at the top of large trees that need no interactivity.

## Built-in features for permanent fixes

- **Auth:** check the session inside every server action and route handler (Auth.js `auth()`, or the project's session helper); middleware only as a first layer.
- **Validation:** Zod (or similar) on every server action and route handler input.
- **Secrets:** server-only env variables without `NEXT_PUBLIC_`, the `server-only` package for modules that must never reach the client.
- **Caching:** `cache: "no-store"` or `revalidate` per fetch, `cookies()`/`headers()` for user-specific rendering.
- **Headers:** `headers()` in `next.config.*` for CSP, HSTS, `X-Content-Type-Options`, `frame-ancestors`.
- **Images:** `next/image` with `sizes`, `priority` for the LCP image.
- **Rendering:** server components by default, `"use client"` only on interactive leaves.
- **SEO:** the Metadata API (`generateMetadata`), `app/sitemap.ts`, `app/robots.ts`.
