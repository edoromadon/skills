---
name: bersih-video-otomatis
description: Membersihkan video secara otomatis dengan memotong/menyusutkan bagian hening dan menjernihkan volume memakai FFmpeg — deteksi hening, margin napas alami, normalisasi loudness dua tahap ke target platform (mis. -14 LUFS), dan verifikasi hasil. Baca sebelum mengedit video bicara/Reel yang banyak jeda kosong atau volumenya tidak rata.
---

# Bersih Video Otomatis

> Dibuat oleh ./MR . E

Skill untuk merapikan video bicara: jeda hening dipotong, volume
dijernihkan dan diratakan, tanpa mengubah isi omongan.

## Prinsip

- Berkas asli tidak pernah ditimpa. Hasil ditulis sebagai berkas baru
  dengan nama jelas (mis. `nama_bersih.mp4`).
- Jeda alami untuk bernapas dan penekanan tidak dibuang habis:
  sisakan margin di sekitar potongan (bawaan 0,25–0,4 detik) agar
  hasil tidak terdengar terburu-buru atau memotong awal kata.
- Volume dijernihkan dengan pengukuran, bukan tebakan: ukur loudness
  awal, normalisasi, lalu ukur lagi hasil akhirnya dan laporkan
  angka sebelum/sesudahnya.
- Bagian yang sengaja hening atau bermusik (intro, jeda dramatis,
  B-roll) tidak dipotong tanpa persetujuan pengguna.

## Pengaturan yang ditanyakan/dipakai sebagai bawaan

1. Tujuan platform: Reel/TikTok/Shorts/YouTube memakai target
   -14 LUFS, true peak -1 dBTP, kecuali pengguna minta lain.
2. Gaya potong: rapat (jeda disisakan ±0,2 detik), alami (±0,35
   detik, bawaan), atau longgar (±0,6 detik); atau jeda panjang
   disusutkan saja, bukan dibuang seluruhnya.
3. Ambang hening disesuaikan dengan tingkat noise rekaman, bukan
   angka mati: rekaman berisik butuh ambang lebih tinggi agar desis
   tidak dianggap suara, rekaman pelan dinormalisasi dulu sebelum
   deteksi agar ambang bermakna.
4. Apakah kata pengisi (eee, hmm) ikut dibuang — hanya bila pengguna
   memintanya, karena butuh transkripsi dan risikonya memotong kata.

## Alur kerja

1. **Periksa berkas.** Durasi, resolusi, codec, kanal audio, dan
   loudness awal dengan ffprobe/ffmpeg. Pastikan ada trek audio;
   video tanpa suara dilaporkan, bukan diproses membabi buta.
2. **Ratakan dulu bila perlu.** Bila volume rekaman sangat pelan atau
   naik-turun, lakukan penyesuaian awal secukupnya supaya deteksi
   hening akurat.
3. **Deteksi hening.** Gunakan `silencedetect` FFmpeg dengan ambang
   dan durasi minimum yang sesuai (bawaan: hening ≥0,7 detik).
   Hasilkan daftar potongan: berapa segmen dibuang/disusutkan dan
   berapa detik yang dihemat.
4. **Tampilkan rencana bila potongannya banyak/agresif.** Untuk
   video panjang atau gaya rapat, tunjukkan ringkasan rencana
   (durasi awal → perkiraan akhir, jumlah potongan) sebelum render.
5. **Render.** Potong video+audio bersamaan agar sinkron, dengan
   margin napas di tiap sambungan dan fade audio sangat pendek di
   titik potong untuk menghindari bunyi klik. Pertahankan resolusi,
   fps, dan rasio asli kecuali pengguna minta diubah.
6. **Jernihkan volume.** Normalisasi loudness dua tahap (EBU R128,
   filter `loudnorm`): tahap pertama mengukur, tahap kedua menerapkan
   dengan nilai terukur ke target platform. Hindari kompresi berat
   yang mengubah karakter suara; limiter hanya untuk puncak sesaat.
   Bila diminta, tambahkan pengurangan noise ringan dan periksa
   hasilnya tidak membuat suara seperti di dalam air.
7. **Verifikasi.** Ukur loudness dan true peak hasil akhir, periksa
   durasi, sinkronisasi bibir/suara di beberapa titik sambungan,
   dan tidak ada kata yang terpotong di awal/akhir segmen. Bila ada
   sambungan yang kasar, perbaiki marginnya dan render ulang bagian
   itu.
8. **Serahkan.** Berkas hasil, laporan singkat: durasi awal → akhir
   (detik dan persen dihemat), jumlah potongan, loudness
   sebelum → sesudah, dan pengaturan yang dipakai.

## Batch

- Banyak berkas diproses dengan pengaturan yang sama, dilaporkan per
  berkas, dan kegagalan satu berkas tidak menghentikan yang lain.
- Nama hasil konsisten dan tidak menimpa berkas mana pun; berkas
  antara dibersihkan setelah selesai.

## Batasan

- Jangan memotong bagian bermusik, tepuk tangan, atau suara suasana
  yang memang isi video, kecuali pengguna memintanya.
- Jangan menaikkan volume sampai clipping; target loudness dan true
  peak platform adalah batasnya.
- Video milik orang lain hanya dibersihkan bila pengguna berhak
  mengeditnya; skill ini tidak menghapus watermark/kredit.
