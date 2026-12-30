---
name: riset-topik-viral
description: Usulkan topik video fakta unik yang belum pernah dibuat, dengan cek dobel terhadap arsip topik lama. Beri daftar topik baru lengkap dengan fakta paling anehnya, hook kasar, dan alasan berpotensi ramai.
---

# Riset Topik Viral — Topik Fakta Unik yang Belum Pernah Dibuat

> Dibuat oleh ./MR . E

Skill ini menjaga stok topik kreator tetap segar: mengusulkan topik fakta
unik baru dan memastikan tidak ada yang mengulang topik yang sudah pernah
dibuat, karena konten yang mirip dan berulang tidak menarik lagi.

## Kapan dipakai

- Pengguna meminta ide topik, topik baru, stok konten, atau rencana
  topik beberapa hari.
- Pengguna berkata "topik apa lagi", "ide Reel besok", "stok topik",
  atau sejenisnya.

## Arsip topik

- Arsip disimpan di `topik-arsip.txt` di folder kerja pengguna: satu
  topik per baris, ditambah setiap kali topik selesai dibuat/diposting.
- Sebelum mengusulkan, baca arsipnya. Cek dobel bisa dibantu skrip:

  ```
  python3 scripts/cek_topik.py topik-arsip.txt "capung" "hiu greenland"
  ```

  Skrip menandai tiap kandidat: BARU atau PERNAH (beserta baris arsip
  yang mirip). Kemiripan dekat (mis. "kura-kura" vs "kura kura laut")
  tetap dianggap pernah — variasikan sudutnya jauh atau ganti topik.

## Yang dihasilkan

Daftar 5–10 topik baru, tiap topik berisi:

1. **Nama topik** + kategori (hewan, alam, tubuh manusia, luar angkasa,
   benda sehari-hari).
2. **Fakta paling anehnya** dalam satu kalimat, terverifikasi; bila ragu
   pada angka, kualifikasi ("sampai", "bisa mencapai").
3. **Hook kasar** gaya teks layar 5–6 kata kapital.
4. **Alasan berpotensi ramai**: visualnya mengejutkan, angkanya ekstrem,
   dekat dengan hidup penonton, atau memancing perdebatan komentar.

Urutkan dari yang paling kuat. Tandai 1–2 topik "jagoan hari ini".

## Aturan

- Jangan usulkan topik yang sudah ada di arsip atau sangat mirip.
- Hindari tema jenuh yang sudah terlalu sering dibuat kreator lain
  kecuali sudutnya benar-benar baru.
- Setelah pengguna memilih dan topik dibuat, tambahkan topik itu ke
  `topik-arsip.txt` supaya tidak terulang.
- Campur kategori supaya seri tidak monoton: jangan 5 hewan berturut-turut.
