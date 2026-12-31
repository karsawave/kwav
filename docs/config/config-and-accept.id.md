# 2. Config, risiko yang diterima, dan audit berikutnya

[English](config-and-accept.md) · **Bahasa Indonesia**

Audit paling berguna di putaran kedua: Anda ingin melihat apa yang sudah diperbaiki, apa yang masih ada, dan apa yang baru, tanpa risiko yang memang sudah diputuskan untuk dibiarkan. Tutorial ini melanjutkan [1. Audit pertama](../getting-started/first-audit.id.md), di folder `kwav-try` yang sama.

```mermaid
flowchart LR
    A[Laporan pertama] --> B[Perbaiki SEC-2] --> C[Terima SEC-27 di .kwav.json] --> D["/kwav all lagi"] --> E[Diperbaiki, Diterima, masih ada]
```

## Langkah 1: perbaiki satu temuan

Di `orders.php`, ganti query yang disambung string di baris 13 dengan prepared statement:

```php
$stmt = db()->prepare("SELECT * FROM orders WHERE user_id = ? AND status LIKE ?");
$stmt->execute([$userId, '%' . $q . '%']);
$orders = $stmt->fetchAll(PDO::FETCH_ASSOC);
```

## Langkah 2: terima satu risiko

`SEC-27` (debug dan `display_errors` menyala di `config.php`) adalah jenis temuan yang kadang sengaja dibiarkan, misalnya di config yang tidak pernah di-deploy. Buat `.kwav.json` di root proyek:

```json
{
  "terima": [
    { "id": "SEC-27", "path": "config.php", "reason": "config khusus dev, tidak di-deploy", "until": "2027-06-30" }
  ]
}
```

- `terima` adalah alias `accept`. Keduanya sama.
- `id` dan `reason` wajib. Entri tanpa `reason` diabaikan, dengan peringatan.
- `path` membatasi penerimaan ke satu file. Tanpa `path`, ID itu diterima di semua file.
- `until` boleh dikosongkan. Lewat dari tanggal itu, temuan dilaporkan lagi dengan tanda "penerimaan kedaluwarsa".

## Langkah 3: jalankan lagi

```
/kwav all
```

kwav mencari `all-*.md` penuh yang terakhir di `docs/kwav/`, menambahkan laporan `diff` setelahnya, lalu membandingkan berdasarkan ID dan path file. Kalau nomor baris bergeser, temuannya tetap dianggap sama. Laporannya sekarang berisi:

```
Ringkasan: 🔴 2 · 🟠 ...
Sejak all-<tanggal>.md: 0 baru · <n> masih ada · 1 diperbaiki

**🔴 [CRITICAL] SEC-13 IDOR di invoice** [masih]
...

Diperbaiki sejak laporan terakhir
✅ SEC-2 SQL injection di pencarian order (orders.php)

Diterima
- SEC-27 config.php: config khusus dev, tidak di-deploy (sampai 2027-06-30)
```

`SEC-27` tidak dihitung di ringkasan. Temuan hanya dianggap diperbaiki kalau file-nya masuk cakupan audit kali ini, jadi modul yang dilewati tidak membuat temuan terlihat seperti sudah diperbaiki.

## Audit hanya yang berubah

Di sebuah branch, `diff` membatasi audit ke file yang menurut git berubah (dibanding `main` atau `master`, ditambah file staged, unstaged, dan untracked):

```
/kwav security diff
```

File lain tetap dibaca untuk konteks, tapi temuan hanya dilaporkan di file yang berubah. Mode diff butuh repo git.

Laporannya menyebutkan apa yang tidak dicakup, supaya angka kecil tidak dikira proyeknya bersih:

```
File yang diaudit: 1 (orders.php)
Ringkasan: 🔴 0 · 🟠 0 · 🟡 1 · 🔵 0
Di luar diff ini: 🔴 2 · 🟠 2 · 🟡 1 · 🔵 1 masih ada di file yang tidak diaudit, lihat all-<tanggal>.md
```

Audit satu modul juga dibandingkan dengan laporan `all` yang menjalankan modul itu, jadi `/kwav security diff` setelah `/kwav all` sudah bisa mendaftar yang Anda perbaiki.

## Field config lainnya

```json
{
  "skip": ["seo"],
  "visibilitas": "privat",
  "bahasa": "id",
  "stack": "laravel",
  "ignore": ["vendor/", "node_modules/", "storage/"],
  "laporan": "docs/kwav"
}
```

| Field | Fungsi |
|---|---|
| `skip` | modul yang tidak pernah dijalankan |
| `visibilitas` (`visibility`) | situs `publik` atau `privat`, untuk `seo` (privat artinya "jauhkan dari mesin pencari") |
| `bahasa` (`language`) | mengunci bahasa laporan ke `en` atau `id` |
| `stack` | memaksa stack kalau deteksinya salah |
| `ignore` | folder yang tidak dibaca kwav |
| `laporan` (`reports`) | tempat laporan disimpan |

Contoh lengkap: [kwav.json.example](../../skills/kwav/templates/kwav.json.example).

## Berikutnya

[3. kwav sebagai pintu masuk: gate, guide, video, riwayat, peta, dan artikel](../orchestration/gate-and-guide.id.md)
