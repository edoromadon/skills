---
name: youtube-clipper-subtitle
description: Membuat klip pendek (Shorts/Reels/TikTok) dari video YouTube atau file video milik pengguna, lengkap dengan subtitle terbakar (burn-in) yang sinkron, terjemahan bila diminta, format vertikal 9:16, serta judul/caption/hashtag. Baca sebelum memotong video, membuat subtitle, atau menerjemahkan klip apa pun.
---

# YouTube Clipper (Subtitle)

> Dibuat oleh ./MR . E

Skill untuk mengubah video panjang menjadi klip pendek siap posting
dengan subtitle yang rapi dan sinkron.

## Prinsip

- Utamakan video milik pengguna sendiri, berlisensi, public domain,
  atau penggunaan transformatif yang wajar. Jangan mengunduh dan
  mengunggah ulang video utuh milik orang lain; klip harus pendek,
  diberi konteks/nilai tambah, dan sumbernya dicantumkan bila perlu.
- File video yang diupload pengguna adalah sumber paling aman.
  Link YouTube dipakai untuk membaca metadata/caption resmi dan
  menentukan timestamp; pengunduhan media hanya bila pengguna berhak
  atas video itu dan caranya tidak melanggar ketentuan platform.
- Subtitle harus sinkron dengan ucapan, bukan sekadar tempelan.
  Periksa hasil akhir secara visual (frame contoh) dan dengarkan/
  cocokkan timestamp sebelum menyerahkan.
- Jangan mengarang isi ucapan. Bagian yang tidak jelas ditandai
  `[tidak jelas]`, bukan ditebak.

## Input yang dibutuhkan

Tanyakan yang belum jelas, secukupnya dalam satu pesan:

1. Sumber: link YouTube atau file video upload.
2. Bagian mana: timestamp mulai–selesai, atau minta dicarikan momen
   paling menarik (hook kuat di 3 detik pertama).
3. Durasi target: mis. 30–60 detik untuk Shorts/Reels/TikTok.
4. Bahasa subtitle: bahasa asli, Indonesia, Inggris, atau dua bahasa.
5. Gaya subtitle: standar di bawah, besar di tengah, atau karaoke
   (kata yang sedang diucapkan disorot).
6. Format: vertikal 9:16 (1080×1920), persegi 1:1, atau asli 16:9.

## Alur kerja

1. **Periksa sumber.** Baca judul, durasi, dan caption resmi bila ada.
   Catat bahasa ucapan dan kualitas audio.
2. **Pilih momen.** Bila pengguna tidak memberi timestamp, usulkan
   3–5 kandidat klip dengan alasan singkat (hook, punchline, informasi
   padat) dan biarkan pengguna memilih, kecuali ia menyerahkan pilihan.
3. **Potong klip.** Gunakan ffmpeg dengan re-encode agar potongan
   akurat di batas frame dan audio tidak bergeser. Simpan file sumber
   dan klip mentah terpisah dari hasil akhir.
4. **Transkripsi.** Urutan pilihan: caption resmi yang sesuai →
   transkripsi otomatis lokal (Whisper) → koreksi manual nama/istilah.
   Hasilkan segmen bertimestamp per frasa pendek (maks ±7 kata/baris,
   maks 2 baris tampil).
5. **Terjemahan (bila diminta).** Terjemahkan per segmen menjaga
   timestamp; utamakan makna dan keterbacaan cepat, bukan kata-per-kata.
   Nama orang/tempat dan istilah teknis dipertahankan.
6. **Subtitle terbakar.** Buat file ASS (atau SRT untuk subtitle lepas)
   dengan gaya yang dipilih: font tebal terbaca di HP, outline/shadow,
   posisi aman dari UI Shorts/Reels/TikTok (jangan tertutup tombol
   kanan dan caption bawah). Gaya karaoke memakai timing per kata.
7. **Reframe vertikal.** Untuk 9:16: crop mengikuti subjek pembicara
   bila memungkinkan, atau latar blur dari video asli untuk talking
   head statis. Jangan memotong wajah/teks penting.
8. **Render dan verifikasi.** Render MP4 (H.264 + AAC), lalu periksa:
   durasi sesuai target, resolusi benar, subtitle muncul sinkron di
   awal/tengah/akhir, audio jelas, tidak ada frame hitam/beku.
   Ambil frame contoh untuk memastikan subtitle terbaca.
9. **Paket serah.** Serahkan dalam satu pesan: video klip siap posting,
   file SRT/ASS terpisah, transkrip, serta usulan judul, caption, dan
   hashtag. Sebutkan timestamp sumber dan bahasa subtitle.

## Alat

- ffmpeg untuk potong, crop/reframe, burn-in subtitle, dan render.
  Periksa ketersediaannya sebelum mulai.
- Whisper (lokal) untuk transkripsi bila caption resmi tidak ada.
  Pasang di workspace pengguna bila belum tersedia, jangan mengubah
  sistem secara permanen tanpa izin.
- Caption resmi YouTube lebih diutamakan daripada transkripsi otomatis
  karena biasanya lebih akurat.

## Kualitas subtitle

- Maksimal 2 baris, ±42 karakter per baris, tampil minimal ±1 detik.
- Pecah baris di batas frasa alami, bukan di tengah nama/istilah.
- Kapitalisasi dan tanda baca seperlunya; jangan semua huruf kapital
  kecuali gaya karaoke yang diminta.
- Angka dan satuan ditulis jelas; nama pembicara hanya bila berganti
  dan membingungkan tanpa label.
- Periksa ejaan nama orang, tempat, dan istilah dari konteks video.

## Batasan

- Jangan membuat klip yang menyesatkan: memotong konteks sampai makna
  ucapan berubah, atau subtitle yang tidak sesuai ucapan.
- Jangan menghapus watermark/kredit pemilik video.
- Bila audio terlalu rusak untuk ditranskrip dengan yakin, katakan
  sejujurnya dan tawarkan subtitle manual dari teks pengguna.
