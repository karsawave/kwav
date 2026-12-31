# 3. kwav as the entry point: gate, guide, video, history, map, and article

**English** · [Bahasa Indonesia](gate-and-guide.id.md)

kwav audits a whole project. Six related jobs live in their own skills: a merge gate ([kvgate](https://github.com/karsawave/kvgate)), user-guide screenshots ([GuShot](https://github.com/karsawave/gushot)), videos ([kvidi](https://github.com/karsawave/kvidi)), finding history ([kvemo](https://github.com/karsawave/kvemo)), a dependency map ([kvmap](https://github.com/karsawave/kvmap)), and articles ([kvarti](https://github.com/karsawave/kvarti)). kwav is the entry point: `/kwav gate`, `/kwav guide`, `/kwav video`, `/kwav history`, `/kwav map`, and `/kwav article` hand the job to a subagent, which works in its own context and returns only the result.

```mermaid
flowchart TD
    K["kwav (entry point)"] -->|"/kwav gate [target]"| G["kvgate skill"] --> GA["kvgate-auditor subagent"]
    K -->|"/kwav guide"| S["gushot skill"] --> SA["gushot-runner subagent"]
    K -->|"/kwav video [request]"| V["kvidi skill"] --> VA["kvidi-runner subagent"]
    K -->|"/kwav history [ID or path]"| M["kvemo skill"] --> MA["kvemo-historian subagent"]
    K -->|"/kwav map [target]"| P["kvmap skill"] --> PA["kvmap-navigator subagent"]
    K -->|"/kwav article [request]"| R["kvarti skill"] --> RA["kvarti-writer subagent"]
    GA -->|verdict and findings| K
    SA -->|capture summary| K
    VA -->|questions and approvals| K
    MA -->|finding history| K
    PA -->|users and tests| K
    RA -->|brief and questions| K
```

Why a subagent: a gate runs tests and reads the whole diff, a capture prints a line per screenshot, a render writes long logs, a history reads every saved report, a map lists every user of a symbol, and an article starts with reading search results. In a subagent that output stays out of your conversation. You get the verdict or the summary.

| | kwav | kvgate | GuShot | kvidi | kvemo | kvmap | kvarti |
|---|---|---|---|---|---|---|---|
| Question it answers | What is weak in this project? | Can this change be merged or deployed? | What does each step of the guide look like? | How do I show this work in a video? | What happened to a finding over time? | What can this change touch? | What can we publish about this? |
| Scope | whole project, or `diff` | working diff, path, branch, `a..b`, commit, `full` | one `gushot.json` | one folder in `videos/` | saved reports in `docs/kwav/` | a symbol, file, `path:line`, or finding ID | one folder in `articles/` |
| Output | report in `docs/kwav/` | verdict: BLOCK, FIX BEFORE MERGE, OK WITH NOTES | PNG files, optional guide skeleton | MP4 files or a production package in `out/` | open, fixed, and returned findings, with dates | users and tests of the target | `article.md` and `meta.json` |
| Subagent | (entry point) | `kvgate-auditor`, read-only, guard hook | `gushot-runner` | `kvidi-runner`, and `kvidi-editor` (read-only) for scripts | `kvemo-historian`, read-only | `kvmap-navigator`, read-only | `kvarti-writer` |

## Install the skills

kwav does not bundle them. Install only the ones you use.

- kvgate: see its README. In Claude Code, `bash install.sh` from a clone installs the skill, the `kvgate-auditor` agent, and the guard hook. Register the hook as its README says.
- GuShot: `/plugin marketplace add karsawave/gushot`, then `/plugin install gushot@gushot`. The plugin includes the `gushot-runner` agent.
- kvidi: `/plugin marketplace add karsawave/kvidi`, then `/plugin install kvidi@kvidi`. The plugin includes the `kvidi-runner` and `kvidi-editor` agents. Its README lists what rendering needs.
- kvemo: `/plugin marketplace add karsawave/kvemo`, then `/plugin install kvemo@kvemo`. The plugin includes the `kvemo-historian` agent.
- kvmap: `/plugin marketplace add karsawave/kvmap`, then `/plugin install kvmap@kvmap`. The plugin includes the `kvmap-navigator` agent. It also needs Graphify: `uv tool install graphifyy`.
- kvarti: `/plugin marketplace add karsawave/kvarti`, then `/plugin install kvarti@kvarti`. The plugin includes the `kvarti-writer` agent. It needs web search for the market and fact checks.

If a skill is missing, the command says where to get it and stops.

## Run a gate

```
/kwav gate            the working diff (uncommitted changes)
/kwav gate full       the whole repo
/kwav gate main..HEAD everything on this branch since main
/kwav gate src/api    one folder
```

`/kwav gerbang` works too. Everything after `gate` goes to kvgate unchanged. kwav shows kvgate's report as is: it does not add findings, change the verdict, or apply `skip` and `accept`. A clean working tree gives OK WITH NOTES with nothing checked, so pass a target when your changes are already committed.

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

## Make a video

```
/kwav video demo of the monthly report     record this app
/kwav video tutorial for sending a report  a step-by-step video for its users
/kwav video Shorts about the login fix     a finished vertical video
/kwav video                                continue one in videos/
```

kvidi stops several times for you: at the script, the audio, and the preview. A demo or tutorial also stops at `demo.yaml`, the list of steps to record, and skips the audio stop when it has no narration. The subagent cannot ask you itself, so kwav shows you the file, asks, and passes your answer on. It never approves for you, and each approval covers one stage only. If the file changed after you saw it, you are asked again.

The files are in `videos/<slug>/`, so you can stop and continue another day. kvidi's instructions and reports are in Indonesian. Generated narration sends the script to Google; kwav tells you before that happens. Nothing is uploaded.

## See the history

```
/kwav history            overview of all saved reports
/kwav history SEC-13     timeline of one finding ID
/kwav history src/api    findings in matching paths
```

`/kwav riwayat` works too. kvemo reads the reports in `docs/kwav/` and shows what is open and since when, what was fixed, what came back, and which acceptances expire within 30 days. It does not audit and changes nothing, so keep the reports: they are its only storage.

## See what a fix can touch

```
/kwav map               the most used code
/kwav map SEC-13        users of the code in a finding
/kwav map src/api       users of a folder, file, or symbol
```

`/kwav peta` works too. kvmap lists the code that uses the target and the tests that reach it, so you know what to check after a fix. Graphify parses the code locally, without an LLM, and nothing is written into the project. Calls through routes or templates can be missing: zero users does not mean unused.

## Write an article

```
/kwav article how we cut the report to 2 seconds   from idea to finished article
/kwav article refresh posts/hosting.md             update an old article
/kwav article check articles/hosting               check before publishing
```

`/kwav artikel` works too. kvarti looks at what already ranks and returns a brief: a recommendation, the angle, and the outline. kwav shows it, asks you, and passes your answer on before the draft is written. The result is in `articles/<slug>/`. Missing material stays a visible placeholder, and nothing is published. The voice and limits of your site go in `.kvarti.json`.

## Agents without subagents

Agents that cannot start a subagent run the skill inline instead. The result is the same, but the output lands in the main conversation. kwav says so in one line.
