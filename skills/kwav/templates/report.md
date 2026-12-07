# kwav report template

Copy the structure below and replace everything in `<...>`. Drop sections that do not apply (for example the status table outside `all`).

## English

```
kwav · Karsa Wave Audit · <module> · <project name>
kwav version: 1.0.1 · Date: <YYYY-MM-DD> · Mode: full | diff
Detected stack: <language, framework, app type>
Skipped modules: <module: one-line reason> (drop this line if none)

Status per module (all only)
| Module | Status | 🔴 | 🟠 | 🟡 | 🔵 |
|---|---|---|---|---|---|
| system | ✅ / has findings / ⚪ skipped | 0 | 0 | 0 | 0 |

Summary: 🔴 <n> · 🟠 <n> · 🟡 <n> · 🔵 <n>

**🔴 [CRITICAL] <finding title>**
Module: <module> (all only, may list several)
Location: <path/file>:<line>
Evidence:
    <code excerpt, at most 5 lines>
Impact: <what can happen>
Quick mitigation: <temporary step>
Permanent fix: <the proper fix, using the stack's built-in features>

**🟠 [HIGH] <finding title>**
...

**🟡 [MEDIUM] <finding title>**
...

**🔵 [LOW] <finding title>**
...

Not checked
⚪ <item> : <reason>

Fix order
1. <finding title>
2. <finding title>
```

## Indonesian labels

Use the same structure with these labels when the report language is Indonesian. Severity tags (`[CRITICAL]`, `[HIGH]`, `[MEDIUM]`, `[LOW]`) stay in English.

| English | Indonesian |
|---|---|
| kwav version | Versi kwav |
| Date | Tanggal |
| Mode: full / diff | Mode: penuh / diff |
| Detected stack | Stack terdeteksi |
| Skipped modules | Modul dilewati |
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
| concept, verify for your framework | konsep, verifikasi sesuai framework |

## Notes

- Status table: Status is `✅` (0 findings), `has findings` (at least 1), or `⚪ skipped`. Merged findings count in every module they touch. The summary counts unique findings.
- If a module is clean, write `✅ <module>: no findings.` and move on.
- Evidence is copied verbatim from the file, indented 4 spaces or in a code block.
- Fix order: Critical first, then cheap fixes with large impact.
- For `system`, add the component map from `modules/system.md` before the findings.
- For `privacy`, add the "not legal advice" note under the header.
