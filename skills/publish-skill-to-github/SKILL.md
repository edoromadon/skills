---
name: publish-skill-to-github
description: Menerbitkan skill Muse/agent yang dibuat pengguna ke GitHub miliknya — mono-repo skills/<nama>/SKILL.md secara bawaan, dengan scan rahasia dan data pribadi, depersonalisasi, README indeks, lisensi, commit/push lewat gh yang sudah login, dan verifikasi tautan raw sesudah push. Baca setiap kali pengguna meminta skill dibuat lalu diunggah/diterbitkan ke GitHub-nya, atau skill yang ada diperbarui di GitHub.
---

# Publish Skill to GitHub

> Dibuat oleh ./MR . E

Skill untuk menerbitkan skill buatan pengguna ke GitHub miliknya
sendiri, aman dan bisa diinstall orang lain lewat `npx skills add`.

Adaptasi Muse dari tiga skill publik (diaudit 2026-12-30):
`minilittlechanges-ai/skills` (publish-skill),
`amit-biswas-1992/skills` (publish-skills-github), dan
`yijiaduan/publish-skill-to-github` (gerbang keamanan). Bagian yang
tidak aman dari sumbernya tidak diikuti: token tidak pernah
ditempelkan ke perintah git, dan installer eksternal tidak dijalankan
tanpa persetujuan pengguna.

## Prinsip

- Repo tujuan adalah milik pengguna. Konfirmasi akun/owner GitHub dan
  nama repo sebelum push pertama; jangan menebak username.
- Bawaan: satu mono-repo `<owner>/skills`, tiap skill di
  `skills/<nama-skill>/SKILL.md`, supaya skill berikutnya tinggal
  ditambah tanpa repo baru. Repo khusus per skill hanya bila pengguna
  memintanya.
- Tidak ada rahasia dan data pribadi yang ikut terbit: token,
  kata sandi, OTP, cookie, email pribadi, path pribadi, nama orang,
  dan detail infrastruktur pribadi harus dibersihkan sebelum commit.
- Login GitHub hanya lewat alur resmi `gh auth login` oleh pengguna
  sendiri. Token tidak pernah lewat chat dan tidak pernah ditulis
  ke perintah, berkas, atau riwayat commit.
- Push pertama untuk repo baru: tawarkan private dulu untuk
  diverifikasi, baru dibuka publik atas persetujuan pengguna.
  Repo yang memang sudah publik diteruskan seperti biasa.

## Struktur mono-repo

```
<owner>/skills
├─ README.md                 tabel semua skill + cara install
├─ LICENSE                   MIT (atau pilihan pengguna)
├─ .gitignore                node_modules/, *.log, .DS_Store, *.env, *.local.md
├─ .claude-plugin/plugin.json  (opsional) "skills": ["./skills/"]
└─ skills/
   ├─ README.md              indeks skill
   └─ <nama-skill>/
      ├─ SKILL.md            frontmatter YAML + instruksi
      ├─ references/         (opsional)
      └─ scripts/            (opsional, sudah diaudit)
```

## Alur kerja

1. **Konfirmasi tujuan.** Owner GitHub, nama repo (bawaan `skills`),
   publik/private, nama pemegang lisensi, dan identitas commit.
   Identitas commit memakai alamat no-reply GitHub
   (`<id>+<owner>@users.noreply.github.com`) agar email pribadi
   tidak tampil, kecuali pengguna memilih lain.
2. **Siapkan skill.** `SKILL.md` diawali frontmatter YAML: `name`
   kebab-case sama persis dengan nama folder, `description` satu
   paragraf yang menyebut fungsi dan kapan dipakai, kaya kata pemicu
   dalam Bahasa Indonesia dan Inggris bila relevan.
3. **Depersonalisasi.** Ganti path/nama/host pribadi menjadi contoh
   umum atau variabel. Konvensi pribadi pengguna disimpan di berkas
   lokal yang masuk `.gitignore` (mis. `SKILL.local.md`), tidak ikut
   terbit. Skill yang nilainya justru infrastruktur pribadi pengguna
   dinyatakan tidak layak terbit apa adanya; tawarkan versi umumnya.
4. **Scan keamanan sebelum commit.** Periksa seluruh isi yang akan
   diterbitkan, termasuk `scripts/`, untuk pola token/kata sandi/
   kunci, email dan nama pribadi, serta berkas yang tidak sengaja
   ikut. Bila `gitleaks` tersedia, jalankan pada pohon dan riwayat;
   bila tidak, lakukan pencarian pola manual dan laporkan batasnya.
   Temuan rahasia = berhenti, bersihkan, dan bila pernah ter-push,
   sarankan rotasi kredensial itu.
5. **README dan lisensi.** README akar dan `skills/README.md`
   diperbarui: baris skill baru, ringkasan satu kalimat, dan perintah
   install `npx skills add <owner>/skills --skill <nama>`.
   `LICENSE` MIT dengan tahun dan pemegang lisensi dari langkah 1,
   kecuali pengguna memilih lisensi lain.
6. **Commit seperlunya.** Stage berkas dengan menyebut namanya,
   bukan `git add .` membabi buta. Periksa `git status` dan diff
   sebelum commit; pesan commit jelas, mis. `Add skill: <nama>`.
7. **Push.** Repo baru dibuat dengan `gh repo create` sesudah
   pengguna login; repo lama cukup `git push`. Bila `gh` belum
   login, berhenti di sini dan pandu pengguna login sendiri —
   jangan meminta token lewat chat.
8. **Verifikasi sesudah push.** Pastikan berkas raw
   `skills/<nama>/SKILL.md` bisa diakses (HTTP 200 untuk repo
   publik), struktur repo sesuai rencana, dan README tampil benar.
   Laporkan tautan repo dan tautan skill-nya dalam format siap
   copy-paste.
9. **skills.sh (opsional).** Skill baru terdaftar di skills.sh
   setelah sekali diinstall lewat `npx skills add`. Jalankan hanya
   atas persetujuan pengguna karena itu mengunduh dan menjalankan
   kode eksternal; tanpa itu pun skill tetap bisa diinstall manual
   dari GitHub.

## Memperbarui skill yang sudah terbit

- Ubah salinan kerja, ulangi depersonalisasi dan scan keamanan,
  perbarui README bila ringkasannya berubah, commit, push, verifikasi.
- Setiap commit di `main` adalah versi terbaru; tidak wajib menaikkan
  nomor versi, tetapi catat perubahan penting di pesan commit atau
  CHANGELOG bila repo memakainya.

## Batasan

- Jangan menerbitkan skill yang belum diuji/disetujui pengguna.
- Jangan mengunggah karya pihak ketiga (skill orang lain, prompt
  hasil rekayasa balik, skrip pinjaman) seolah karya pengguna;
  cantumkan atribusi dan lisensi asalnya, atau jangan diterbitkan.
- Jangan mengubah visibilitas repo, menghapus repo/skill, atau
  mengarsipkan repo lama tanpa persetujuan eksplisit pengguna.
- Kegagalan push dilaporkan apa adanya dengan pesan kesalahannya;
  jangan mengklaim terbit sebelum verifikasi langkah 8 berhasil.
