# Stack: Astro

## Detection

An `astro.config.mjs`, `astro.config.ts`, or `astro.config.js` file. `astro` in `package.json`.

## Key locations

- Config: `astro.config.*` (`output`, `adapter`, `integrations`)
- Pages: `src/pages/`
- Layouts: `src/layouts/`
- Components: `src/components/`
- Content: `src/content/`, `src/content.config.ts`
- API routes: `src/pages/api/`
- Middleware: `src/middleware.ts`
- Public assets: `public/`

## Typical findings

- `output: 'server'` for a site whose content is static (could be SSG).
- Plain `<img>` for large local images instead of the `Image` component.
- `client:load` for components that do not need immediate interactivity.
- `set:html={data}` with external data (XSS).
- A static title and description in the layout for every page.
- No `@astrojs/sitemap`, or an empty `site` in the config.
- SSR API routes with no input validation or auth.
- Secrets read through `import.meta.env.PUBLIC_*` (exposed to the client).

## Built-in features for permanent fixes

- **Rendering:** `output: 'static'` (default), or `export const prerender = true` per page.
- **Images:** the `Image` and `Picture` components from `astro:assets`.
- **Hydration:** `client:visible`, `client:idle`, `client:media`, or no directive.
- **Security headers:** through the adapter (`vercel.json`, `netlify.toml`, `_headers`) or a reverse proxy. Middleware for SSR.
- **Sitemap:** the `@astrojs/sitemap` integration with `site` set.
- **Env:** `astro:env` with a schema, no `PUBLIC_` prefix for secrets.
- **Content:** content collections with Zod schemas.
- **Private sites:** `X-Robots-Tag` via adapter headers, a `noindex` meta in the base layout.
