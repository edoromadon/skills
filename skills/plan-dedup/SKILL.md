---
name: plan-dedup
description: Mengecek rencana topik Reel/TikTok/Shorts terhadap riwayat konten yang sudah terbit, terjadwal, dan draf, agar tidak ada pengulangan topik, hook, atau sudut pandang yang sama dalam periode tertentu; memberi skor kemiripan dan usulan sudut baru. Baca sebelum menyusun kalender konten atau menyetujui topik Reel baru.
---

# Plan Dedup

> Dibuat oleh ./MR . E

Skill untuk menjaga rencana konten video pendek tetap segar: setiap
topik baru dicek terhadap yang sudah pernah dibuat sebelum diproduksi.

## Prinsip

- Yang dibandingkan bukan hanya judul. Topik yang sama dengan judul
  berbeda tetap pengulangan; topik sama dengan sudut, contoh, dan
  janji manfaat yang benar-benar baru bisa jadi seri lanjutan.
- Riwayat yang dicek mencakup tiga lapis: sudah terbit, sudah
  terjadwal/disetujui, dan draf/ide yang pernah diajukan. Pengulangan
  sering terjadi antar-draf, bukan hanya antar-postingan.
- Keputusan akhir tetap di pengguna. Skill ini memberi penilaian dan
  alternatif, bukan melarang topik yang memang sengaja diulang
  (mis. seri, pengingat berkala, atau konten musiman).

## Data riwayat

- Simpan registri topik per akun/platform: tanggal, judul, topik inti,
  hook pembuka, sudut pandang, target penonton, format, kata kunci,
  tautan postingan, dan status (terbit/terjadwal/draf/ditolak).
- Bangun registri awal dari sumber yang tersedia: konektor akun
  pengguna, daftar tautan/judul yang pengguna berikan, kalender konten
  yang sudah ada, atau tangkapan layar daftar postingan.
- Perbarui registri setiap ada topik disetujui, dijadwalkan, terbit,
  atau ditolak, supaya pengecekan berikutnya akurat.
- Data antar-akun tidak dicampur kecuali pengguna memang mengelola
  akun-akun itu sebagai satu seri konten yang sama.

## Cara mengecek topik baru

1. **Normalisasi topik baru:** rumuskan topik inti, hook, sudut,
   janji manfaat, contoh yang akan dipakai, dan formatnya dalam
   satu-dua kalimat.
2. **Cari kemiripan** di registri dalam periode yang disepakati
   (bawaan: 90 hari terakhir + semua yang terjadwal). Bandingkan
   makna, bukan hanya kata yang sama: sinonim, bahasa berbeda, dan
   judul clickbait yang isinya sama tetap terdeteksi.
3. **Beri penilaian:**
   - 🔴 **Duplikat** — topik, sudut, dan janji manfaat sama dengan
     yang sudah ada. Sarankan batal atau ubah total.
   - 🟡 **Mirip** — topik sama, sudut/contoh sebagian baru. Sebutkan
     bagian yang tumpang tindih dan apa yang harus diganti agar segar.
   - 🟢 **Baru** — tidak ada kemiripan berarti dalam periode cek.
   - 🔁 **Seri lanjutan yang sah** — memang kelanjutan yang direncanakan;
     pastikan penomorannya jelas dan isinya tidak mengulang episode lalu.
4. **Tunjukkan bukti:** sebutkan postingan/rencana lama yang mirip
   beserta tanggal dan tautannya, bukan sekadar skor.
5. **Usulkan jalan keluar** untuk yang merah/kuning: sudut baru,
   contoh/kasus berbeda, format berbeda (tutorial → mitos vs fakta,
   cerita → daftar kesalahan), penonton berbeda, atau tunda sampai
   lewat masa jeda yang disepakati.
6. **Catat keputusan** pengguna ke registri, termasuk bila ia tetap
   memilih mengulang dengan alasan tertentu.

## Pengaturan yang disepakati pengguna

- Periode cek dan masa jeda topik yang sama (mis. tidak mengulang
  topik inti dalam 30/60/90 hari, kecuali seri).
- Seberapa ketat: hanya duplikat persis yang ditandai, atau kemiripan
  sudut juga.
- Topik abadi yang boleh diulang berkala (pengingat, musiman,
  konten pilar) dan intervalnya.
- Platform mana saja yang registri-nya digabung (mis. Reel yang sama
  diposting ulang ke TikTok dihitung satu topik, bukan dua).

## Laporan kalender

Saat menyusun kalender konten periode tertentu, laporkan sekaligus:

- Daftar topik yang lolos, yang mirip, dan yang duplikat.
- Pasangan topik yang saling tumpang tindih di dalam kalender itu
  sendiri, bukan hanya terhadap riwayat lama.
- Sebaran pilar topik agar tidak menumpuk di satu tema dalam
  seminggu, beserta usulan pengganti untuk slot yang bermasalah.

## Batasan

- Jangan mengklaim riwayat lengkap bila sumber datanya terbatas;
  sebutkan sejak kapan dan dari mana registri dibangun.
- Jangan menghapus atau mengubah postingan lama; skill ini hanya
  mengecek rencana dan memberi usulan.
- Kemiripan dengan konten kreator lain bukan urusan skill ini,
  kecuali pengguna memintanya secara khusus.
