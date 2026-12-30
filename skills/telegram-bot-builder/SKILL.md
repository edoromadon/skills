---
name: telegram-bot-builder
description: Membuat, menambah fitur, dan memperbaiki script bot Telegram (Node.js atau Python), termasuk menu tombol, perintah, alur bertahap, data multi-user yang terpisah per pengguna, penyimpanan, pengujian, dan panduan deploy ke panel/VPS. Baca sebelum membuat atau mengubah script bot Telegram apa pun.
---

# Telegram Bot Builder

> Dibuat oleh ./MR . E

Skill untuk membangun script bot Telegram yang rapi, aman, dan gampang
dirawat, mengikuti stack yang sudah dipakai pengguna bila ada.

## Prinsip

- Ikuti struktur proyek pengguna yang sudah ada; jangan memaksa ganti
  library atau menulis ulang semuanya kalau cukup menambah modul.
- Fitur baru masuk sebagai modul terpisah bila bot sudah besar, dengan
  titik integrasi sekecil mungkin di file utama.
- Satu pengguna = satu data. Semua state, kuota, dan file data dipisah
  berdasarkan ID Telegram pengguna, tidak pernah dicampur antar-pengguna.
- Token bot, password, OTP, dan cookie sesi tidak pernah lewat chat,
  tidak ditulis di kode, dan tidak ikut di file yang dibagikan.
  Token dibaca dari config lokal / environment variable milik pengguna.
- Bot tidak meminta password akun layanan lain dari pengguna, tidak
  login ke akun pengguna, dan tidak melakukan engagement palsu
  (auto-follow, auto-view, auto-like, spam) atau mengakali CAPTCHA/batas
  platform. Untuk kebutuhan seperti itu, tawarkan versi pencatat/
  pengendali manual yang aman.

## Pilihan stack

- Node.js: `node-telegram-bot-api` (sederhana, polling) atau Telegraf
  (middleware, scene). ES module bila proyek sudah `"type": "module"`.
- Python: `python-telegram-bot` atau aiogram.
- Polling untuk panel/VPS sederhana; webhook hanya bila ada domain +
  HTTPS yang siap.
- Satu token hanya dipakai satu proses yang berjalan. Ingatkan pengguna
  bila token yang sama dipakai script lain.

## Alur kerja

1. Pahami kebutuhan: bot untuk siapa, perintah/menu apa, data apa yang
   disimpan, satu pengguna atau multi-user, deploy di mana.
2. Periksa file yang ada (index, package.json, config) sebelum mengubah.
   Samarkan kredensial apa pun yang terlihat dan sarankan rotasi token
   bila pernah terkirim ke chat.
3. Rancang alur percakapan: `/start` → menu tombol inline → perintah
   teks → alur bertahap (pending state per chat+pengguna, dengan TTL)
   → konfirmasi hasil. Sediakan tombol Batal di alur bertahap.
4. Pisahkan logika murni (perhitungan, validasi, format laporan) dari
   handler Telegram supaya bisa diuji tanpa koneksi Telegram.
5. Penyimpanan: JSON per pengguna untuk skala kecil
   (`{ users: { <telegramId>: { profile, days/data } } }`), tulis secara
   atomik (file sementara lalu rename). SQLite bila data membesar.
   Migrasi format lama harus menjaga data pengguna yang sudah ada.
6. Keamanan akses: fitur pribadi hanya lewat DM, bukan grup. Owner/admin
   dibedakan dari pengguna biasa; perintah admin memeriksa ID/username
   owner. Pendaftaran bisa dibatasi allowlist ID Telegram dan kuota
   jumlah pengguna.
7. Escape teks pengguna sebelum memakai parse_mode HTML. Validasi semua
   input (username, angka, URL) dan beri pesan error yang jelas dalam
   bahasa pengguna.
8. Tangani `polling_error`, callback yang kedaluwarsa, dan pesan yang
   tidak dikenal tanpa membuat bot crash. Hormati rate limit Telegram;
   jangan kirim pesan massal beruntun.
9. Uji: `node --check` / compile check, unit test logika murni, dan
   simulasi handler dengan mock bot (daftar, alur utama, pengguna lain
   tidak bisa melihat data orang, admin menolak non-owner).
10. Serahkan paket rapi: script, config contoh tanpa token asli,
    package.json, test, dan README cara pasang dalam bahasa pengguna.
    Jelaskan perubahan yang dibuat dan cara menjalankannya
    (`npm install`, isi token, `npm start`), termasuk catatan deploy
    panel/VPS (proses harus tetap jalan, folder data harus persisten).

## Pola yang sering dipakai

- Menu utama tombol inline dengan callback prefix khusus fitur
  (mis. `fitur_menu`, `fitur_dashboard`) agar tidak bentrok fitur lain.
- Perintah teks sebagai jalan pintas tombol yang sama.
- Dashboard/laporan ringkas yang angkanya bisa dicek pengguna.
- Pengingat terjadwal ke DM masing-masing pengguna, sekali per slot,
  dengan penanda slot terakhir agar tidak dobel setelah restart.
- Backup data berkala ke owner bila bot menyimpan data penting.

## Yang harus ditanyakan bila belum jelas

- Bot dipakai sendiri atau beberapa orang? Bila beberapa orang,
  pendaftaran terbuka atau hanya ID tertentu?
- Data disimpan di mana (panel, VPS, komputer sendiri)?
- Library yang sudah dipakai, bila botnya sudah ada.
