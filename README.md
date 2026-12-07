# kwav · Karsa Wave Audit

[Bahasa Indonesia](README.id.md)

An Agent Skill that audits software projects: security (OWASP), performance, code quality, tests, database, UI, SEO, infra, SDLC, privacy (Indonesian PDP Law), and documentation. It only writes reports. kwav never changes your code.

Follows the [Agent Skills](https://agentskills.io/specification) format.

## Install

Claude Code (user level):

```bash
git clone https://github.com/karsawave/kwav.git
cp -r kwav/kwav ~/.claude/skills/kwav
```

Project level: copy the `kwav/` folder to `.claude/skills/kwav` in your project.

Claude.ai: download `kwav.skill` from Releases and upload it in Skills settings.

## Usage

```
/kwav                     list commands
/kwav security            audit one module
/kwav security diff       only files changed according to git
/kwav seo private         SEO check for an internal site (anti-indexing)
/kwav all                 every relevant module
/kwav docs generate       generate docs into docs/
```

Modules: `system`, `security`, `performance`, `code`, `test`, `db`, `ui`, `seo`, `infra`, `sdlc`, `privacy`, `docs`, plus `guide` and `all`.

Reports are written in your language (English or Indonesian) and saved to `docs/kwav/<module>-<YYYY-MM-DD>.md`.

## Config

Optional `.kwav.json` at the project root:

```json
{
  "skip": ["seo"],
  "visibility": "public",
  "language": "en",
  "stack": "laravel",
  "ignore": ["vendor/", "node_modules/"],
  "reports": "docs/kwav"
}
```

## Structure

```
kwav/
├── SKILL.md      router, flow, rules
├── modules/      checklist per module
├── stacks/       CI4, Laravel, NestJS, Astro, Flutter, Electron
├── templates/    report format and config examples
└── examples/     test project with EXPECTED.md
```

## Testing

Run `/kwav all` in `kwav/examples/test-project/` and compare with `EXPECTED.md`.

## License

MIT
