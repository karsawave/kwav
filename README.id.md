# kwav

[![check](https://github.com/karsawave/kwav/actions/workflows/check.yml/badge.svg)](https://github.com/karsawave/kwav/actions/workflows/check.yml)
[![release](https://img.shields.io/github/v/release/karsawave/kwav)](https://github.com/karsawave/kwav/releases)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[English](README.md) · **Bahasa Indonesia**

kwav (Karsa Wave Audit) adalah Agent Skill yang mengaudit proyek software dan menulis laporan: security (OWASP), performa, kualitas kode, test, database, UI, SEO, infra, SDLC, privasi (UU PDP), dan dokumentasi. Setiap temuan menunjuk ke file dan baris, lengkap dengan bukti, dampak, mitigasi cepat, dan solusi permanen. kwav tidak pernah mengubah kode.

## Isi

- [Contoh laporan](#contoh-laporan)
- [Pasang](#pasang)
- [Pakai](#pakai)
- [kwav dan skill saudaranya](#kwav-dan-skill-saudaranya)
- [Dokumentasi](#dokumentasi)
- [Cocok untuk proyek apa](#cocok-untuk-proyek-apa)
- [Konfigurasi](#konfigurasi)
- [Update](#update)
- [Berkontribusi](#berkontribusi)

## Contoh laporan

Potongan hasil `/kwav all` di [proyek uji](skills/kwav/examples/test-project/) (laporan lengkap berbahasa Inggris: [sample-report.md](skills/kwav/examples/test-project/sample-report.md)). Kalau Anda menulis dalam Bahasa Indonesia, laporannya ditulis dalam Bahasa Indonesia dengan label Lokasi, Bukti, Dampak, Mitigasi cepat, dan Solusi permanen.

```
🔴 [CRITICAL] SEC-2 SQL injection through the order search
Module: security
Location: orders.php:13
Evidence:
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
Impact: Any logged-in user can break out of the string in `q` and read other users' orders, or other tables with `UNION`.
Permanent fix: Use `db()->prepare()` with placeholders for `user_id` and the `LIKE` value, and pass `'%' . $q . '%'` to `execute()` (concept, verify for your framework).
```

## Pasang

### Claude Code (plugin)

```
/plugin marketplace add karsawave/kwav
/plugin install kwav@kwav
```

### Agent lain

Salin folder `skills/kwav` ke folder yang dibaca agent Anda:

```bash
git clone https://github.com/karsawave/kwav.git
mkdir -p ~/.agents/skills
cp -r kwav/skills/kwav ~/.agents/skills/
```

| Agent | Folder pribadi | Folder proyek |
|---|---|---|
| Claude Code (tanpa plugin) | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| GitHub Copilot (VS Code) | `~/.agents/skills/`, `~/.copilot/skills/` | `.agents/skills/`, `.github/skills/` |
| Cursor | `~/.agents/skills/`, `~/.cursor/skills/` | `.agents/skills/`, `.cursor/skills/` |
| Gemini CLI | `~/.agents/skills/`, `~/.gemini/skills/` | `.agents/skills/`, `.gemini/skills/` |

Gemini CLI bisa memasang langsung dari GitHub: `gemini skills install https://github.com/karsawave/kwav.git --path skills/kwav`.

### Claude.ai

Unduh `kwav.skill` dari [Releases](https://github.com/karsawave/kwav/releases) lalu unggah di Settings, Skills.

## Pakai

Perintah resmi berbahasa Inggris. Alias Bahasa Indonesia juga bisa dipakai.

```
/kwav                     daftar perintah
/kwav all                 semua modul relevan, satu laporan
/kwav security            satu modul
/kwav security diff       hanya file yang berubah menurut git
/kwav seo privat          SEO untuk situs internal (jangan sampai terindeks)
/kwav docs buat           tulis README, arsitektur, API, ERD, runbook ke docs/
/kwav gerbang main        gerbang merge dengan verdict, lewat kvgate
/kwav video demo app      video dari proyek ini, lewat kvidi
/kwav riwayat             temuan dari waktu ke waktu, lewat kvemo
/kwav peta SEC-13         apa yang bisa terkena perbaikan, lewat kvmap
/kwav artikel rilis kami  artikel dengan metadata SEO/GEO, lewat kvarti
```

| Resmi | Alias |
|---|---|
| `system` | `sistem` |
| `performance` | `performa` |
| `code` | `kode` |
| `privacy` | `privasi` |
| `docs generate` | `docs buat` |
| `public` / `private` | `publik` / `privat` |
| `gate` | `gerbang` |
| `history` | `riwayat` |
| `map` | `peta` |
| `article` | `artikel` |
| `video` | sama |

Permintaan biasa juga bisa: "audit keamanan proyek ini", "cek perubahan di PR ini dari sisi performa".

Laporan disimpan di `docs/kwav/<modul>-<YYYY-MM-DD>.md`.

## kwav dan skill saudaranya

kwav sendiri hanya mengaudit. kwav juga menjadi pintu masuk ke enam skill terkait, dan masing-masing tetap bisa dipakai tanpa kwav. `/kwav gate`, `/kwav guide`, `/kwav video`, `/kwav history`, `/kwav map`, dan `/kwav article` menyerahkan pekerjaan ke subagent yang bekerja di konteksnya sendiri dan hanya mengembalikan hasil, jadi output test, browser, dan render tidak masuk ke percakapan Anda.

| Perintah | Skill | Subagent | Hasil |
|---|---|---|---|
| `/kwav gate [target]` (`gerbang`) | [kvgate](https://github.com/karsawave/kvgate) | `kvgate-auditor` | BLOCK, FIX BEFORE MERGE, atau OK WITH NOTES, dengan temuannya |
| `/kwav guide` | [GuShot](https://github.com/karsawave/gushot) | `gushot-runner` | ringkasan capture: shot yang OK dan gagal, file yang ditulis |
| `/kwav video [permintaan]` | [kvidi](https://github.com/karsawave/kvidi) | `kvidi-runner` | status, file yang perlu ditinjau, pertanyaan. kwav meminta setiap persetujuan kepada Anda |
| `/kwav history [ID atau path]` (`riwayat`) | [kvemo](https://github.com/karsawave/kvemo) | `kvemo-historian` | temuan yang terbuka, diperbaiki, atau muncul lagi, dengan tanggalnya |
| `/kwav map [target]` (`peta`) | [kvmap](https://github.com/karsawave/kvmap) | `kvmap-navigator` | kode yang memakai sebuah simbol, file, atau temuan, dan test yang menjangkaunya |
| `/kwav article [permintaan]` (`artikel`) | [kvarti](https://github.com/karsawave/kvarti) | `kvarti-writer` | status, brief, pertanyaan, file. kwav bertanya kepada Anda sebelum draf ditulis |

Pakai kwav untuk audit berkala seluruh proyek, kvgate sebelum merge atau deploy, GuShot untuk screenshot buku panduan, kvidi untuk video, kvemo untuk mengikuti temuan antar audit, kvmap untuk melihat apa yang bisa terkena perbaikan, dan kvarti untuk artikel. Pasang masing-masing dari repo-nya sendiri. Detailnya: [tutorial 3](docs/orchestration/gate-and-guide.id.md).

## Dokumentasi

Tutorial di [docs/](docs/README.id.md):

1. [Audit pertama](docs/getting-started/first-audit.id.md)
2. [Config, risiko yang diterima, dan audit berikutnya](docs/config/config-and-accept.id.md)
3. [kwav sebagai pintu masuk: gate, guide, video, riwayat, peta, dan artikel](docs/orchestration/gate-and-guide.id.md)

Perubahan per versi: [CHANGELOG.md](CHANGELOG.md) (bahasa Inggris).

## Cocok untuk proyek apa

kwav membaca kode dan file konfigurasi. kwav tidak memindai server yang sedang berjalan.

| Proyek | Yang bisa diharapkan |
|---|---|
| CodeIgniter 4, Laravel, NestJS, Express, Next.js, Astro, Django, Go, Flutter, Electron | solusi memakai fitur bawaan framework |
| Bahasa dan framework lain | audit tetap penuh, solusi ditandai "konsep, verifikasi sesuai framework" |
| Kondisi server (firewall, SSH, backup, HTTPS) | dicek hanya kalau konfigurasinya ada di repo, selain itu masuk "Tidak dicek" |
| Performa | menemukan penyebab di kode, angka nyata butuh pengukuran Anda (kwav memberi perintahnya) |

## Konfigurasi

`.kwav.json` opsional di root proyek. Empat field punya alias Bahasa Indonesia: `laporan` (`reports`), `visibilitas` (`visibility`), `bahasa` (`language`), dan `terima` (`accept`).

```json
{
  "skip": ["seo"],
  "visibility": "publik",
  "language": "id",
  "stack": "laravel",
  "ignore": ["vendor/", "node_modules/"],
  "reports": "docs/kwav",
  "accept": [
    { "id": "SEC-27", "path": "config/dev.php", "reason": "config khusus dev", "until": "2027-06-30" }
  ]
}
```

Setiap temuan punya ID dari nomor checklist-nya (`SEC-13`, `DB-3`). Saat audit berikutnya, kwav membandingkan dengan laporan sebelumnya, menandai temuan `[baru]` atau `[masih]`, dan mendaftar yang sudah diperbaiki. `accept` (alias `terima`) mengeluarkan risiko yang sudah diputuskan dari hitungan. `reason` wajib diisi, dan setelah tanggal `until` lewat temuannya dilaporkan lagi.

## Update

Versi yang terpasang ada di `version` pada `skills/kwav/SKILL.md`. Bandingkan dengan [Releases](https://github.com/karsawave/kwav/releases).

- Plugin: `/plugin marketplace update kwav`, lalu update kwav dari `/plugin` dan mulai sesi baru.
- Folder salinan: `git pull` di clone Anda, lalu salin ulang `skills/kwav` menimpa folder lama.

## Berkontribusi

```
skills/kwav/          skill-nya: SKILL.md, modul, stack, template, proyek uji
docs/                 tutorial, bahasa Inggris dan Indonesia
.claude-plugin/       manifest plugin Claude Code
.github/workflows/    pemeriksaan setiap push, rilis setiap tag v*
test/                 check_report.py: membandingkan laporan dengan EXPECTED.md
```

Untuk menguji perubahan:

1. Salin `skills/kwav/examples/test-project/*.php` ke folder kosong, lalu jalankan `/kwav all` di sana.
2. Jalankan `python test/check_report.py <folder itu>/docs/kwav/all-<tanggal>.md`. Setiap temuan wajib harus menampilkan `OK`.
3. Baca sisa laporannya untuk mencari temuan palsu (lihat "False findings" di `EXPECTED.md`).
4. Kalau format laporan berubah, ganti `sample-report.md` dengan laporan yang baru; CI memeriksanya.

Konvensi: semua isi skill ditulis dalam bahasa Inggris, dan setiap perintah atau kunci config baru mendapat alias Bahasa Indonesia. Samakan `version` di `SKILL.md` dan `.claude-plugin/plugin.json`, lalu tambahkan catatan di [CHANGELOG.md](CHANGELOG.md); tag `v*` menerbitkan rilis. Laporkan temuan palsu atau severity yang keliru lewat [form issue](https://github.com/karsawave/kwav/issues/new/choose).

## Lisensi

[MIT](LICENSE)
