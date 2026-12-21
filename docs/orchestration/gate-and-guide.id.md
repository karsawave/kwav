# 3. kwav sebagai parent: gate dan guide

[English](gate-and-guide.md) · **Bahasa Indonesia**

kwav mengaudit seluruh proyek. Dua pekerjaan yang berkaitan punya skill sendiri: gerbang merge ([kvgate](https://github.com/karsawave/kvgate)) dan screenshot buku panduan ([GuShot](https://github.com/karsawave/gushot)). kwav adalah parent: `/kwav gate` dan `/kwav guide` menyerahkan pekerjaannya ke subagent, yang bekerja di konteksnya sendiri dan hanya mengembalikan hasil.

```mermaid
flowchart TD
    K["kwav (parent)"] -->|"/kwav gate [target]"| G["skill kvgate"] --> GA["subagent kvgate-auditor"]
    K -->|"/kwav guide"| S["skill gushot"] --> SA["subagent gushot-runner"]
    GA -->|verdict dan temuan| K
    SA -->|ringkasan capture| K
```

Kenapa subagent: gate menjalankan test dan membaca seluruh diff, dan capture mencetak satu baris per screenshot. Di subagent, output itu tidak masuk ke percakapan Anda. Yang Anda terima hanya verdict atau ringkasannya.

| | kwav | kvgate | GuShot |
|---|---|---|---|
| Pertanyaan yang dijawab | Apa yang lemah di proyek ini? | Boleh di-merge atau di-deploy? | Seperti apa tampilan tiap langkah panduan? |
| Cakupan | seluruh proyek, atau `diff` | diff kerja, path, branch, `a..b`, commit, `full` | satu `gushot.json` |
| Hasil | laporan di `docs/kwav/` | verdict: BLOCK, FIX BEFORE MERGE, OK WITH NOTES | file PNG, kerangka panduan (opsional) |
| Subagent | (parent) | `kvgate-auditor`, read-only, guard hook | `gushot-runner` |

## Pasang kedua skill

kwav tidak membawa keduanya. Pasang masing-masing dari repo-nya:

- kvgate: lihat README-nya. Di Claude Code, `bash install-global.sh` dari hasil clone memasang skill, agen `kvgate-auditor`, dan guard hook. Daftarkan hook-nya sesuai README.
- GuShot: `/plugin marketplace add karsawave/gushot`, lalu `/plugin install gushot@gushot`. Plugin ini sudah berisi agen `gushot-runner`.

Kalau salah satu skill belum terpasang, perintahnya menampilkan tempat memasangnya lalu berhenti.

## Menjalankan gate

```
/kwav gate            diff kerja (perubahan yang belum di-commit)
/kwav gate full       seluruh repo
/kwav gate main..HEAD semua commit di branch ini sejak main
/kwav gate src/api    satu folder
```

`/kwav gerbang` juga bisa. Semua setelah `gate` diteruskan ke kvgate apa adanya. kwav menampilkan laporan kvgate tanpa diubah: tidak menambah temuan, tidak mengubah verdict, dan tidak menerapkan `skip` atau `accept`. Working tree yang bersih menghasilkan OK WITH NOTES tanpa ada yang dicek, jadi beri target kalau perubahan Anda sudah di-commit.

## Membuat panduan

`/kwav guide` butuh `gushot.json`. Tulis sendiri ([tutorial GuShot](https://github.com/karsawave/gushot/blob/main/docs/getting-started/first-screenshots.id.md)), atau biarkan kwav membuat drafnya:

```
/kwav docs buat       menulis docs/, termasuk docs/gushot.json
/kwav guide           memotret lewat gushot-runner
```

kwav mencari `gushot.json` di root proyek, lalu `docs/gushot.json`. Subagent mengembalikan ringkasan seperti ini:

```
Config: docs/gushot.json
Result: 4 OK, 0 failed
Failed: none
Changed: 2 images (new or changed): 01_login, 03_new_order
Files written: docs/screenshots
Next step: none
```

Aplikasinya harus sedang jalan, dan password diambil dari variabel environment (`{{APP_PASSWORD}}` di config), tidak pernah ditulis di file.

## Agen tanpa subagent

Agen yang tidak bisa menjalankan subagent akan menjalankan skill-nya langsung. Hasilnya sama, hanya output-nya masuk ke percakapan utama. kwav menyebutkan hal ini dalam satu baris.
