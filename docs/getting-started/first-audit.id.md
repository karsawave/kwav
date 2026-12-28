# 1. Audit pertama

[English](first-audit.md) · **Bahasa Indonesia**

Di tutorial ini Anda menjalankan kwav pada aplikasi PHP kecil yang bug-nya sudah diketahui, membaca satu temuan, lalu mengecek apakah laporan menemukan semua bug. Waktunya sekitar sepuluh menit, kebanyakan untuk agen membaca kode.

```mermaid
flowchart LR
    A[Pasang kwav] --> B[Salin test project] --> C["/kwav all"] --> D[Baca laporan] --> E[check_report.py]
```

## Sebelum mulai

- Agen yang mendukung Agent Skills. Perintah di bawah untuk Claude Code.
- Python 3, hanya untuk langkah terakhir.

## Langkah 1: pasang

Di Claude Code:

```
/plugin marketplace add karsawave/kwav
/plugin install kwav@kwav
```

Buka sesi baru, lalu ketik `/kwav`. Daftar perintah akan muncul. Untuk agen lain, lihat [Pasang](../../README.id.md#pasang) di README.

## Langkah 2: salin test project

Test project ada di dalam skill, di [skills/kwav/examples/test-project/](../../skills/kwav/examples/test-project/). Salin file PHP-nya ke folder kosong, supaya laporan tidak tersimpan di dalam repo kwav:

```bash
git clone https://github.com/karsawave/kwav.git
mkdir kwav-try
cp kwav/skills/kwav/examples/test-project/*.php kwav-try/
cd kwav-try
```

Buka agen Anda di `kwav-try`.

## Langkah 3: jalankan audit

```
/kwav all
```

Kalau Anda menulis ke agen dalam bahasa Indonesia, laporannya juga berbahasa Indonesia. `"language": "id"` di `.kwav.json` mengunci bahasanya. kwav menjalankan `system` dulu untuk memetakan aplikasi, lalu semua modul yang cocok. Untuk aplikasi ini `seo` dilewati (semua halaman di balik login) dan `infra` juga (tidak ada config deploy di repo), alasannya ditulis dalam satu baris. Laporan tampil di chat dan disimpan ke `docs/kwav/all-<tanggal>.md`.

## Langkah 4: baca satu temuan

Setiap temuan punya bentuk yang sama:

```
**🔴 [CRITICAL] SEC-2 SQL injection di pencarian order**
Modul: security, db
Lokasi: orders.php:13
Bukti:
    $q = $_GET['q'] ?? '';
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
Dampak: Pengguna yang login bisa membaca atau mengubah tabel apa pun lewat `q`.
Mitigasi cepat: Tolak nilai `q` yang tidak ada di daftar status yang tetap.
Solusi permanen: Pakai prepared statement.
```

- `SEC-2` adalah ID: prefix modul ditambah nomor item checklist di [modules/security.md](../../skills/kwav/modules/security.md). ID ini tetap sama di setiap audit.
- `Lokasi` menunjuk file dan baris, dan `Bukti` mengutip kodenya. Password dan key ditulis `[redacted]`, jadi tidak tersalin ke laporan. kwav tidak boleh menulis temuan tanpa bukti.
- `Mitigasi cepat` adalah yang bisa dilakukan hari ini. `Solusi permanen` memakai fitur bawaan framework kalau kwav mengenali stack-nya.

Tingkat: 🔴 critical, 🟠 high, 🟡 medium, 🔵 low. "Urutan perbaikan" di akhir laporan berisi apa yang diperbaiki duluan, lintas modul. "Tidak dicek" berisi hal yang tidak bisa dipastikan dari kode, beserta alasannya.

## Langkah 5: cek laporannya

[EXPECTED.md](../../skills/kwav/examples/test-project/EXPECTED.md) berisi tujuh bug yang wajib ditemukan, lengkap dengan lokasi dan tingkatnya. `check_report.py` membandingkannya:

```bash
python ../kwav/test/check_report.py docs/kwav/all-<tanggal>.md
```

```
OK    SEC-2   orders.php
OK    SEC-13  invoice.php
...
17 findings in report, 0 required finding(s) failed
```

Exit code 0 artinya semua temuan wajib ada. Baris `FAIL` menyebut ID yang hilang atau tingkat yang salah. Temuan tambahan boleh, asal memang nyata: "Valid extra findings" di `EXPECTED.md` berisi temuan tambahan yang sudah diketahui.

## Berikutnya

- [2. Config, risiko yang diterima, dan audit berikutnya](../config/config-and-accept.id.md)
- Jalankan satu modul di proyek Anda sendiri: `/kwav security`, `/kwav db`.
