# AGENTS.md

This repo is one Agent Skill: `skills/kwav/` (see its `SKILL.md`). To audit a project, follow that skill. kwav only writes reports; it never changes the audited code.

Working on the skill itself:

- Router, flow, finding IDs, and output rules: `skills/kwav/SKILL.md` (keep it under 500 lines). Checklists: `skills/kwav/modules/`. Framework notes: `skills/kwav/stacks/`. Report format: `skills/kwav/templates/report.md`.
- Everything in the skill is English. Every new command or config key gets an Indonesian alias in the Router table and the alias table in `README.id.md`.
- kwav is the parent for `guide` (GuShot, subagent `gushot-runner`), `gate` (kvgate, subagent `kvgate-auditor`), `video` (kvidi, subagent `kvidi-runner`), `history` (kvemo, subagent `kvemo-historian`), and `map` (kvmap, subagent `kvmap-navigator`). kvemo parses saved reports and kvmap reads their `Location:` lines, so a change to `templates/report.md` or a module prefix also needs a change there. Never copy their code into kwav.
- Test a change on the test project: copy `skills/kwav/examples/test-project/*.php` to an empty folder, run `/kwav all`, then `python test/check_report.py <folder>/docs/kwav/all-<date>.md` (exit 0 = every required finding found). If the report format changed, replace `sample-report.md`; CI checks it.
- No em dash, en dash, ellipsis character, or curly quotes anywhere (CI fails on them). No filler words; see "Anti AI slop" in `SKILL.md`.
- Add user-visible changes under `## Unreleased` in `CHANGELOG.md`. Docs come in pairs: `name.md` (English) and `name.id.md` (Indonesian).
