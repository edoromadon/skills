---
name: auto-clipper
description: Potong video YouTube jadi klip viral vertikal 9:16 dengan teks transkrip terbakar dan skor potensi viral persen per klip. Pengguna cukup mengirim tautan YouTube; skill mengunduh, mentranskrip per kata, memilih 3-5 momen viral, menilai skor viralnya, dan menyiapkan caption posting.
---

# Auto Clipper — Potong Video YouTube Jadi Klip Viral

> Dibuat oleh ./MR . E

Skill buatan bersama tuan murad dan Muse (6 Des 2026; skor viral % ditambah
27 Des 2026 atas pilihan tuan murad). Pengguna cukup mengirim tautan YouTube;
skill ini mengunduh video, membuat transkrip, memilih momen yang berpotensi
viral, memberi skor potensi viral (%) pada tiap klip, memotongnya menjadi klip
vertikal 9:16 dengan teks transkrip terbakar di video, dan menyiapkan caption
posting. Skor hanya tampil di laporan hasil, tidak dibakar ke dalam video.

## Kapan dipakai

- Pengguna mengirim tautan YouTube dan meminta klip/clipper/potong video.
- Pengguna berkata "clipper", "buatkan klip", "potong video ini", atau sejenisnya.

## Alat (sudah terpasang)

- Venv: `~/workspace/tools/clipper-venv/` (yt-dlp, faster-whisper)
- ffmpeg sistem
- Skrip skill: `~/workspace/custom-skills/auto-clipper/scripts/` — jalankan
  dengan python venv agar faster-whisper terbaca:
  `~/workspace/tools/clipper-venv/bin/python <skrip> ...`
  - `transcribe.py <url> <work_dir>` — unduh video (maks 720p), ekstrak audio,
    transkrip dengan timestamp per kata → `transcript.json` + `transcript.txt`
  - `make_clip.py <work_dir> <clip_spec.json> <out.mp4>` — potong satu klip,
    jadikan vertikal 1080x1920 (latar blur), bakar caption 3 kata per tampil
    + judul hook 3 detik pertama. clip_spec: `{"start": detik, "end": detik, "title": "judul"}`
  - `viral_score.py <kandidat.json>` — hitung skor potensi viral % tiap
    kandidat dari nilai 0–10 tujuh komponen (lihat rubrik di bawah); hasil
    JSON terurut dari skor tertinggi. Jalankan dengan python biasa.

## Langkah kerja

1. Buat folder kerja: `~/workspace/clipper/<slug-video>/`.
2. Jalankan transcribe.py dengan tautan dari pengguna. Tunggu sampai selesai
   (video panjang bisa beberapa menit; jalankan di background bila perlu).
3. Baca `transcript.txt`. Kumpulkan dulu 6–10 momen kandidat berpotensi viral:
   - Hook kuat di 3 detik pertama (kalimat mengejutkan, pertanyaan, angka besar)
   - Emosi: lucu, haru, marah, takjub, kontroversial
   - Kutipan yang bisa berdiri sendiri tanpa konteks video penuh
   - Cerita mini yang utuh (awal–tengah–akhir) dalam 20–60 detik
   - Hindari bagian yang menyebut "seperti yang saya bilang tadi" tanpa konteks
   Setiap kandidat: mulai tepat di awal kalimat hook, akhiri di akhir kalimat
   penutupnya. Beri judul hook 5–7 kata.
   Lalu nilai tiap kandidat 0–10 pada tujuh komponen rubrik skor viral,
   tulis ke `kandidat.json` di folder kerja, jalankan `viral_score.py`,
   dan ambil 3–5 kandidat berskor tertinggi untuk dipotong. Bila skor
   tertinggi pun di bawah 55%, sampaikan apa adanya bahwa video ini lemah
   untuk di-clip dan tawarkan tetap memotong yang terbaik atau ganti video.

## Rubrik skor potensi viral (%)

Nilai tiap komponen 0–10 (10 = luar biasa, 5 = biasa saja, 0 = tidak ada).
Skor akhir dihitung `viral_score.py`: jumlah (nilai/10 × bobot), skala 0–100%.

| Komponen | Bobot | Yang dinilai |
|---|---|---|
| hook | 25 | 3 detik pertama langsung mengejutkan/memancing penasaran |
| emosi | 20 | lucu, haru, marah, takjub, atau kontroversial terasa kuat |
| mandiri | 15 | paham tanpa menonton video penuhnya |
| cerita | 15 | awal–tengah–akhir utuh, ada payoff di ujung |
| shareable | 10 | kutipan memancing komentar, tag teman, atau share |
| durasi | 10 | 20–60 detik, ritme rapat, tidak ada jeda mati |
| kejelasan | 5 | suara jernih, transkrip akurat, teks mudah dibaca |

Label: 85–100% sangat tinggi, 70–84% tinggi, 55–69% sedang, di bawah 55% rendah.
Kalibrasi jujur: skor di atas 92% jarang sekali; jangan semua klip 90%+.
Skor adalah estimasi untuk membandingkan kandidat dalam satu video dan
menentukan urutan posting, bukan jaminan jumlah penonton.

4. Untuk tiap momen terpilih, tulis clip_spec.json lalu jalankan make_clip.py.
   Hasil: `klip-1.mp4`, `klip-2.mp4`, dst. di folder kerja.
5. Verifikasi tiap klip dengan ffprobe (durasi, 1080x1920) dan satu frame
   contoh untuk memastikan caption terbaca.
6. Kirim klip ke pengguna sebagai lampiran, terurut dari skor viral tertinggi
   (klip berskor tertinggi disarankan posting duluan), masing-masing dengan:
   - Judul hook + **skor potensi viral %** + labelnya (mis. "87% — sangat tinggi")
   - Rentang waktu asal (menit:detik) dan durasi klip
   - Alasan singkat skornya: 2–3 komponen terkuat dan, bila ada, kelemahannya
   - Caption posting siap salin (format tuan murad bila untuk FB Pro:
     kalimat fakta Inggris + pertanyaan Indonesia + baris Bintang + hashtag)
   Awali laporan dengan satu baris ringkas urutan skor semua klip, mis.
   "Skor viral: Klip 1 87% · Klip 2 78% · Klip 3 71% — posting Klip 1 duluan."
7. Ingatkan: klip dari video orang lain adalah konten repost — untuk monetisasi
   FB Pro, tambahkan nilai tambah (narasi/komentar sendiri) agar tidak dianggap
   konten tidak orisinal; klip dari video milik pengguna sendiri aman.

## Aturan

- Jangan mengarang isi transkrip; momen dipilih hanya dari transkrip asli.
- Bila video tidak bisa diunduh (privat/dibatasi), laporkan apa adanya dan
  minta tautan lain.
- Bila transkrip kosong (video tanpa suara bicara), laporkan dan tawarkan
  potong berdasarkan adegan visual saja.
- Durasi klip 20–60 detik; jangan memotong di tengah kata.
- Bahasa caption mengikuti bahasa video; judul hook boleh Indonesia.
- Skor viral % selalu dihitung lewat `viral_score.py` dari nilai komponen,
  bukan dikarang langsung sebagai angka akhir. Jangan menaikkan nilai
  komponen demi menyenangkan pengguna; skor rendah disampaikan apa adanya.
- Skor tidak dibakar ke dalam video dan tidak ditulis di caption posting —
  itu bahan keputusan pengguna, bukan konsumsi penonton.
