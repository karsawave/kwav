# 1. Your first audit

**English** · [Bahasa Indonesia](first-audit.id.md)

In this tutorial you run kwav on a small PHP app with known bugs, read one finding, and check that the report found every bug. It takes about ten minutes, most of it the agent reading code.

```mermaid
flowchart LR
    A[Install kwav] --> B[Copy the test project] --> C["/kwav all"] --> D[Read the report] --> E[check_report.py]
```

## Before you start

- An agent that supports Agent Skills. The commands below are for Claude Code.
- Python 3, only for the last step.

## Step 1: install

In Claude Code:

```
/plugin marketplace add karsawave/kwav
/plugin install kwav@kwav
```

Start a new session, then type `/kwav`. You should see the list of commands. Other agents: see [Install](../../README.md#install) in the README.

## Step 2: copy the test project

The test project lives in the skill, at [skills/kwav/examples/test-project/](../../skills/kwav/examples/test-project/). Copy its PHP files to an empty folder, so the report does not land inside the kwav repo:

```bash
git clone https://github.com/karsawave/kwav.git
mkdir kwav-try
cp kwav/skills/kwav/examples/test-project/*.php kwav-try/
cd kwav-try
```

Open your agent in `kwav-try`.

## Step 3: run the audit

```
/kwav all
```

If you write to the agent in Indonesian, the report is in Indonesian. `"language"` in `.kwav.json` locks the language. kwav runs `system` first to map the app, then every module that fits. For this app it skips `seo` (every page is behind login) and `infra` (no deploy config in the repo), with the reason in one line. The report is shown in the chat and saved to `docs/kwav/all-<date>.md`.

## Step 4: read a finding

Every finding has the same shape:

```
**🔴 [CRITICAL] SEC-2 SQL injection in order search**
Module: security, db
Location: orders.php:13
Evidence:
    $q = $_GET['q'] ?? '';
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
Impact: Any logged-in user can read or change any table through `q`.
Quick mitigation: Reject `q` values that are not in a fixed list of status values.
Permanent fix: Use a prepared statement.
```

- `SEC-2` is the ID: module prefix plus the checklist item in [modules/security.md](../../skills/kwav/modules/security.md). It stays the same between runs.
- `Location` points to a file and line, and `Evidence` quotes the code. Passwords and keys appear as `[redacted]`, so the report does not repeat them. A finding without evidence is not allowed in kwav.
- `Quick mitigation` is what you can do today. `Permanent fix` uses the framework's own features when kwav knows the stack.

Severity: 🔴 critical, 🟠 high, 🟡 medium, 🔵 low. "Fix order" at the end lists what to fix first across modules. "Not checked" lists what kwav could not confirm from the code, with a reason.

## Step 5: check the report

[EXPECTED.md](../../skills/kwav/examples/test-project/EXPECTED.md) lists the seven bugs the report must find, with location and severity. `check_report.py` compares them:

```bash
python ../kwav/test/check_report.py docs/kwav/all-<date>.md
```

```
OK    SEC-2   orders.php
OK    SEC-13  invoice.php
...
19 findings in report, 0 required finding(s) failed
```

Exit code 0 means every required finding is there. A `FAIL` line names the missing ID or the wrong severity. Extra findings are fine if they are real: "Valid extra findings" in `EXPECTED.md` lists the known ones.

## Next

- [2. Config, accepted risks, and the next run](../config/config-and-accept.md)
- Run one module on your own project: `/kwav security`, `/kwav db`.
