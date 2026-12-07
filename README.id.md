# kwav · Karsa Wave Audit

[English](README.md)

Agent Skill untuk mengaudit proyek software: security (OWASP), performa, kualitas kode, test, database, UI, SEO, infra, SDLC, privasi (UU PDP), dan dokumentasi. kwav hanya menulis laporan dan tidak pernah mengubah kode.

Mengikuti format [Agent Skills](https://agentskills.io/specification).

## Pasang

Claude Code (level user):

```bash
git clone https://github.com/karsawave/kwav.git
cp -r kwav/kwav ~/.claude/skills/kwav
```

Level proyek: salin folder `kwav/` ke `.claude/skills/kwav` di proyek.

Claude.ai: unduh `kwav.skill` dari halaman Releases lalu unggah di pengaturan Skills.

## Pakai

Perintah resmi berbahasa Inggris. Alias Bahasa Indonesia juga bisa dipakai.

```
/kwav                     daftar perintah
/kwav security            audit satu modul
/kwav security diff       hanya file yang berubah menurut git
/kwav seo privat          cek SEO untuk situs internal (anti indeks)
/kwav all                 semua modul relevan
/kwav docs buat           generator dokumentasi ke docs/
```

| Resmi | Alias |
|---|---|
| `system` | `sistem` |
| `performance` | `performa` |
| `code` | `kode` |
| `privacy` | `privasi` |
| `docs generate` | `docs buat` |
| `public` / `private` | `publik` / `privat` |

Laporan ditulis dalam bahasa yang Anda pakai. Kalau Anda menulis dalam Bahasa Indonesia, laporannya juga berbahasa Indonesia. Laporan disimpan di `docs/kwav/<modul>-<YYYY-MM-DD>.md`.

## Konfigurasi

`.kwav.json` opsional di root proyek. Nama field lama berbahasa Indonesia tetap diterima (`laporan`, `visibilitas`, `bahasa`).

```json
{
  "skip": ["seo"],
  "visibility": "publik",
  "language": "id",
  "stack": "laravel",
  "ignore": ["vendor/", "node_modules/"],
  "reports": "docs/kwav"
}
```

## Uji

Jalankan `/kwav all` di `kwav/examples/test-project/` lalu bandingkan dengan `EXPECTED.md`.

## Lisensi

MIT
