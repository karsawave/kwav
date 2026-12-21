# 3. kwav as the parent: gate and guide

**English** · [Bahasa Indonesia](gate-and-guide.id.md)

kwav audits a whole project. Two related jobs live in their own skills: a merge gate ([kvgate](https://github.com/karsawave/kvgate)) and user-guide screenshots ([GuShot](https://github.com/karsawave/gushot)). kwav is the parent: `/kwav gate` and `/kwav guide` hand the job to a subagent, which works in its own context and returns only the result.

```mermaid
flowchart TD
    K["kwav (parent)"] -->|"/kwav gate [target]"| G["kvgate skill"] --> GA["kvgate-auditor subagent"]
    K -->|"/kwav guide"| S["gushot skill"] --> SA["gushot-runner subagent"]
    GA -->|verdict and findings| K
    SA -->|capture summary| K
```

Why a subagent: a gate runs tests and reads the whole diff, and a capture prints a line per screenshot. In a subagent that output stays out of your conversation. You get the verdict or the summary.

| | kwav | kvgate | GuShot |
|---|---|---|---|
| Question it answers | What is weak in this project? | Can this change be merged or deployed? | What does each step of the guide look like? |
| Scope | whole project, or `diff` | working diff, path, branch, `a..b`, commit, `full` | one `gushot.json` |
| Output | report in `docs/kwav/` | verdict: BLOCK, FIX BEFORE MERGE, OK WITH NOTES | PNG files, optional guide skeleton |
| Subagent | (parent) | `kvgate-auditor`, read-only, guard hook | `gushot-runner` |

## Install the two skills

kwav does not bundle them. Install each one from its repo:

- kvgate: see its README. In Claude Code, `bash install-global.sh` from a clone installs the skill, the `kvgate-auditor` agent, and the guard hook. Register the hook as its README says.
- GuShot: `/plugin marketplace add karsawave/gushot`, then `/plugin install gushot@gushot`. The plugin includes the `gushot-runner` agent.

If a skill is missing, the command says where to get it and stops.

## Run a gate

```
/kwav gate            the working diff (uncommitted changes)
/kwav gate full       the whole repo
/kwav gate main..HEAD everything on this branch since main
/kwav gate src/api    one folder
```

Everything after `gate` goes to kvgate unchanged. kwav shows kvgate's report as is: it does not add findings, change the verdict, or apply `skip` and `accept`. An empty working tree gives OK WITH NOTES with nothing checked, so pass a target when your changes are already committed.

## Make a guide

`/kwav guide` needs a `gushot.json`. Write one by hand ([GuShot tutorial](https://github.com/karsawave/gushot/blob/main/docs/getting-started/first-screenshots.md)), or let kwav draft it:

```
/kwav docs generate   writes docs/, including docs/gushot.json
/kwav guide           captures with gushot-runner
```

kwav looks for `gushot.json` at the project root, then `docs/gushot.json`. The subagent returns a summary like:

```
Config: docs/gushot.json
Result: 4 OK, 0 failed
Failed: none
Changed: 2 images (new or changed): 01_login, 03_new_order
Files written: docs/screenshots
Next step: none
```

The app must be running, and passwords come from environment variables (`{{APP_PASSWORD}}` in the config), never from the file.

## Agents without subagents

Agents that cannot start a subagent run the skill inline instead. The result is the same, the output just lands in the main conversation. kwav says so in one line.
