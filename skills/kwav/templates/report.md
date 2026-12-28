# kwav report template

Copy the structure below and replace everything in `<...>`. Drop sections that do not apply (for example the status table outside `all`).

## English

```
kwav · Karsa Wave Audit · <module> · <project name>
kwav version: 1.5.1 · Date: <YYYY-MM-DD> · Mode: full | diff
Detected stack: <language, framework, app type>
Skipped modules: <module: one-line reason> (drop this line if none)
Audited files: <n> (<paths, at most 10>) (diff only)

Status per module (all only)
| Module | Status | 🔴 | 🟠 | 🟡 | 🔵 |
|---|---|---|---|---|---|
| system | ✅ / has findings / ⚪ skipped | 0 | 0 | 0 | 0 |

Summary: 🔴 <n> · 🟠 <n> · 🟡 <n> · 🔵 <n>
Since <previous report file>: <n> new · <n> still open · <n> fixed (drop this line if there is no previous report)
Outside this diff: 🔴 <n> · 🟠 <n> · 🟡 <n> · 🔵 <n> still open in files not audited, see <report file> (diff only)

**🔴 [CRITICAL] SEC-2 <finding title>** [new]
Module: <module> (all only, may list several)
Location: <path/file>:<line>
Evidence:
    <code excerpt, at most 5 lines>
Impact: <what can happen>
Quick mitigation: <temporary step>
Permanent fix: <the proper fix, using the stack's built-in features>

**🟠 [HIGH] <ID> <finding title>** [open]
...

**🟡 [MEDIUM] <ID> <finding title>**
...

**🔵 [LOW] <ID> <finding title>**
...

Fixed since last report
✅ <ID> <finding title> (<path/file>)

Accepted
- <ID> <path/file>: <reason> (until <YYYY-MM-DD>)

Not checked
⚪ <item> : <reason>

Fix order
1. <ID> <finding title>
2. <ID> <finding title>
```

`[new]`/`[open]` and "Fixed since last report" appear only when a previous report was compared. "Accepted" appears only when `accept` matched something.

## Indonesian labels

Use the same structure with these labels when the report language is Indonesian. Severity tags (`[CRITICAL]`, `[HIGH]`, `[MEDIUM]`, `[LOW]`) stay in English.

| English | Indonesian |
|---|---|
| kwav version | Versi kwav |
| Date | Tanggal |
| Mode: full / diff | Mode: penuh / diff |
| Detected stack | Stack terdeteksi |
| Skipped modules | Modul dilewati |
| Audited files | File yang diaudit |
| Outside this diff: ... still open in files not audited, see | Di luar diff ini: ... masih ada di file yang tidak diaudit, lihat |
| other files were not audited | file lain tidak diaudit |
| Status per module | Status per modul |
| Module | Modul |
| has findings / skipped | ada temuan / dilewati |
| Summary | Ringkasan |
| Location | Lokasi |
| Evidence | Bukti |
| Impact | Dampak |
| Quick mitigation | Mitigasi cepat |
| Permanent fix | Solusi permanen |
| Not checked | Tidak dicek |
| Fix order | Urutan perbaikan |
| Since ...: new · still open · fixed | Sejak ...: baru · masih ada · diperbaiki |
| [new] / [open] | [baru] / [masih] |
| Fixed since last report | Diperbaiki sejak laporan terakhir |
| Accepted | Diterima |
| until | sampai |
| acceptance expired | penerimaan kedaluwarsa |
| concept, verify for your framework | konsep, verifikasi sesuai framework |

## Notes

- Status table: Status is `✅` (0 findings), `has findings` (at least 1), or `⚪ skipped`. Merged findings count in every module they touch. The summary counts unique findings.
- If a module is clean, write `✅ <module>: no findings.` and move on.
- Evidence is copied verbatim from the file, indented 4 spaces or in a code block. The one exception is a secret value: write `[redacted]` in its place, for example `define('DB_PASS', '[redacted]');`.
- Fix order: Critical first, then cheap fixes with large impact.
- For `system`, add the component map from `modules/system.md` before the findings.
- For `privacy`, add the "not legal advice" note under the header.
