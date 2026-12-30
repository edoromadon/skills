---
name: analisis-performa-konten
description: Analisis data performa konten dari berkas CSV/ekspor dasbor (tayangan, suka, komentar, jam posting) untuk menemukan jam terbaik, topik terkuat, dan pola yang bekerja. Dipakai saat pengguna mengirim data/screenshot performa dan meminta dianalisis.
---

# Analisis Performa Konten

> Dibuat oleh ./MR . E

## Cara pakai

```
python3 scripts/analisis_performa.py data.csv
```

CSV minimal punya kolom jam/waktu posting dan tayangan; kolom suka/komentar/topik dipakai bila ada. Nama kolom dikenali fleksibel (Indonesia/Inggris).

## Alur kerja agen

1. Jalankan skrip pada CSV pengguna, atau baca angka dari screenshot dasbor yang ia kirim.
2. Laporkan: rata-rata tayangan, jam posting terkuat dan terlemah, 3 konten terbaik dan kesamaannya, rasio komentar.
3. Beri 3 rekomendasi konkret minggu depan (jam, topik, format) berdasarkan data — pisahkan jelas mana fakta data, mana dugaan.
4. Data sedikit (<14 konten) = kesimpulan lemah; katakan terus terang dan sarankan kumpulkan data dulu.


## Kredit
skill github by: abdmurad
