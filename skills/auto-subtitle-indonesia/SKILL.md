---
name: auto-subtitle-indonesia
description: Buatkan subtitle Bahasa Indonesia kata-per-kata gaya karaoke yang terbakar di video (tautan online atau unggahan), vertikal 9:16 siap posting Reels/TikTok/Shorts. Transkrip otomatis dengan timestamp per kata.
---

# Auto Subtitle Indonesia — Subtitle Karaoke Terbakar di Video

> Dibuat oleh ./MR . E

Pengguna mengirim tautan video online atau mengunggah berkas video;
skill mentranskrip ucapannya per kata, lalu membakar subtitle Bahasa
Indonesia ke video: kata yang sedang diucapkan menyala kuning, gaya
karaoke yang membuat penonton bertahan. Hasil vertikal 9:16 siap posting.

## Kapan dipakai

- Pengguna mengirim tautan/berkas video dan meminta subtitle, teks
  ucapan, atau caption terbakar.
- Pengguna berkata "kasih subtitle", "auto subtitle", "teks karaoke",
  atau sejenisnya.

## Kebutuhan

- Python 3, ffmpeg (di PATH)
- faster-whisper: `pip install faster-whisper` (model small diunduh
  otomatis sekali, ±500 MB)
- yt-dlp untuk masukan tautan: `pip install yt-dlp`

## Langkah kerja

1. Terima masukan: tautan video online ATAU berkas unggahan.
2. Jalankan dari folder skill ini:

   ```
   python3 scripts/auto_subtitle.py <tautan-atau-berkas> --out hasil.mp4
   ```

   Opsi: `--format original` untuk rasio asli, `--language <kode>` bila
   ucapannya bukan Bahasa Indonesia. Video panjang bisa beberapa menit;
   jalankan di background bila perlu.
3. Verifikasi: satu frame contoh di tengah ucapan — subtitle terbaca,
   kata menyala sesuai ucapan, tidak menutupi wajah/subjek utama.
4. Kirim hasil ke pengguna sebagai lampiran + link download beserta masa
   berlakunya. Sebut jumlah kata/baris subtitle dari keluaran skrip.
5. Catatan jujur: transkrip otomatis bisa salah dengar slang/nama;
   tawarkan perbaikan kata tertentu bila pengguna menemukan yang keliru.

## Batas

- Ucapan sangat pelan/berisik menurunkan akurasi; musik latar keras
  bisa mengganggu deteksi kata.
