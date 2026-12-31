# kwav docs

**English** · [Bahasa Indonesia](README.id.md)

Tutorials, in the order you will probably need them. They all use the [test project](../skills/kwav/examples/test-project/), a small PHP app with seven known bugs, so you can compare your result with [EXPECTED.md](../skills/kwav/examples/test-project/EXPECTED.md).

| Tutorial | You will learn |
|---|---|
| [1. Your first audit](getting-started/first-audit.md) | install, run `/kwav all`, read a finding, check the report with `check_report.py` |
| [2. Config, accepted risks, and the next run](config/config-and-accept.md) | `.kwav.json`, `diff` mode, finding IDs, `[new]`/`[open]`, fixed findings, `accept` |
| [3. kwav as the entry point: gate, guide, video, history, map, and article](orchestration/gate-and-guide.md) | `/kwav gate` with kvgate, `/kwav guide` with GuShot, `/kwav video` with kvidi, `/kwav history` with kvemo, `/kwav map` with kvmap, and `/kwav article` with kvarti, each in its own subagent |

Every command and config field is in [SKILL.md](../skills/kwav/SKILL.md). The checklists are in [modules/](../skills/kwav/modules/).
