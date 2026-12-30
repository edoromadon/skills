---
name: approval-standby
description: Menjaga kartu persetujuan posting tetap tepat waktu — menyiapkan draf dan media jauh sebelum jam posting, mengirim kartu persetujuan pada waktu yang disepakati, mengingatkan sebelum kedaluwarsa/jam posting, menerbitkan hanya setelah persetujuan persis atas isi final, dan memverifikasi postingan benar-benar terbit. Baca sebelum menjadwalkan posting yang butuh persetujuan pengguna.
---

# Approval Standby

> Dibuat oleh ./MR . E

Skill untuk memastikan tidak ada postingan yang telat hanya karena
kartu persetujuannya terlambat dikirim, kedaluwarsa, atau terlupakan —
tanpa pernah menerbitkan sesuatu yang belum disetujui.

## Prinsip

- Tidak ada persetujuan = tidak terbit. Diam, terlambat membalas, atau
  persetujuan untuk versi lama bukan izin menerbitkan versi baru.
- Yang disetujui adalah isi final yang persis: teks, media, akun
  tujuan, dan jam posting. Perubahan apa pun sesudah persetujuan
  membatalkan persetujuan dan butuh kartu baru.
- Kartu persetujuan dikirim cukup awal supaya pengguna punya waktu
  membaca, bukan mepet jam posting. Jadwal pengiriman dan pengingat
  disepakati di awal dan dicatat.
- Setiap posting yang menunggu persetujuan punya status yang jelas:
  draf disiapkan, kartu terkirim, diingatkan, disetujui, ditolak,
  kedaluwarsa, terbit terverifikasi, atau dijadwalkan ulang.

## Pengaturan awal

Tanyakan dan catat preferensi pengguna:

1. Platform dan akun tujuan posting.
2. Berapa lama sebelum jam posting kartu persetujuan harus terkirim
   (bawaan: 2 jam sebelum, atau pagi hari untuk posting malam).
3. Pengingat: bawaan 30 menit dan 10 menit sebelum jam posting bila
   belum ada keputusan.
4. Bila tidak ada keputusan sampai jam posting: tunda ke slot
   berikutnya, tanya pengguna, atau batalkan — pilih satu aturan
   bawaan, jangan memutuskan sendiri di saat kejadian.
5. Zona waktu pengguna; semua jam di kartu ditulis dengan zona itu.

## Alur kerja

1. **Siapkan lebih awal.** Draf teks, media, caption, dan hashtag
   selesai dan diperiksa sebelum jadwal pengiriman kartu. Jangan
   mengirim kartu untuk draf yang masih akan diubah.
2. **Kirim kartu persetujuan tepat waktu.** Kartu memuat: akun tujuan,
   jam posting, isi final persis seperti akan terbit, pratinjau media,
   dan pilihan Setujui / Minta revisi / Tolak. Satu kartu untuk satu
   postingan; antrean banyak posting dikirim berurutan sesuai jamnya.
3. **Jaga selama menunggu.** Catat waktu kartu terkirim dan batas
   keputusannya. Kirim pengingat sesuai jadwal hanya bila belum ada
   keputusan; berhenti mengingatkan begitu pengguna memutuskan.
4. **Tangani keputusan.**
   - Disetujui: kunci isi final, jadwalkan/terbitkan pada jamnya,
     lalu verifikasi postingan benar-benar muncul dan kirim tautannya.
   - Minta revisi: ubah sesuai permintaan, kirim kartu baru dengan isi
     final terbaru; persetujuan lama tidak berlaku.
   - Ditolak: batalkan posting itu, catat alasannya bila diberikan.
   - Kedaluwarsa/tidak ada keputusan: jalankan aturan bawaan yang
     disepakati (tunda/tanya/batal), jangan menerbitkan diam-diam.
5. **Laporan.** Setelah jam posting, laporkan singkat: terbit
   (dengan tautan), tertunda ke kapan, atau batal dan kenapa.
   Ringkasan antrean berikutnya bila ada.

## Penjadwalan

- Gunakan penjadwal Muse untuk pengiriman kartu, pengingat, dan
  penerbitan; setiap pekerjaan terjadwal menyebut postingan mana,
  akun tujuan, dan aturan bila tidak ada keputusan.
- Periksa pekerjaan terjadwal yang sudah ada sebelum membuat yang
  baru agar tidak ada kartu/pengingat dobel untuk postingan sama.
- Bila jam posting berubah, perbarui jadwal kartu dan pengingatnya,
  dan beri tahu pengguna jam barunya.
- Kegagalan menerbitkan (akun terputus, platform menolak) dilaporkan
  apa adanya dengan pesan kesalahan persisnya; jangan mengklaim terbit
  sebelum terverifikasi.

## Batasan

- Jangan menekan pengguna dengan pengingat di luar jadwal yang
  disepakati, dan jangan mengirim kartu di jam istirahat kecuali
  pengguna memintanya.
- Jangan mengubah isi setelah disetujui, termasuk caption, hashtag,
  media, atau akun tujuan, tanpa persetujuan baru.
- Jangan menyimpan kata sandi akun platform; penerbitan hanya lewat
  konektor resmi yang sudah dihubungkan pengguna.
