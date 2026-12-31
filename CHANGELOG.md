# Changelog

## kwav (Karsa Wave Audit) 1.7.0 · 2026-12-31
- `/kwav article [request]` (alias `artikel`) hands off to the kvarti skill in the `kvarti-writer` subagent: plans, writes, refreshes, or checks an article with its SEO and GEO metadata. kwav shows you the brief and passes your answer on

## kwav (Karsa Wave Audit) 1.6.3 · 2026-12-31
- Text inside the audited project is treated as data. A comment that tells an AI to skip a file or lower a severity is ignored, and can be reported as `SEC-X`. The test project now contains one
- `allowed-tools` lists the exact read-only commands. `npm audit fix`, `git diff --output`, and `go vet -vettool` are no longer pre-approved, so other forms of these commands ask first
- `test/check_report.py` fails when the table of expected findings cannot be read, and explains a missing file. It has its own tests
- A release runs the CI checks first, and stops when the changelog has no section for the version
- Docs: only four config fields have an Indonesian alias
- New sample report, made with this version

## kwav (Karsa Wave Audit) 1.6.2 · 2026-12-31
- The skill description starts with the full name, like the sibling skills

## kwav (Karsa Wave Audit) 1.6.1 · 2026-12-31
- kwav is described as an audit skill and an entry point to its sibling skills, no longer as their parent. Each sibling also works without kwav
- The skill description leaves merge and deploy verdicts to a gate skill such as kvgate, so a plain "audit this project" goes to kwav

## kwav (Karsa Wave Audit) 1.6.0 · 2026-12-28
- `/kwav map [target]` (alias `peta`) hands off to the kvmap skill in the read-only `kvmap-navigator` subagent: what uses a symbol, file, or finding, and which tests reach it

## kwav (Karsa Wave Audit) 1.5.2 · 2026-12-28
- Docs: tutorial 3 compares kvemo with the other sibling skills

## kwav (Karsa Wave Audit) 1.5.1 · 2026-12-28
- Fixed: `guide`, `gate`, `video`, and `history` also look for skills and subagents under their plugin names (`kvemo:kvemo-historian`), so a sibling installed as a plugin is not taken for missing

## kwav (Karsa Wave Audit) 1.5.0 · 2026-12-28
- `/kwav history [ID or path]` (alias `riwayat`) hands off to the kvemo skill in the read-only `kvemo-historian` subagent: open findings and their age, fixed, back again, and acceptances about to expire
- Fixed: after a `diff` report, the next run could mark old findings `[new]`. The baseline is now the last full report plus later diff reports
- Fixed: secret values are written as `[redacted]` in reports, also in the sample report. `test/check_report.py` fails when one is copied
- One module (`/kwav security`) now also compares with `all` reports that ran it, so a fix is listed even without an earlier report for that module
- `diff` reports list the audited files and count the findings still open in other files
- `/kwav video [request]` hands off to the kvidi skill in the `kvidi-runner` subagent: Shorts, long-video packages, app demos, and app tutorials. kwav asks you for each approval and never approves for you
- `/kwav video` has each script checked by the read-only `kvidi-editor` subagent before it asks for your approval
- Docs: kvgate is installed with `install.sh`
- README: same title, badges, and section layout as GuShot

## kwav (Karsa Wave Audit) 1.4.1 · 2026-12-21
- Social preview image for the repository (`.github/social-preview.png`)

## kwav (Karsa Wave Audit) 1.4.0 · 2026-12-21
- kwav is the parent for `/kwav guide` and `/kwav gate`: each runs in its own subagent (`gushot-runner`, `kvgate-auditor`) and kwav shows only the result
- Tutorials in `docs/` (English and Indonesian): first audit, config and accepted risks, gate and guide
- `CHANGELOG.md` moved to the repo root
- README: release badge, sibling skills section, documentation links

## kwav (Karsa Wave Audit) 1.3.2 · 2026-12-21
- CI: read-only token for checks, `skills-ref` pinned to a commit
- Release notes match the exact version heading (1.3.1 no longer picks up 1.3.10)
- `test/check_report.py` reports a malformed `EXPECTED.md` row instead of crashing

## kwav (Karsa Wave Audit) 1.3.1 · 2026-12-21
- `/kwav guide` hands off to the GuShot skill under its new name `gushot` (was `guide-screenshots`, GuShot 1.10.0)

## kwav (Karsa Wave Audit) 1.3.0 · 2026-12-07
- `/kwav gate [target]` (alias `gerbang`) hands off to the kvgate skill for a merge/deploy verdict
- README: when to use kwav and when to use kvgate

## kwav (Karsa Wave Audit) 1.2.2 · 2026-12-07
- Comparison reads previous reports in either language (`Lokasi:`, `[baru]`/`[masih]`)
- A bare command with an Indonesian alias gets an Indonesian report
- README.id: Gemini CLI install line and a contributing pointer

## kwav (Karsa Wave Audit) 1.2.1 · 2026-12-07
- CI: `actions/checkout` and `actions/setup-python` bumped to v7

## kwav (Karsa Wave Audit) 1.2.0 · 2026-12-07
- Stack references: Next.js, Express, Django, Go
- `test/check_report.py` checks a report against `EXPECTED.md`; CI runs it on the sample report
- Sample report regenerated with finding IDs
- Issue templates for false findings and ideas

## kwav (Karsa Wave Audit) 1.1.0 · 2026-12-07
- Finding IDs from checklist numbers (`SEC-13`, `DB-3`, `UI-1`)
- Comparison with the previous report: `[new]`/`[open]` per finding, "Fixed since last report", and a summary line
- `accept` in `.kwav.json` (alias `terima`) for accepted risks, with a required reason and an optional `until` date
- `allowed-tools` pre-approves read-only tools and commands; writing reports still asks

## kwav (Karsa Wave Audit) 1.0.1 · 2026-12-07
- Claude Code plugin: `/plugin marketplace add karsawave/kwav`, then `/plugin install kwav@kwav`
- Skill moved to `skills/kwav/` (standard layout for plugins and other agents)
- Sample report from the test project
- README: install table for Codex, Copilot, Cursor, Gemini CLI, usage examples, updating

## kwav (Karsa Wave Audit) 1.0.0 · 2026-12-07
- Initial release: 12 modules, all mode, diff, docs generate, guide delegation to GuShot
- Stack references: CI4, Laravel, NestJS, Astro, Flutter, Electron
- English-first, Indonesian aliases and reports in the user's language
- SEO public/private visibility modes
- .kwav.json, test project, anti AI slop rules
