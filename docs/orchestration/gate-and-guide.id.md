# 3. kwav sebagai pintu masuk: gate, guide, video, riwayat, peta, dan artikel

[English](gate-and-guide.md) · **Bahasa Indonesia**

kwav mengaudit seluruh proyek. Enam pekerjaan yang berkaitan punya skill sendiri: gerbang merge ([kvgate](https://github.com/karsawave/kvgate)), screenshot buku panduan ([GuShot](https://github.com/karsawave/gushot)), video ([kvidi](https://github.com/karsawave/kvidi)), riwayat temuan ([kvemo](https://github.com/karsawave/kvemo)), peta ketergantungan kode ([kvmap](https://github.com/karsawave/kvmap)), dan artikel ([kvarti](https://github.com/karsawave/kvarti)). kwav adalah pintu masuknya: `/kwav gate`, `/kwav guide`, `/kwav video`, `/kwav history`, `/kwav map`, dan `/kwav article` menyerahkan pekerjaannya ke subagent, yang bekerja di konteksnya sendiri dan hanya mengembalikan hasil.

```mermaid
flowchart TD
    K["kwav (pintu masuk)"] -->|"/kwav gate [target]"| G["skill kvgate"] --> GA["subagent kvgate-auditor"]
    K -->|"/kwav guide"| S["skill gushot"] --> SA["subagent gushot-runner"]
    K -->|"/kwav video [permintaan]"| V["skill kvidi"] --> VA["subagent kvidi-runner"]
    K -->|"/kwav history [ID atau path]"| M["skill kvemo"] --> MA["subagent kvemo-historian"]
    K -->|"/kwav map [target]"| P["skill kvmap"] --> PA["subagent kvmap-navigator"]
    K -->|"/kwav article [permintaan]"| R["skill kvarti"] --> RA["subagent kvarti-writer"]
    GA -->|verdict dan temuan| K
    SA -->|ringkasan capture| K
    VA -->|pertanyaan dan persetujuan| K
    MA -->|riwayat temuan| K
    PA -->|pemakai dan test| K
    RA -->|brief dan pertanyaan| K
```

Kenapa subagent: gate menjalankan test dan membaca seluruh diff, capture mencetak satu baris per screenshot, render menulis log panjang, riwayat membaca semua laporan yang tersimpan, peta mendaftar semua pemakai sebuah simbol, dan artikel diawali dengan membaca hasil pencarian. Di subagent, output itu tidak masuk ke percakapan Anda. Yang Anda terima hanya verdict atau ringkasannya.

| | kwav | kvgate | GuShot | kvidi | kvemo | kvmap | kvarti |
|---|---|---|---|---|---|---|---|
| Pertanyaan yang dijawab | Apa yang lemah di proyek ini? | Boleh di-merge atau di-deploy? | Seperti apa tampilan tiap langkah panduan? | Bagaimana menunjukkan pekerjaan ini lewat video? | Apa yang terjadi pada sebuah temuan dari waktu ke waktu? | Apa yang bisa terkena perubahan ini? | Apa yang bisa kita terbitkan soal ini? |
| Cakupan | seluruh proyek, atau `diff` | diff kerja, path, branch, `a..b`, commit, `full` | satu `gushot.json` | satu folder di `videos/` | laporan tersimpan di `docs/kwav/` | simbol, file, `path:line`, atau ID temuan | satu folder di `articles/` |
| Hasil | laporan di `docs/kwav/` | verdict: BLOCK, FIX BEFORE MERGE, OK WITH NOTES | file PNG, kerangka panduan (opsional) | file MP4 atau paket produksi di `out/` | temuan yang terbuka, diperbaiki, dan muncul lagi, dengan tanggalnya | pemakai dan test dari target | `article.md` dan `meta.json` |
| Subagent | (pintu masuk) | `kvgate-auditor`, read-only, guard hook | `gushot-runner` | `kvidi-runner`, dan `kvidi-editor` (hanya membaca) untuk naskah | `kvemo-historian`, read-only | `kvmap-navigator`, read-only | `kvarti-writer` |

## Pasang skill-nya

kwav tidak membawa semuanya. Pasang yang Anda pakai saja.

- kvgate: lihat README-nya. Di Claude Code, `bash install.sh` dari hasil clone memasang skill, agen `kvgate-auditor`, dan guard hook. Daftarkan hook-nya sesuai README.
- GuShot: `/plugin marketplace add karsawave/gushot`, lalu `/plugin install gushot@gushot`. Plugin ini sudah berisi agen `gushot-runner`.
- kvidi: `/plugin marketplace add karsawave/kvidi`, lalu `/plugin install kvidi@kvidi`. Plugin ini sudah berisi agen `kvidi-runner` dan `kvidi-editor`. Kebutuhan render ada di README-nya.
- kvemo: `/plugin marketplace add karsawave/kvemo`, lalu `/plugin install kvemo@kvemo`. Plugin ini sudah berisi agen `kvemo-historian`.
- kvmap: `/plugin marketplace add karsawave/kvmap`, lalu `/plugin install kvmap@kvmap`. Plugin ini sudah berisi agen `kvmap-navigator`. kvmap juga butuh Graphify: `uv tool install graphifyy`.
- kvarti: `/plugin marketplace add karsawave/kvarti`, lalu `/plugin install kvarti@kvarti`. Plugin ini sudah berisi agen `kvarti-writer`. Riset pasar dan cek faktanya butuh pencarian web.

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

## Membuat video

```
/kwav video demo laporan bulanan           merekam aplikasi ini
/kwav video tutorial mengirim laporan      video langkah demi langkah untuk pemakainya
/kwav video Shorts soal perbaikan login    video vertikal jadi
/kwav video                                melanjutkan yang ada di videos/
```

kvidi berhenti beberapa kali untuk Anda: di naskah, audio, dan pratinjau. Demo dan tutorial juga berhenti di `demo.yaml`, daftar langkah yang direkam, dan melewati audio kalau tanpa narasi. Subagent tidak bisa bertanya langsung, jadi kwav menampilkan file-nya, bertanya, lalu meneruskan jawaban Anda. kwav tidak pernah menyetujui atas nama Anda, dan satu persetujuan hanya berlaku untuk satu tahap. Kalau file berubah setelah Anda lihat, Anda ditanya lagi.

File-nya ada di `videos/<slug>/`, jadi bisa dilanjutkan di hari lain. Instruksi dan laporan kvidi berbahasa Indonesia. Narasi buatan mengirim naskah ke Google, dan kwav memberi tahu sebelum itu terjadi. Tidak ada yang diunggah.

## Melihat riwayat

```
/kwav riwayat            ringkasan semua laporan yang tersimpan
/kwav riwayat SEC-13     linimasa satu ID temuan
/kwav riwayat src/api    temuan di path yang cocok
```

`/kwav history` sama saja. kvemo membaca laporan di `docs/kwav/` lalu menunjukkan temuan yang terbuka dan sejak kapan, yang diperbaiki, yang muncul lagi, dan penerimaan yang habis dalam 30 hari. kvemo tidak mengaudit dan tidak mengubah apa pun, jadi simpan laporannya: itulah satu-satunya penyimpanannya.

## Melihat dampak perbaikan

```
/kwav peta               kode yang paling banyak dipakai
/kwav peta SEC-13        pemakai kode di sebuah temuan
/kwav peta src/api       pemakai sebuah folder, file, atau simbol
```

`/kwav map` sama saja. kvmap menampilkan kode yang memakai target dan test yang menjangkaunya, jadi Anda tahu apa yang perlu dicek setelah perbaikan. Graphify mengurai kode secara lokal, tanpa LLM, dan tidak ada yang ditulis ke proyek. Panggilan lewat route atau template bisa terlewat: nol pemakai bukan berarti tidak terpakai.

## Menulis artikel

```
/kwav artikel cara kami memangkas laporan jadi 2 detik   dari ide sampai artikel jadi
/kwav artikel perbarui posts/hosting.md                  memperbarui artikel lama
/kwav artikel periksa articles/hosting                   memeriksa sebelum terbit
```

`/kwav article` sama saja. kvarti melihat artikel yang sudah ada di hasil pencarian, lalu mengembalikan brief: rekomendasi, sudut pandang, dan outline. kwav menampilkannya, bertanya, lalu meneruskan jawaban Anda sebelum draf ditulis. Hasilnya ada di `articles/<slug>/`. Bahan yang kurang tetap terlihat sebagai placeholder, dan tidak ada yang diterbitkan. Gaya bahasa dan batas situs Anda ditulis di `.kvarti.json`.

## Agen tanpa subagent

Agen yang tidak bisa menjalankan subagent akan menjalankan skill-nya langsung. Hasilnya sama, hanya output-nya masuk ke percakapan utama. kwav menyebutkan hal ini dalam satu baris.
