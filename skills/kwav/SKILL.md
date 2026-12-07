---
name: kwav
description: Use when the user types /kwav or asks to audit a project's security, performance, code quality, tests, database, UI, SEO, infra, SDLC, privacy, or docs (also in Indonesian).
license: MIT
metadata:
  version: "1.0.0"
  author: karsawave
  repository: https://github.com/karsawave/kwav
---

# kwav · Karsa Wave Audit

Version 1.0.0. A project audit skill that only produces reports. kwav never changes code.

## Language

- Report language follows the user's language: English by default, Indonesian if the user writes in Indonesian.
- `language` in `.kwav.json` (`"en"` or `"id"`) locks it.
- Technical terms stay in English in both languages (N+1, IDOR, CSRF, SSR).
- Report labels for each language are in [templates/report.md](templates/report.md).

## Router

Read the arguments after `/kwav`. Normalize Indonesian aliases first, then route.

| Alias (Indonesian) | Official |
|---|---|
| `sistem` | `system` |
| `performa` | `performance` |
| `kode` | `code` |
| `privasi` | `privacy` |
| `buat` (after `docs`) | `generate` |
| `publik` / `privat` | `public` / `private` |

| Command | Action |
|---|---|
| `/kwav` (no argument) | Show the "Help" block below, then stop |
| `/kwav system` | Load [modules/system.md](modules/system.md) |
| `/kwav security` | Load [modules/security.md](modules/security.md) |
| `/kwav performance` | Load [modules/performance.md](modules/performance.md) |
| `/kwav code` | Load [modules/code.md](modules/code.md) |
| `/kwav test` | Load [modules/test.md](modules/test.md) |
| `/kwav db` | Load [modules/db.md](modules/db.md) |
| `/kwav ui` | Load [modules/ui.md](modules/ui.md) |
| `/kwav seo` | Load [modules/seo.md](modules/seo.md) |
| `/kwav seo public` / `/kwav seo private` | Load [modules/seo.md](modules/seo.md) with the visibility mode forced |
| `/kwav infra` | Load [modules/infra.md](modules/infra.md) |
| `/kwav sdlc` | Load [modules/sdlc.md](modules/sdlc.md) |
| `/kwav privacy` | Load [modules/privacy.md](modules/privacy.md) |
| `/kwav docs` | Load [modules/docs.md](modules/docs.md), audit mode |
| `/kwav docs generate` | Load [modules/docs.md](modules/docs.md), generate mode |
| `/kwav guide` | See "Guide delegation" |
| `/kwav all` | See "All mode" |

Modifiers:
- `diff` works with any audit module. Not valid with `docs generate` or `guide`.
- `public`/`private` only apply to `seo` and `all`, and can be combined with `diff` (example: `/kwav seo private diff`).

Unknown argument or invalid modifier: show the "Help" block and stop. Do not guess.

### Help

Show exactly this, in the report language (translate the descriptions for Indonesian, keep the commands):

```
kwav · Karsa Wave Audit · version 1.0.0

/kwav system          Architecture map, data flow, integrations, single points of failure
/kwav security        OWASP-based security audit
/kwav performance     Performance audit
/kwav code            Reliability, Clean Architecture, SOLID
/kwav test            Unit/integration test quality
/kwav db              Schema, indexes, queries, migrations, transactions, backup
/kwav ui              State, forms, basic accessibility, responsive, copywriting
/kwav seo             SEO/GEO for public sites, anti-indexing for private sites
/kwav infra           Docker, compose, reverse proxy, server, backup
/kwav sdlc            README, setup, branching, CI/CD, versioning, rollback
/kwav privacy         Indonesian PDP Law (UU PDP) compliance
/kwav docs            Documentation audit
/kwav docs generate   Generate technical docs into docs/
/kwav guide           Illustrated user guide via the GuShot skill
/kwav all             All relevant modules, starting with system

Add "diff" to audit changed files only. Example: /kwav security diff
Mark a site public/private for seo: /kwav seo private, /kwav all private,
or "visibility" in .kwav.json
Indonesian aliases work too: sistem, performa, kode, privasi, docs buat.
```

## Diff mode

1. Check for a git repo with `git rev-parse --is-inside-work-tree`. If it is not a git repo, say "Diff mode needs a git repo. This project is not one." and stop.
2. Find the main branch: `main`, else `master`, else ask the user.
3. Collect files: `git diff --name-only <main>...HEAD`, `git diff --name-only`, `git diff --name-only --cached`, and `git ls-files --others --exclude-standard`. Merge and dedupe.
4. Audit only those files. Other files may be read for context, but findings are reported only in changed files.
5. If the list is empty, say "No changed files." and stop.

## Audit flow

1. **Config.** Read `.kwav.json` at the project root if present. Fields:
   - `skip`: modules to skip
   - `stack`: force a stack
   - `ignore`: folders to ignore. Default `vendor/`, `node_modules/`, `dist/`, `build/`, `.git/`
   - `reports` (alias `laporan`): report folder. Default `docs/kwav`
   - `visibility` (alias `visibilitas`): `public`/`private` (aliases `publik`/`privat`), used by seo
   - `language` (alias `bahasa`): `en`/`id`

   Unknown field: one-line warning, then continue. Example in [templates/kwav.json.example](templates/kwav.json.example).
2. **Detect context.** Language, framework, app type (web, API, mobile, desktop, CLI), and risky features: upload, public API, admin panel, fetching user-supplied URLs, payment/webhook, self-hosting.
3. **Load stack.** Match marker files against `stacks/`:
   - [stacks/ci4.md](stacks/ci4.md): `spark` and `app/Config/App.php`
   - [stacks/laravel.md](stacks/laravel.md): `artisan` and `laravel/framework` in `composer.json`
   - [stacks/nestjs.md](stacks/nestjs.md): `@nestjs/core` in `package.json`
   - [stacks/astro.md](stacks/astro.md): `astro.config.*`
   - [stacks/flutter.md](stacks/flutter.md): `pubspec.yaml` with a `flutter` dependency
   - [stacks/electron.md](stacks/electron.md): `electron` in `package.json`

   Load only matches. With no match, use general principles and label every permanent fix "concept, verify for your framework".
4. **Relevance.** Skip irrelevant modules with a one-line reason. Example: "seo skipped: project is an API with no public pages."
5. **Scope.** Use the tiers in each module file: Required is always checked, "If the feature exists" only when the feature is detected, "Later" is checked last and capped at 🟡 unless there is evidence of large impact.
6. **Audit.** Read the module file to the end, not just the tier section. Check every in-scope checklist item against every relevant code file. Every finding needs a `path:line` location and code evidence. Read the code; do not infer from file names.
7. **Anti AI slop self-check.** See below.
8. **Report.** Write plain Markdown with no HTML escaping (write `>`, not `&gt;`). Show it, then save to `<reports>/<module>-<YYYY-MM-DD>.md`. If the name exists, add `-2`, `-3`, and so on. For `all`, the module name is `all`. Use the official English module name in the file name.

## All mode

1. Run `system` first. Its output is context for the other modules (components, risky features, riskiest areas).
2. Run every other relevant module not in `skip`: security, performance, code, test, db, ui, seo, infra, sdlc, privacy, docs (audit mode).
3. Merge duplicate findings. If one location hits two modules, write one finding labelled `Module: security, db`.
4. One report with a per-module status table and a cross-module fix order.

## Guide delegation

`/kwav guide` builds an illustrated user guide through the GuShot skill (`guide-screenshots`).

1. Check whether the `guide-screenshots` skill is available.
2. If it is: use `gushot.json` at the project root, else `docs/gushot.json` from `/kwav docs generate`. Hand off to that skill.
3. If there is no `gushot.json` at all, suggest `/kwav docs generate` first and stop.
4. If the skill is not installed, show this (in the report language) and stop:

```
The GuShot skill is not installed.
Install it from https://github.com/karsawave/gushot then run /kwav guide again.
```

Never copy GuShot code into kwav.

## Fixed rules

- Reports only. Never change code, config, or tests.
- Files kwav may write: reports in the `reports` folder, and `/kwav docs generate` output in `docs/`.
- `/kwav docs generate` never overwrites. On a name clash, write with the suffix `.kwav-new.md`.
- Never send code to external services.
- Never run commands that change the system (install, migrate, deploy, builds that write files). Read-only commands are fine: `git diff`, `git log`, `composer audit`, `npm audit` (if dependencies are already installed).
- If context is ambiguous, ask the user first.
- Anything that cannot be confirmed goes under "Not checked" with a reason.

## Report format

Follow [templates/report.md](templates/report.md) exactly. Severity markers:

- 🔴 Critical: directly exploitable, data leak, loss of money or data
- 🟠 High: real risk under certain conditions, or large user impact
- 🟡 Medium: weakness to fix, not urgent
- 🔵 Low: small fix or good practice
- ✅ Passed, no findings
- ⚪ Not checked

Order findings Critical to Low. Evidence is at most 5 lines of code. Permanent fixes use the stack's built-in features.

## Anti AI slop

Applies to all kwav output: reports, `docs generate` documents, and messages to the user.

Content:
- Every finding has file and line evidence. No evidence, no finding.
- No generic findings that would apply to any project.
- If clean, write ✅ and move on. Never invent findings.
- Honest severity, never inflated.
- If unsure, put it under "Not checked".

Style:
- No preamble or sign-off filler.
- Avoid cliches. English: comprehensive, robust, seamless, crucial, leverage, delve, "it's worth noting", "let's dive in", "in today's digital age", "not just X but Y". Indonesian: komprehensif, robust, seamless, krusial, "penting untuk dicatat", "mari kita", "di era digital", "tidak hanya", "lebih dari sekadar".
- Avoid "not X, but Y" framing, rhythmic triplets, rhetorical questions, and closing lines that restate the summary.
- One finding, one problem. Short sentences.
- Emoji only as severity markers.
- Bold only for severity labels and finding titles.
- Indonesian output: casual but tidy Indonesian.

Typography:
- No em dash (U+2014) or en dash (U+2013). Use a period, comma, colon, or parentheses.
- No ellipsis character (U+2026). Write three periods if needed.
- Straight quotes only.
- No exclamation marks.

### Self-check before output

1. Every finding has a `path:line` location and evidence.
2. No duplicate findings.
3. No cliches from the lists above.
4. Scan for em dashes, en dashes, ellipses, and curly quotes. Replace them all.
5. Severity counts in the summary match the body.

Fix before showing.
