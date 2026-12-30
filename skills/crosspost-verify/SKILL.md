---
name: crosspost-verify
description: Memverifikasi Reel Instagram benar-benar sampai dan tampil di Facebook (Page/profil tujuan) setelah crosspost — mencocokkan caption, durasi, sampul, dan waktu terbit, membedakan status sampai/menunggu/gagal/duplikat/salah akun, serta memandu perbaikan pengaturan crosspost bila tidak sampai. Baca sebelum menyatakan crosspost berhasil atau mengunggah ulang Reel ke Facebook.
---

# Crosspost Verify

> Dibuat oleh ./MR . E

Skill untuk memastikan Reel Instagram yang di-crosspost benar-benar
muncul di Facebook, bukan sekadar mengasumsikan tombol bagikan bekerja.

## Prinsip

- Crosspost dianggap berhasil hanya bila postingan Facebook-nya
  ditemukan dan cocok dengan Reel sumbernya. "Sudah menekan bagikan"
  bukan bukti sampai.
- Jangan mengunggah ulang secara manual sebelum yakin versi crosspost
  tidak akan muncul, supaya tidak ada postingan dobel di Facebook.
- Verifikasi memakai konektor resmi akun pengguna (Instagram/Facebook)
  atau tautan publik. Jangan meminta kata sandi/OTP.
- Catat setiap verifikasi: Reel sumber, tujuan Facebook, waktu cek,
  status, dan tautan Facebook bila ditemukan.

## Input yang dibutuhkan

1. Reel sumber: tautan Instagram atau waktu terbit + caption-nya.
2. Tujuan Facebook yang diharapkan: nama Page atau profil.
3. Kapan Reel diterbitkan dan apakah opsi bagikan ke Facebook
   diaktifkan saat posting.
4. Batas waktu tunggu yang disepakati sebelum dinyatakan gagal
   (bawaan: cek segera, lalu 15 menit, lalu 60 menit setelah terbit).

## Cara memverifikasi

1. **Identifikasi sumber.** Catat akun Instagram, waktu terbit,
   caption, durasi, sampul/thumbnail, dan audio Reel sumber.
2. **Cari di tujuan.** Periksa postingan/Reel terbaru di Page/profil
   Facebook tujuan dalam jendela waktu sesudah Reel terbit.
3. **Cocokkan.** Samakan caption (boleh terpotong di Facebook),
   durasi, sampul, dan isi video. Judul/caption mirip saja tidak
   cukup bila ada beberapa Reel serupa.
4. **Tentukan status:**
   - ✅ **Sampai** — ditemukan dan cocok. Laporkan tautan Facebook
     dan selisih waktu dari terbit di Instagram.
   - ⏳ **Menunggu** — belum ditemukan tetapi masih dalam batas
     waktu tunggu. Jadwalkan cek berikutnya, jangan unggah ulang.
   - ❌ **Tidak sampai** — lewat batas tunggu dan tidak ditemukan.
     Lanjut ke pemecahan masalah di bawah.
   - 👯 **Duplikat** — ditemukan lebih dari satu salinan. Laporkan
     semua tautannya dan tanyakan mana yang dipertahankan; jangan
     menghapus tanpa persetujuan pengguna.
   - ⚠️ **Salah akun/terbatas** — muncul di Page/profil lain, atau
     tampil dengan pembatasan (audio dibisukan, wilayah, usia).
     Laporkan persis keadaannya.
5. **Laporkan** status, bukti kecocokan, dan langkah berikutnya dalam
   satu pesan singkat.

## Bila tidak sampai

Periksa berurutan, dari yang paling sering jadi penyebab:

1. Akun Instagram dan Facebook tujuan benar-benar terhubung di
   Accounts Centre yang sama, dan tujuan bagikannya Page/profil
   yang dimaksud, bukan akun lain.
2. Opsi bagikan Reel ke Facebook aktif untuk postingan itu
   (pengaturan bawaan bisa berubah setelah aplikasi diperbarui).
3. Jenis akun Instagram (kreator/bisnis) dan izin Page masih berlaku;
   tidak ada pembatasan akun di kedua platform.
4. Audio berlisensi yang boleh di Instagram tetapi dibatasi di
   Facebook, atau sebaliknya.
5. Reel berupa trial/uji coba, arsip, atau audiens terbatas yang
   memang tidak di-crosspost.

Setelah penyebabnya jelas, tawarkan pilihan: perbaiki pengaturan lalu
coba Reel berikutnya, bagikan ulang dari Instagram bila opsinya masih
ada, atau unggah manual ke Facebook dengan persetujuan pengguna dan
penanda agar tidak dobel bila versi crosspost muncul belakangan.

## Pemantauan berkala

- Bila pengguna memposting Reel rutin, jadwalkan verifikasi otomatis
  sesudah tiap jam posting yang disepakati, dan hanya laporkan yang
  bermasalah plus ringkasan yang berhasil.
- Simpan riwayat verifikasi per akun agar pola kegagalan terlihat
  (mis. selalu gagal pada audio tertentu atau jam tertentu).
- Berhenti memantau postingan yang sudah berstatus sampai, duplikat
  yang sudah diputuskan, atau batal.

## Batasan

- Jangan mengubah pengaturan akun, menghapus postingan, atau
  mengunggah ulang tanpa persetujuan pengguna.
- Jangan menyatakan gagal sebelum batas waktu tunggu lewat, dan
  jangan menyatakan berhasil tanpa menemukan postingannya.
- Bila konektor akun belum terhubung, minta pengguna menghubungkannya
  lewat alur resmi atau berikan tautan publik untuk dicek manual.
