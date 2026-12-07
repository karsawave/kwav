# kwav · Karsa Wave Audit

[![check](https://github.com/karsawave/kwav/actions/workflows/check.yml/badge.svg)](https://github.com/karsawave/kwav/actions/workflows/check.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**English** · [Bahasa Indonesia](README.id.md)

kwav is an Agent Skill that audits a software project and writes a report: security (OWASP), performance, code quality, tests, database, UI, SEO, infra, SDLC, privacy (Indonesian PDP Law), and documentation. Every finding points to a file and line, with evidence, impact, a quick mitigation, and a permanent fix. kwav never changes your code.

## Contents

- [What a report looks like](#what-a-report-looks-like)
- [Install](#install)
- [Usage](#usage)
- [Which projects it fits](#which-projects-it-fits)
- [Config](#config)
- [Updating](#updating)
- [Contributing](#contributing)

## What a report looks like

An excerpt from `/kwav all` on the [test project](skills/kwav/examples/test-project/) (full report: [sample-report.md](skills/kwav/examples/test-project/sample-report.md)):

```
kwav · Karsa Wave Audit · all · test-project
kwav version: 1.1.0 · Date: 2026-12-07 · Mode: full

Summary: 🔴 3 · 🟠 3 · 🟡 9 · 🔵 2

🔴 [CRITICAL] SEC-2 SQL injection in order search
Module: security, db
Location: orders.php:13
Evidence:
    $q = $_GET['q'] ?? '';
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
    $orders = db()->query($sql)->fetchAll(PDO::FETCH_ASSOC);
Impact: Any logged-in user can read or change any table through `q`, including other users' orders and the users table.
Quick mitigation: Reject `q` values that are not in a fixed list of status values.
Permanent fix: Use a prepared statement: `prepare("... AND status LIKE ?")` and `execute([$userId, '%' . $q . '%'])`.
```

## Install

### Claude Code (plugin)

```
/plugin marketplace add karsawave/kwav
/plugin install kwav@kwav
```

### Other agents

Copy the `skills/kwav` folder into the folder your agent reads:

```bash
git clone https://github.com/karsawave/kwav.git
mkdir -p ~/.agents/skills
cp -r kwav/skills/kwav ~/.agents/skills/
```

| Agent | Personal folder | Project folder |
|---|---|---|
| Claude Code (without plugin) | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| GitHub Copilot (VS Code) | `~/.agents/skills/`, `~/.copilot/skills/` | `.agents/skills/`, `.github/skills/` |
| Cursor | `~/.agents/skills/`, `~/.cursor/skills/` | `.agents/skills/`, `.cursor/skills/` |
| Gemini CLI | `~/.agents/skills/`, `~/.gemini/skills/` | `.agents/skills/`, `.gemini/skills/` |

Gemini CLI can install straight from GitHub: `gemini skills install https://github.com/karsawave/kwav.git --path skills/kwav`.

### Claude.ai

Download `kwav.skill` from [Releases](https://github.com/karsawave/kwav/releases) and upload it in Settings, Skills.

## Usage

```
/kwav                     list commands
/kwav all                 every relevant module, one report
/kwav security            one module
/kwav security diff       only files changed according to git
/kwav seo private         SEO for an internal site (keep it out of search)
/kwav docs generate       write README, architecture, API, ERD, runbook into docs/
/kwav gate main           merge gate with a verdict, via kvgate
```

Modules: `system`, `security`, `performance`, `code`, `test`, `db`, `ui`, `seo`, `infra`, `sdlc`, `privacy`, `docs`, plus `guide`, `gate`, and `all`.

`/kwav gate` hands off to [kvgate](https://github.com/karsawave/kvgate) (install it separately). Use kwav for periodic audits of the whole project, and kvgate before a merge or deploy: it checks the diff, runs tests and linters safely, and answers BLOCK, FIX BEFORE MERGE, or OK WITH NOTES.

Plain requests work too: "audit the security of this project", "check this PR's changes for performance problems".

Reports are written in your language (English or Indonesian) and saved to `docs/kwav/<module>-<YYYY-MM-DD>.md`.

## Which projects it fits

kwav reads source code and config files. It does not scan a running server.

| Project | What to expect |
|---|---|
| CodeIgniter 4, Laravel, NestJS, Express, Next.js, Astro, Django, Go, Flutter, Electron | fixes use the framework's own features |
| Other languages and frameworks | full audit, fixes marked "concept, verify for your framework" |
| Server state (firewall, SSH, backups, HTTPS) | checked only if config is in the repo, otherwise listed under "Not checked" |
| Performance | finds causes in code; real numbers need your measurements (kwav gives the commands) |

## Config

Optional `.kwav.json` at the project root:

```json
{
  "skip": ["seo"],
  "visibility": "public",
  "language": "en",
  "stack": "laravel",
  "ignore": ["vendor/", "node_modules/"],
  "reports": "docs/kwav",
  "accept": [
    { "id": "SEC-27", "path": "config/dev.php", "reason": "dev-only config", "until": "2027-06-30" }
  ]
}
```

Every finding has an ID from its checklist item (`SEC-13`, `DB-3`). On the next run kwav compares with the previous report and marks findings `[new]` or `[open]`, and lists what was fixed. `accept` keeps a decided risk out of the count; `reason` is required, and after `until` the finding is reported again.

## Updating

The version in use is `version` in `skills/kwav/SKILL.md`; compare it with [Releases](https://github.com/karsawave/kwav/releases).

- Plugin: `/plugin marketplace update kwav`, then update kwav from `/plugin` and start a new session.
- Copied folder: `git pull` in your clone and copy `skills/kwav` over the old folder.

## Contributing

```
skills/kwav/          the skill: SKILL.md, modules, stacks, templates, test project
.claude-plugin/       Claude Code plugin manifests
.github/workflows/    checks on every push, release on every v* tag
test/                 check_report.py: compares a report with EXPECTED.md
```

To test a change:

1. Copy `skills/kwav/examples/test-project/*.php` to an empty folder and run `/kwav all` there.
2. Run `python test/check_report.py <that folder>/docs/kwav/all-<date>.md`. Every required finding must print `OK`.
3. Read the rest of the report for false findings (see "False findings" in `EXPECTED.md`).
4. If the report format changed, replace `sample-report.md` with the new report; CI checks it.

Conventions: everything in the skill is written in English, and every new command or config key gets an Indonesian alias. Keep `version` in `SKILL.md` and `.claude-plugin/plugin.json` in sync, and add a `CHANGELOG.md` entry; a `v*` tag publishes the release. Report a false finding or wrong severity with the [issue form](https://github.com/karsawave/kwav/issues/new/choose).

## License

[MIT](LICENSE)
