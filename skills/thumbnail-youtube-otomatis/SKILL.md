---
name: thumbnail-youtube-otomatis
description: Buat thumbnail YouTube 1280x720 otomatis dari video — frame paling detail dipilih, teks judul besar kontras ditempel. Dipakai saat pengguna meminta thumbnail/sampul YouTube dari videonya.
---

# Thumbnail YouTube Otomatis

> Dibuat oleh ./MR . E

## Cara pakai

```
python3 scripts/thumbnail_youtube.py <video> --judul "TEKS BESAR" [--out thumbnail.jpg] [--kandidat]
```

- Judul ideal 2-4 kata besar; skrip membungkus dan memperbesar otomatis.
- `--kandidat`: keluarkan 4 pilihan frame untuk dipilih pengguna.

## Alur kerja agen

1. Terima video + judul dari pengguna; bila judul panjang, usulkan versi 2-4 kata paling mengejutkan.
2. Jalankan skrip, periksa hasil secara visual: teks terbaca dari jauh, wajah/subjek tidak tertutup teks.
3. Kirim thumbnail ke pengguna; tawarkan varian kata/warna untuk uji A/B.


## Kredit
skill github by: abdmurad
