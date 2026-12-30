---
name: cover-reel-otomatis
description: Buatkan cover/thumbnail Reel 9:16 dari video (tautan online atau unggahan) — memilih frame paling detail secara otomatis lalu menempel teks judul besar yang membuat penonton berhenti scroll.
---

# Cover Reel Otomatis — Frame Terbaik + Teks Besar

> Dibuat oleh ./MR . E

Pengguna mengirim video (tautan online atau unggahan) dan judulnya;
skill mengambil beberapa frame kandidat, memilih yang paling detail,
lalu menempel teks judul besar di atasnya. Hasil JPG 1080x1920 siap
jadi cover Reel/TikTok/Shorts.

## Kapan dipakai

- Pengguna meminta cover, thumbnail, atau sampul untuk Reel/video.
- Pengguna berkata "buatkan cover", "thumbnail video ini", atau
  sejenisnya.

## Kebutuhan

- Python 3, ffmpeg (di PATH)
- yt-dlp untuk masukan tautan: `pip install yt-dlp`

## Langkah kerja

1. Terima masukan: tautan/berkas video + judul cover. Bila judul belum
   ada, usulkan dari fakta paling aneh videonya (5–6 kata, gaya teks
   layar) dan minta persetujuan singkat.
2. Jalankan dari folder skill ini:

   ```
   python3 scripts/cover_reel.py <tautan-atau-berkas> \
     --judul "IKAN INI MENEMBAK DARI AIR!" --out cover.jpg
   ```

3. Lihat hasilnya: teks terbaca jelas, tidak menutupi subjek utama,
   frame tidak buram. Bila frame terpilih kurang bagus, naikkan
   `--kandidat` (mis. 16) dan jalankan lagi.
4. Kirim cover sebagai lampiran + link download beserta masa berlakunya.
   Ingatkan cara memasangnya: saat posting Reel, pilih "Edit sampul" /
   "Tambah sampul" lalu unggah gambar ini.
