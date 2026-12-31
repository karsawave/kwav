# 2. Config, accepted risks, and the next run

**English** · [Bahasa Indonesia](config-and-accept.id.md)

An audit is most useful the second time: you want to see what you fixed, what is still open, and what is new, without the risks you already decided to keep. This tutorial continues from [1. Your first audit](../getting-started/first-audit.md), in the same `kwav-try` folder.

```mermaid
flowchart LR
    A[First report] --> B[Fix SEC-2] --> C[Accept SEC-27 in .kwav.json] --> D["/kwav all again"] --> E[Fixed, Accepted, open]
```

## Step 1: fix one finding

In `orders.php`, replace the concatenated query at line 13 with a prepared statement:

```php
$stmt = db()->prepare("SELECT * FROM orders WHERE user_id = ? AND status LIKE ?");
$stmt->execute([$userId, '%' . $q . '%']);
$orders = $stmt->fetchAll(PDO::FETCH_ASSOC);
```

## Step 2: accept a risk

`SEC-27` (debug and `display_errors` on in `config.php`) is the kind of finding a team sometimes keeps on purpose, for example in a config that is never deployed. Create `.kwav.json` in the project root:

```json
{
  "accept": [
    { "id": "SEC-27", "path": "config.php", "reason": "dev-only config, not deployed", "until": "2027-06-30" }
  ]
}
```

- `id` and `reason` are required. An entry without `reason` is ignored, with a warning.
- `path` limits the acceptance to one file. Without it, the ID is accepted in every file.
- `until` is optional. After that date the finding is reported again, marked "acceptance expired".

## Step 3: run again

```
/kwav all
```

kwav finds the last full `all-*.md` in `docs/kwav/`, adds any later `diff` reports, and compares by ID and file path. If the line number moves, it is still the same finding. The report now has:

```
Summary: 🔴 2 · 🟠 ...
Since all-<date>.md: 0 new · <n> still open · 1 fixed

**🔴 [CRITICAL] SEC-13 IDOR on invoice** [open]
...

Fixed since last report
✅ SEC-2 SQL injection in order search (orders.php)

Accepted
- SEC-27 config.php: dev-only config, not deployed (until 2027-06-30)
```

`SEC-27` is not counted in the summary. A finding only counts as fixed if its file was in this run's scope, so a skipped module never makes findings look fixed.

## Audit only what changed

On a branch, `diff` limits the audit to files that git says changed (against `main` or `master`, plus staged, unstaged, and untracked files):

```
/kwav security diff
```

Other files are read for context, but findings are reported only in changed files. Diff mode needs a git repo.

The report says what it left out, so a low count is not read as a clean project:

```
Audited files: 1 (orders.php)
Summary: 🔴 0 · 🟠 0 · 🟡 1 · 🔵 0
Outside this diff: 🔴 2 · 🟠 2 · 🟡 1 · 🔵 1 still open in files not audited, see all-<date>.md
```

One module also compares with `all` reports that ran it, so `/kwav security diff` after `/kwav all` can already list what you fixed.

## Other config fields

```json
{
  "skip": ["seo"],
  "visibility": "private",
  "language": "id",
  "stack": "laravel",
  "ignore": ["vendor/", "node_modules/", "storage/"],
  "reports": "docs/kwav"
}
```

| Field | Does |
|---|---|
| `skip` | modules never run |
| `visibility` | `public` or `private` site, for `seo` (private means "keep it out of search") |
| `language` | lock the report language to `en` or `id` |
| `stack` | force a stack when detection picks the wrong one |
| `ignore` | folders kwav does not read |
| `reports` | where reports are saved |

Four fields have an Indonesian alias: `laporan` (`reports`), `visibilitas` (`visibility`), `bahasa` (`language`), and `terima` (`accept`). A full example: [kwav.json.example](../../skills/kwav/templates/kwav.json.example).

## Next

[3. kwav as the entry point: gate, guide, video, history, map, and article](../orchestration/gate-and-guide.md)
