# AGENTS.md

This repo is one Agent Skill: `skills/kwav/` (see its `SKILL.md`). To audit a project, follow that skill. kwav only writes reports; it never changes the audited code.

Working on the skill itself:

- Router, flow, finding IDs, and output rules: `skills/kwav/SKILL.md` (keep it under 500 lines). Checklists: `skills/kwav/modules/`. Framework notes: `skills/kwav/stacks/`. Report format: `skills/kwav/templates/report.md`.
- Everything in the skill is English. Every new command or config key gets an Indonesian alias in the Router table and the alias table in `README.id.md`.
- kwav is an audit skill and the entry point for `guide` (GuShot, subagent `gushot-runner`), `gate` (kvgate, subagent `kvgate-auditor`), `video` (kvidi, subagent `kvidi-runner`), `history` (kvemo, subagent `kvemo-historian`), `map` (kvmap, subagent `kvmap-navigator`), and `article` (kvarti, subagent `kvarti-writer`). kvemo parses saved reports and kvmap reads their `Location:` lines, so a change to `templates/report.md` or a module prefix also needs a change there. Never copy their code into kwav. Each of them must also work without kwav and when another agent or skill calls it, so never move a step they need into kwav.
- Family standard, the same in all seven repos: `SKILL.md` has `license`, `version`, `author`, and `repository`, its title is `name · Full Name`, and its description starts with `name (Full Name)`, then says when to use it and when not. Each README has "Related skills" (here: "kwav and its sibling skills"), "Contributing", and "License". Each repo has issue forms, a `check` and a `release` workflow, and paired docs. When you change the standard, change all seven.
- Test a change on the test project: copy `skills/kwav/examples/test-project/*.php` to an empty folder, run `/kwav all`, then `python test/check_report.py <folder>/docs/kwav/all-<date>.md` (exit 0 = every required finding found). Run `python test/test_check_report.py` after changing the checker. If the report format changed, replace `sample-report.md`; CI checks it.
- No em dash, en dash, ellipsis character, or curly quotes anywhere (CI fails on them). No filler words; see "Anti AI slop" in `SKILL.md`.
- Add user-visible changes under `## Unreleased` in `CHANGELOG.md`. Docs come in pairs: `name.md` (English) and `name.id.md` (Indonesian).

## Branches

The same in all seven repos of the family. GitHub keeps two branches: `main` is what users install, `development` is where the work happens.

- Commit on `development`. For a large or risky change, start a short branch from `development`, merge it back, and delete it.
- Changes reach `main` only through a pull request from `development`, merged when `check` is green. CI may not run on a plain push to `development`, so run the tests before you push.
- Merge with a merge commit: `gh pr merge --merge`. Squash and rebase create new commits on `main`, and the two branches drift apart. Leave out `--delete-branch`, because `development` stays.
- Right after the merge, bring `development` up to date:

  ```
  git switch development && git pull --ff-only
  git fetch origin && git merge --ff-only origin/main && git push
  ```

- Never force push `main` or `development`. If `--ff-only` fails, stop and look at the commits that differ.
- An agent commits, pushes, and merges only when asked.

## Code style

Write code that a programmer who has never seen this repo can follow.

- English for everything in code: names of files, functions, variables, and tests, plus comments, docstrings, log lines, and commit messages. Text shown to the user, and the content of a skill, may be Indonesian. Keep that text apart from the logic.
- Names say what a thing is or does: `parse_report`, not `proc` or `data2`. Follow the language's convention (PEP 8 for Python, camelCase for JavaScript).
- One function, one job. Return early instead of nesting deeply. Give a number or string with a special meaning a named constant.
- Comments explain why, not what. Delete dead code instead of commenting it out.
- Use the standard library and helpers that already exist before adding a dependency or an abstraction. Pin the dependencies you do add.
- Validate input from users, files, and the network. Error messages say what went wrong and what to do. Never swallow an error silently.
- No secrets in code, logs, or tests. Never build a shell command or SQL query by joining strings with input.
- Logic that can break gets a test. Run the tests before every commit.
- Older code that is still in Indonesian: do not mix languages in one file. Translate the whole file in its own commit, with no change in behavior, before adding to it. Command flags, config keys, file formats, and status words that users or other skills rely on keep their names, unless the old name keeps working as an alias.
