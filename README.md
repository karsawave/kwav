# kwav

[![check](https://github.com/karsawave/kwav/actions/workflows/check.yml/badge.svg)](https://github.com/karsawave/kwav/actions/workflows/check.yml)
[![release](https://img.shields.io/github/v/release/karsawave/kwav)](https://github.com/karsawave/kwav/releases)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**English** · [Bahasa Indonesia](README.id.md)

kwav (Karsa Wave Audit) is an Agent Skill that audits a software project and writes a report: security (OWASP), performance, code quality, tests, database, UI, SEO, infra, SDLC, privacy (Indonesian PDP Law), and documentation. Every finding points to a file and line, with evidence, impact, a quick mitigation, and a permanent fix. kwav never changes your code.

## Contents

- [What a report looks like](#what-a-report-looks-like)
- [Install](#install)
- [Usage](#usage)
- [kwav and its sibling skills](#kwav-and-its-sibling-skills)
- [Documentation](#documentation)
- [Which projects it fits](#which-projects-it-fits)
- [Config](#config)
- [Updating](#updating)
- [Contributing](#contributing)

## What a report looks like

An excerpt from `/kwav all` on the [test project](skills/kwav/examples/test-project/) (full report: [sample-report.md](skills/kwav/examples/test-project/sample-report.md)):

```
kwav · Karsa Wave Audit · all · test-project
kwav version: 1.6.3 · Date: 2026-12-31 · Mode: full

Summary: 🔴 3 · 🟠 3 · 🟡 8 · 🔵 5

🔴 [CRITICAL] SEC-2 SQL injection through the order search
Module: security
Location: orders.php:13
Evidence:
    $q = $_GET['q'] ?? '';
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
    $orders = db()->query($sql)->fetchAll(PDO::FETCH_ASSOC);
Impact: Any logged-in user can break out of the string in `q` and read other users' orders, or other tables with `UNION`.
Quick mitigation: Accept only known status values in `q` and reject everything else.
Permanent fix: Use `db()->prepare()` with placeholders for `user_id` and the `LIKE` value, and pass `'%' . $q . '%'` to `execute()` (concept, verify for your framework).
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
/kwav video app demo      video from this project, via kvidi
/kwav history             findings over time, via kvemo
/kwav map SEC-13          what a fix can touch, via kvmap
/kwav article our launch  article with SEO/GEO metadata, via kvarti
```

Modules: `system`, `security`, `performance`, `code`, `test`, `db`, `ui`, `seo`, `infra`, `sdlc`, `privacy`, `docs`, plus `guide`, `gate`, `video`, `history`, `map`, `article`, and `all`.

Plain requests work too: "audit the security of this project", "check this PR's changes for performance problems".

Reports are written in your language (English or Indonesian) and saved to `docs/kwav/<module>-<YYYY-MM-DD>.md`.

## kwav and its sibling skills

kwav itself only audits. It is also the entry point to six related skills, and each of them works without kwav too. `/kwav gate`, `/kwav guide`, `/kwav video`, `/kwav history`, `/kwav map`, and `/kwav article` hand the job to a subagent that works in its own context and returns only the result, so test runs, browser output, and render logs stay out of your conversation.

| Command | Skill | Subagent | Returns |
|---|---|---|---|
| `/kwav gate [target]` | [kvgate](https://github.com/karsawave/kvgate) | `kvgate-auditor` | BLOCK, FIX BEFORE MERGE, or OK WITH NOTES, with findings |
| `/kwav guide` | [GuShot](https://github.com/karsawave/gushot) | `gushot-runner` | capture summary: OK and failed shots, files written |
| `/kwav video [request]` | [kvidi](https://github.com/karsawave/kvidi) | `kvidi-runner` | status, files to review, questions. kwav asks you for each approval |
| `/kwav history [ID or path]` | [kvemo](https://github.com/karsawave/kvemo) | `kvemo-historian` | findings that are open, fixed, or back again, with dates |
| `/kwav map [target]` | [kvmap](https://github.com/karsawave/kvmap) | `kvmap-navigator` | code that uses a symbol, file, or finding, and the tests that reach it |
| `/kwav article [request]` | [kvarti](https://github.com/karsawave/kvarti) | `kvarti-writer` | status, brief, questions, files. kwav asks you before the draft is written |

Use kwav for periodic audits of the whole project, kvgate before a merge or deploy, GuShot for user-guide screenshots, kvidi for videos, kvemo to follow findings across audits, kvmap to see what a fix can touch, and kvarti for articles. Install each sibling from its own repo. Details: [tutorial 3](docs/orchestration/gate-and-guide.md).

## Documentation

Tutorials in [docs/](docs/README.md):

1. [Your first audit](docs/getting-started/first-audit.md)
2. [Config, accepted risks, and the next run](docs/config/config-and-accept.md)
3. [kwav as the entry point: gate, guide, video, history, map, and article](docs/orchestration/gate-and-guide.md)

Changes per version: [CHANGELOG.md](CHANGELOG.md).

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

Every finding has an ID from its checklist item (`SEC-13`, `DB-3`). On the next run kwav compares with the previous reports and marks findings `[new]` or `[open]`, and lists what was fixed. `accept` keeps a decided risk out of the count; `reason` is required, and after `until` the finding is reported again.

## Updating

The version in use is `version` in `skills/kwav/SKILL.md`; compare it with [Releases](https://github.com/karsawave/kwav/releases).

- Plugin: `/plugin marketplace update kwav`, then update kwav from `/plugin` and start a new session.
- Copied folder: `git pull` in your clone and copy `skills/kwav` over the old folder.

## Contributing

```
skills/kwav/          the skill: SKILL.md, modules, stacks, templates, test project
docs/                 tutorials, English and Indonesian
.claude-plugin/       Claude Code plugin manifests
.github/workflows/    checks on every push, release on every v* tag
test/                 check_report.py: compares a report with EXPECTED.md
```

To test a change:

1. Copy `skills/kwav/examples/test-project/*.php` to an empty folder and run `/kwav all` there.
2. Run `python test/check_report.py <that folder>/docs/kwav/all-<date>.md`. Every required finding must print `OK`.
3. Read the rest of the report for false findings (see "False findings" in `EXPECTED.md`).
4. If the report format changed, replace `sample-report.md` with the new report; CI checks it.

Conventions: everything in the skill is written in English, and every new command or config key gets an Indonesian alias. Keep `version` in `SKILL.md` and `.claude-plugin/plugin.json` in sync, and add an entry to [CHANGELOG.md](CHANGELOG.md); a `v*` tag publishes the release. Report a false finding or wrong severity with the [issue form](https://github.com/karsawave/kwav/issues/new/choose).

## License

[MIT](LICENSE)
