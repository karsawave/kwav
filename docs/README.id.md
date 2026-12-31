# Dokumentasi kwav

[English](README.md) · **Bahasa Indonesia**

Tutorial, urut sesuai kebutuhan yang biasanya muncul. Semuanya memakai [test project](../skills/kwav/examples/test-project/), aplikasi PHP kecil dengan tujuh bug yang sudah diketahui, jadi hasil Anda bisa dibandingkan dengan [EXPECTED.md](../skills/kwav/examples/test-project/EXPECTED.md).

| Tutorial | Yang dipelajari |
|---|---|
| [1. Audit pertama](getting-started/first-audit.id.md) | memasang, menjalankan `/kwav all`, membaca temuan, mengecek laporan dengan `check_report.py` |
| [2. Config, risiko yang diterima, dan audit berikutnya](config/config-and-accept.id.md) | `.kwav.json`, mode `diff`, ID temuan, `[baru]`/`[masih]`, temuan yang sudah diperbaiki, `accept` |
| [3. kwav sebagai pintu masuk: gate, guide, video, riwayat, peta, dan artikel](orchestration/gate-and-guide.id.md) | `/kwav gate` dengan kvgate, `/kwav guide` dengan GuShot, `/kwav video` dengan kvidi, `/kwav history` dengan kvemo, `/kwav map` dengan kvmap, dan `/kwav article` dengan kvarti, masing-masing di subagent sendiri |

Semua perintah dan field config ada di [SKILL.md](../skills/kwav/SKILL.md) (bahasa Inggris). Checklist-nya ada di [modules/](../skills/kwav/modules/).
