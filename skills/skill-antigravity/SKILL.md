---
name: skill-antigravity
description: Memanggil Google Antigravity CLI (agy) sebagai pekerja coding kedua atau pemberi pendapat kedua — memeriksa instalasi dan login, menyusun prompt tugas yang mandiri, menjalankan dalam mode aman/sandbox, dan meninjau hasilnya sebelum dipakai. Baca sebelum mendelegasikan tugas coding ke Antigravity.
---

# Skill Antigravity

> Dibuat oleh ./MR . E

Skill untuk memakai Google Antigravity CLI (`agy`) dari dalam agent:
delegasi tugas coding, pendapat kedua atas rencana/kode, atau
pengerjaan paralel di folder terpisah.

## Prinsip

- Antigravity adalah pekerja kedua, bukan pengganti peninjauan.
  Hasilnya selalu diperiksa (diff, tes, perilaku) sebelum diterima.
- Login dan kuota mengikuti akun Google pengguna sendiri, lewat alur
  OAuth resmi `agy`. Kata sandi/token tidak pernah lewat chat.
- Jangan memakai mode melewati semua persetujuan
  (`--dangerously-skip-permissions`) untuk tugas yang menyentuh
  berkas penting, kredensial, atau jaringan; gunakan mode sandbox
  atau persetujuan manual.
- Tugas yang didelegasikan harus mandiri: konteks, berkas terkait,
  batasan, dan definisi selesai ditulis di prompt, karena `agy`
  tidak melihat percakapan ini.

## Alur kerja

1. **Periksa kesiapan.** Pastikan `agy` terpasang (`agy --version`)
   dan sudah login. Bila belum terpasang, pandu pengguna memasang
   dari sumber resmi Google; bila belum login, pengguna menyelesaikan
   OAuth sendiri.
2. **Susun prompt tugas.** Tujuan, konteks proyek, berkas yang boleh
   diubah, yang tidak boleh disentuh, gaya/standar yang diikuti, dan
   cara membuktikan selesai (tes/perintah yang harus lolos).
3. **Jalankan dengan batas jelas.** Folder kerja tertentu, mode
   sandbox untuk eksplorasi, batas waktu wajar. Satu tugas satu
   pemanggilan; tugas besar dipecah.
4. **Tinjau hasil.** Baca diff dan laporan `agy`, jalankan tes
   proyek, periksa tidak ada berkas/rahasia yang ikut berubah.
   Terima, minta perbaikan dengan prompt lanjutan, atau tolak dengan
   alasan — keputusan akhir di agent utama/pengguna.
5. **Laporkan.** Ringkasan apa yang dikerjakan Antigravity, hasil
   peninjauan, dan langkah berikutnya, tanpa mengklaim pekerjaan
   yang belum terverifikasi.

## Batasan

- Jangan mendelegasikan tugas yang membutuhkan kredensial pengguna,
  akses akun pribadi, atau keputusan yang harus diambil pengguna.
- Jangan menjalankan perintah destruktif dari keluaran `agy` tanpa
  memeriksanya terlebih dahulu.
- Bila `agy` tidak tersedia atau kuota habis, kerjakan tugasnya
  langsung dan laporkan apa adanya.
