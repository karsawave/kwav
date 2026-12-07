# Module: seo

## Goal

Technical SEO, structured data, and basic GEO (Generative Engine Optimization).

## Relevance

Web projects only. Skip for APIs, mobile apps, desktop, CLI, and apps fully behind login (the login wall already prevents indexing). Give the skip reason in one line.

## Visibility

Decide the mode first, because the goals are opposite:

- **public**: the site wants to be found (company profile, blog, landing page, online store, product docs). Run the **Public mode** checklist.
- **private**: an internal site or one that must not be publicly known, but whose pages open without login (staging, intranet, internal docs, internal dashboards, deploy previews). Run only the **Private mode** checklist. Never suggest a sitemap, structured data, or GEO.

How to decide:

1. A forced argument: `/kwav seo public|private`, `/kwav all public|private` (aliases `publik`/`privat`).
2. `visibility` in `.kwav.json` (alias `visibilitas`; values `public`/`private`, aliases `publik`/`privat`).
3. Evidence in code: global `noindex`, intentional `Disallow: /`, `staging.`/`internal.`/`dev.` domains, basic auth, or a README calling it internal: private. A `sitemap.xml`, JSON-LD, blog/article content: public.
4. If evidence is mixed or absent, **ask the user**. Do not guess.

Mixed sites (public part plus an internal area with no login): public mode for the public part, items P1 to P4 for the internal area.

State the mode and its source at the top of the report, for example: "seo private mode (.kwav.json)".

## Tiers

Public mode:

- **Required:** 1 to 6.
- **If the feature exists:** 7 (multilingual), 10 (article/product content), 11 to 13.
- **Later:** 14, 15.

Private mode:

- **Required:** P1 to P4.
- **If the feature exists:** P5 to P7.

An index leak of a private site holding internal or user data = 🟠, raised to 🔴 if the page holds personal data or credentials (merge with `privacy.md` / `security.md`).

## Private mode checklist

P1. **`noindex` in place.** `X-Robots-Tag: noindex, nofollow` server header, or `<meta name="robots" content="noindex, nofollow">` in the global layout. The header is stronger because it also covers PDFs and other files.
P2. **`robots.txt` is not the only protection.** `Disallow: /` stops crawling, not indexing; URLs can still appear through outside links. Must be combined with P1 or P3. Note: with `Disallow: /`, crawlers cannot read `noindex`, so to remove already-indexed URLs use `noindex` first.
P3. **Access is restricted**, not just hidden: login, basic auth, VPN, or IP allowlist. A private site relying only on "nobody knows the URL" = finding.
P4. **No public traces**: no `sitemap.xml`, no `Organization`/`Article` JSON-LD, no `llms.txt`, no links from the public site, no canonical pointing to a public domain with duplicate content.
P5. **AI crawlers blocked** (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `CCBot`) in `robots.txt`, as an extra layer after P1 and P3.
P6. **Staging/previews do not leak**: non-production environments set P1 automatically (check per-env config, Vercel/Netlify preview deploys, staging subdomains).
P7. **Open Graph/link previews** do not leak content when the URL is shared in chat (generic title and description for sensitive pages).

## Public mode checklist

### Technical SEO

1. **Title and meta description** unique per page. Look for layouts with one static title for every page.
2. **Headings.** One `h1` per page, no big jumps in heading order.
3. **Canonical** on pages with URL variants (filters, pagination, query strings).
4. **`sitemap.xml`** exists and is referenced in `robots.txt`.
5. **`robots.txt`** does not block important pages. Look for a `Disallow: /` carried over from staging.
6. **404 page** returns status 404, not 200.
7. **hreflang** for multilingual sites.
8. **Image alt** in content. (Merge with `ui.md` item 7 if already reported.)
9. **Clean URLs**: lowercase, hyphens, no random IDs where possible.

### Structured data

10. **JSON-LD** matching the page type: `Article`, `Organization`, `BreadcrumbList`, `Product`. Check basic structure (required fields filled).

### GEO

11. **Clear answer structure.** Content pages answer the question in the first paragraph, headings are topics or questions.
12. **Author and date** visible on articles.
13. **AI crawlers not blocked by accident.** Check `robots.txt` for `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`. If blocked, ask whether it is intentional.
14. **FAQ** with `FAQPage` markup for pages that really are Q&A.
15. **`llms.txt`** at the site root.

## See also

- Core Web Vitals (LCP, CLS, INP): `performance.md`.
- Alt and `lang`: `ui.md`.
