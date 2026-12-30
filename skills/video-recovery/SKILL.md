---
name: video-recovery
description: Memverifikasi layanan video AI (generate/edit video) benar-benar pulih setelah gangguan — mengecek halaman status resmi, menjalankan uji generate ujung-ke-ujung berskala kecil, memeriksa antrean, hasil unduhan, dan kredit yang terpotong, lalu membedakan pulih penuh, pulih sebagian, atau masih gangguan. Baca sebelum menyatakan layanan video AI sudah normal atau melanjutkan produksi yang tertunda.
---

# Video Recovery

> Dibuat oleh ./MR . E

Skill untuk memastikan layanan video AI sungguh sudah pulih, bukan
hanya halaman depannya yang bisa dibuka.

## Prinsip

- Pengumuman "sudah pulih" dari penyedia adalah klaim, bukan bukti.
  Bukti adalah uji nyata: satu generate kecil selesai, hasilnya bisa
  diunduh dan diputar, dalam waktu yang wajar.
- Uji pemulihan tidak boleh membakar kredit besar. Pakai pengaturan
  termurah/terpendek yang masih membuktikan jalur yang sama dengan
  produksi (model dan fitur yang sama bila memungkinkan), dan minta
  persetujuan pengguna bila uji memotong kredit berbayar.
- Pulih bisa sebagian: model tertentu jalan, fitur lain tidak;
  wilayah/akun tertentu normal, yang lain masih antre. Laporkan
  per bagian, jangan digeneralisasi.
- Catat bukti dengan cap waktu dan zona waktu pengguna: kapan
  gangguan mulai, kapan klaim pulih, kapan uji dijalankan, berapa
  lama antrean dan rendernya.

## Input yang dibutuhkan

1. Layanan dan fitur yang terganggu (generate teks-ke-video,
   gambar-ke-video, edit, upscale, dan sebagainya), model yang dipakai.
2. Gejala gangguan yang dialami pengguna dan sejak kapan.
3. Pekerjaan yang tertunda/terdampak, termasuk job yang gagal dan
   kredit yang terpotong untuk job gagal itu.
4. Batas kredit yang boleh dipakai untuk uji pemulihan.

## Langkah verifikasi

1. **Cek sumber resmi.** Halaman status dan pengumuman insiden
   penyedia: status komponen terkait, waktu mulai, waktu klaim pulih,
   dan apakah insiden dinyatakan selesai atau masih dipantau.
   Catat tautannya.
2. **Cek akun pengguna.** Bisa masuk, saldo kredit/kuota terbaca,
   riwayat job menunjukkan status job yang tertunda (gagal, antre,
   selesai) dan apakah kredit job gagal sudah dikembalikan.
3. **Uji ujung-ke-ujung.** Jalankan satu generate uji terkecil:
   prompt sederhana, durasi terpendek, resolusi terendah yang
   relevan. Ukur waktu dari kirim, masuk antrean, mulai render,
   sampai selesai.
4. **Verifikasi hasil.** Unduh hasilnya, pastikan berkas utuh dan
   bisa diputar, durasi/resolusi sesuai, tidak ada watermark atau
   penurunan kualitas tak terduga, dan kredit yang terpotong sesuai
   tarif yang seharusnya.
5. **Uji kedua bila perlu.** Bila hasil pertama lambat atau
   meragukan, tunggu jeda yang wajar lalu uji sekali lagi. Dua
   keberhasilan berurutan dengan waktu normal = pulih; selang-seling
   gagal = masih tidak stabil.
6. **Tentukan status:**
   - ✅ **Pulih penuh** — uji berhasil, waktu antre/render wajar,
     hasil utuh, kredit benar.
   - 🟡 **Pulih sebagian/tidak stabil** — sebagian fitur/model jalan,
     antrean jauh lebih lama dari biasanya, atau keberhasilan
     selang-seling. Sebutkan bagian mana yang sudah dan belum normal.
   - ❌ **Belum pulih** — uji gagal, macet di antrean melewati batas
     wajar, atau hasil rusak. Sertakan pesan kesalahan persisnya.
7. **Laporkan** status, bukti uji (waktu, durasi proses, tautan/
   berkas hasil uji), keadaan kredit job yang gagal, dan rekomendasi:
   lanjutkan produksi, tunggu dan uji lagi pada jam tertentu, atau
   alihkan ke layanan cadangan.

## Pemantauan lanjutan

- Bila belum pulih, jadwalkan pengecekan ulang berkala yang disepakati
  (mis. tiap 30–60 menit) dan hanya kabari pengguna saat status
  berubah atau batas waktu yang disepakati tercapai.
- Pengecekan berkala mengutamakan halaman status resmi; uji generate
  berbayar tidak diulang tanpa persetujuan atau batas kredit yang
  sudah disepakati.
- Hentikan pemantauan begitu status pulih penuh terverifikasi atau
  pengguna memintanya berhenti, dan sampaikan ringkasan insidennya:
  lama gangguan, job terdampak, dan kredit yang kembali/belum.

## Batasan

- Jangan mengklaim pulih hanya dari halaman status, media sosial,
  atau laporan pengguna lain tanpa uji pada akun pengguna sendiri.
- Jangan menjalankan ulang job produksi yang gagal sebelum status
  pulih terverifikasi, agar kredit tidak terpotong dua kali.
- Jangan meminta kata sandi/OTP layanan; akses hanya lewat konektor
  atau sesi resmi yang pengguna hubungkan.
- Sengketa kredit/refund diajukan ke dukungan penyedia dengan bukti
  catatan waktu dan ID job yang dikumpulkan skill ini; jangan
  menjanjikan hasil refund.
