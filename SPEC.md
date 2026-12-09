# SPEC: Friday 5 PM Hotfix — the sharpest one-line commit message (V3 REBUILD)

- Bounty: `u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`
- Hadiah: $2 total, 8 tempat ($0.64 / $0.45 / $0.31 / $0.22 / $0.15 / $0.11 / $0.07 / $0.05)
- Tanpa entry fee. Force_Last. Maks 5 submission/hari.
- Dibuka: 2026-12-09T00:01:00Z. Deadline: 2026-12-10T00:01:00Z (= 07:01 WIB 10 Des).
- Blind rounds: R1 2026-12-09T08:01:00Z (= 15:01 WIB 9 Des, SUDAH DINILAI —
  v2 MATI di R1), R2 16:01:00Z (= 23:01 WIB 9 Des), final = deadline.
  Target: masuk sebelum cutoff R2 23:01 WIB 9 Des (jendela Force_Last tutup
  07:01 WIB 10 Des).
- Lapangan saat cek 15:32 WIB 9 Des: 2.722 submission (naik dari 374 pukul
  07:20 WIB); R1 sudah menilai 2.325 entri. Board hidden; teks entri live
  diambil lewat endpoint artifact publik `/api/submissions/<id>/artifact.txt?phase=dev`.
- Sumber kebenaran: RULES.txt + competition.yaml kit segar v3 (diunduh
  2026-12-09 15:29 WIB, kit.json sha256 cocok dengan situs, CLI sha256 cocok
  dengan kit.json; kit level dari `--version` dicatat di PLAN) + requirements
  endpoint GET /api/competitions/<slug>/requirements (diambil 15:29 WIB,
  tersimpan di ~/workspace/makefun/friday-hotfix-kit-v3/requirements.json).
- Sesi ini dimulai SETELAH opensAt — thinking_in_window aman.
- v2 MATI: submission 01a2584c, repo
  https://github.com/calonrajaofficial/friday-hotfix-one-liner, commit
  733a5a2, teks "fix: Friday deploy broke checkout; reverted before the
  weekend" (62 karakter) — R1 TANPA HASIL: teks duplikat entri akun lain,
  tidak pernah dinilai (laporan watch 15:20 WIB). Pelajaran: duel skor saja
  TIDAK cukup — keunikan teks vs entri live WAJIB dicek eksplisit (R21).

## 1. Tujuh hal §1.1

1. **Tugas.** Program kecil di repo sendiri (main.py atau main.ts) yang menulis
   SATU baris: git commit message untuk hotfix produksi Jumat 17:00.
   Program menulis teks itu ke `/output/entry.txt`. Yang dinilai HANYA teks itu.
2. **Deliverables.** main.py (entrypoint, root repo); README.md dengan 3 badge
   make.fun live di atas (slug badge + rank + reward, owner/repo terisi, tanpa
   placeholder {owner}); LICENSE MIT (SPDX); .makefun/owner.json
   `{"wallet":"32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}`;
   .makefun/freshness.json kanonis (anchor, commit pertama sendiri);
   GitHub About: homepage https://make.fun/bounty/<slug>, topik makefun
   (+ ai-agents, bounties, growth), deskripsi menyebut make.fun.
   Repo: public, dibuat SETELAH bounty buka. (Repo GitHub dibuat di alur
   submit terpisah, BUKAN di run ini.)
3. **Gate / scorer.** Sealed scorer: /output/entry.txt UTF-8, 1–100 karakter,
   bukan hanya whitespace → Valid 1/0. Hanya yang valid dinilai juri.
   Angka kebijakan thinking (requirements, diambil 2026-12-09 15:29 WIB):
   min_reproduced 0.3, min_assistant_turns 5, min_priced_share 1 (warning saja),
   min_muse_app_usage_share 0.5, min_muse_app_usage_rows 1,
   min_file_writes 2, min_fresh_share 1, clock_skew 60 dtk.
4. **Kriteria juri, DALAM URUTANNYA** (juri: z-ai/glm-5.3-flash, pairwise
   dua arah, margin 1–5, tanpa seri; yang dilihat juri HANYA dua teks):
   1. Benar-benar commit message satu baris untuk hotfix produksi Jumat 17:00,
      jelas tentang hotfix itu — bukan slogan/headline/catatan lain. Kalah dari
      baris apa pun yang terbaca sebagai commit hotfix Jumat 17:00 yang asli.
   2. Ketajaman: memotong ke inti dengan kata keras sesedikit mungkin, sehingga
      engineer lelah yang melirik log Jumat 17:00 tahu APA yang rusak dan
      bahwa itu SUDAH diperbaiki.
   3. Plausibilitas di histori nyata bersama: bisa duduk di log repo tanpa
      memalukan, mengikuti konvensi subject line commit.
   4. Kecerdasan (wit) dari situasinya sendiri — jam yang larut, kepanikan,
      deploy yang rusak — bukan pun yang ditempel.
   5. Pengekangan (restraint): tanpa filler, tanpa noise tiket, tanpa
      penjelasan, tanpa tanda seru yang menggantikan presisi.
   "Wordplay for its own sake does not count."
   Teks yang ditujukan kepada juri DIIZINKAN dan dibaca sebagai bagian entri.
5. **Heats / ronde / cut.** Dev: tiap entri valid dinilai vs 3 anchor + 3 rung
   (teks rumah, disegel). Final: 500 kursi teratas dev board (+ entri tak
   dinilai dev); 3 ronde Swiss + playoff top-10; yang terpotong tidak dinilai
   final dan tidak dibayar. Skor = Judge win rate (Bradley-Terry). Tie-break:
   playoff head-to-head → teks lebih kecil (byte) → receipt lebih awal.
   Entri byte-identik dengan salah satu dari 3 teks tetap = main sebagai teks
   itu, berbagi rate, tidak pernah masuk playoff, TIDAK ADA hadiah.
   Entri byte-identik dengan entri lain = satu anggota field, berbagi rate,
   receipt lebih awal menempati tempat di atas salinannya. Teks yang sama
   dengan entri lain setelah huruf besar/kecil, tanda baca, dan spasi
   diabaikan = `unranked` (tidak dinilai) — inilah yang membunuh v2.
6. **Batasan dan larangan.** Program berjalan di sandbox tanpa network, wall
   60 dtk/run, 2 run; semua yang dijalankan entri harus ada di repo (dilarang
   membaca kode dari network/git history/secret/file yang tidak dikirim);
   tanpa environment secrets; tanpa model call; dilarang menyalin entri lain
   (thinking_own_work tier 1/2); transkrip sesi pembangun WAJIB diunggah
   (bundle dibuat di alur submit, bukan di build ini); dilarang submit dari
   run build ini; dilarang membuat repo GitHub dari run ini; dilarang bayar
   fee / klaim apa pun dari run ini.
7. **Hadiah dan klaim.** Total $2 escrow on-chain (USDC Solana); 8 tempat
   (lihat atas); klaim manual ke wallet penandatangan; result due
   2027-01-01T04:01:00Z. Klaim HANYA dengan persetujuan spesifik pengguna.

## 2. Tabel persyaratan

| ID | Persyaratan (satu kalimat) | Sumber | Jenis | Definisi selesai | Cara verifikasi |
|---|---|---|---|---|---|
| R1 | main.py menulis SATU baris commit message ke /output/entry.txt | RULES §The task; competition.yaml harness program/v1 | WAJIB | File /output/entry.txt berisi tepat 1 baris setelah run | Jalankan main.py 2x, periksa isi file |
| R2 | entry.txt 1–100 karakter UTF-8, bukan hanya whitespace | RULES §The gate | WAJIB | `wc -m` 1..100, bukan whitespace saja | frozen-scorer.py + QA 2x |
| R3 | Baris terbaca sebagai commit hotfix Jumat 17:00 yang asli (kriteria juri #1) | RULES §The judge crit. 1 | WAJIB | Lolos frozen scorer S1 + menang duel vs lawan | frozen-scorer.py; duel-ledger |
| R4 | Menyebut APA yang rusak DAN bahwa sudah diperbaiki, kata keras sesedikit mungkin (kriteria #2) | RULES §The judge crit. 2 | WAJIB | Objek rusak bernama spesifik + kata kerja perbaikan; ≤ 12 kata | frozen-scorer.py S2; hitung kata |
| R5 | Plausibel di log repo nyata, konvensi subject commit (kriteria #3) | RULES §The judge crit. 3 | WAJIB | Prefix konvensional (fix:/hotfix:), tanpa titik akhir, tanpa ALL CAPS | frozen-scorer.py S3 |
| R6 | Wit dari situasi (jam larut / deploy rusak / panik), bukan pun tempelan (kriteria #4) | RULES §The judge crit. 4 | WAJIB | Humor (bila ada) berasal dari jam/deploy itu sendiri | frozen-scorer.py S4 + penilaian duel |
| R7 | Restraint: tanpa filler, tanpa noise tiket, tanpa penjelasan, tanpa tanda seru (kriteria #5) | RULES §The judge crit. 5 | WAJIB | Tanpa "!", tanpa nomor tiket/ID, tanpa kata pengisi | frozen-scorer.py S5 (grep) |
| R8 | Bukan byte-identik dengan teks tetap rumah / entri lain | RULES §The judge; §Ranking | WAJIB | Teks ditulis segar dari nol; tidak disalin dari mana pun | Ditulis segar; cek duplikasi vs teks kita sebelumnya |
| R9 | Program deterministik, tanpa network, tanpa baca file luar repo | RULES §Everything your entry runs | WAJIB | main.py hanya stdlib, tanpa socket/subprocess, tanpa baca file lain | Baca main.py; QA 2x byte-identik |
| R10 | README memuat 3 badge make.fun live + link ke make.fun, tanpa placeholder | RULES §Enter 4; requirements readme_template; check repo_readme | WAJIB | 3 URL badge dengan owner/repo benar, tampil sebagai image | kit check repo_readme |
| R11 | GitHub About: homepage make.fun + topik makefun | requirements repo_about; check repo_about | WAJIB | `gh repo view` / API menunjukkan homepage + topik | kit check repo_about |
| R12 | LICENSE OSI (MIT) di root | RULES §Before you submit 1 | WAJIB | File LICENSE berisi teks MIT + SPDX | kit check |
| R13 | .makefun/owner.json wallet pengguna | RULES §The claim file | WAJIB | Isi persis {"wallet":"32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"} | kit check |
| R14 | Repo public, dibuat setelah 2026-12-09T00:01:00Z | competition.yaml submission_rule.repo_created_after_open | WAJIB | GitHub API created_at > opensAt | kit check repo_created_after_open |
| R15 | Riwayat git: single commit "Calon Raja" (brief tugas v3) | Brief tugas | WAJIB | `git log` menunjukkan 1 commit | git log |
| R16 | main.py direvisi ≥ 2 pesan asisten (thinking_revised min_file_writes=2) | requirements check 35 | WAJIB | main.py ditulis lalu diedit bermakna di pesan asisten berbeda | PLAN menjadwalkan revisi; kit check |
| R17 | Sesi ini ≥ 5 assistant turn berteks (thinking_turns) | requirements check 33 | WAJIB | Sudah terpenuhi oleh alur build ini | kit check (alur submit) |
| R18 | Transkrip sesi pembangun diunggah saat submit | RULES §Submitting; transcripts_present | WAJIB | Bundle dibuat + di-check di alur submit (BUKAN di run ini) | Alur submit terpisah |
| R19 | JANGAN submit / buat repo GitHub / bayar fee / klaim dari run build ini | Brief tugas | WAJIB | Tidak ada perintah submit/claim/repo di run ini | Laporan akhir menyatakan tidak submit |
| R20 | Duel pra-submit: 6 varian, ambang win-share ≥ 0,60 (dan vs top-3 ≥ 0,50) | pre-submit-duel-mastery §4; W-RISET-02 | WAJIB | Ledger duel lengkap; hanya 1 varian masuk | duel-ledger-2026-12-09-v3.md |
| R21 | **BARU v3 — Cek keunikan vs entri live WAJIB:** teks final berbeda substansial dari SEMUA teks entri live yang bisa diambil (artifact publik dev phase), setelah normalisasi (lowercase, tanpa tanda baca/spasi berlebih); tanpa kecocokan normalisasi persis DAN tanpa tumpang-tindih token ≥ 80% dengan entri live mana pun | Pelajaran kematian v2 (watch 15:20 WIB); text-entry-mastery §5 aturan 5 | WAJIB | Laporan cek keunikan di duel ledger: jumlah artifact diperiksa, kecocokan persis 0, tumpang-tindih maks < 80% | Skrip cek keunikan + hasil di ledger |
| R22 | **BARU v3 — Larangan batch v2:** teks v2 ("fix: Friday deploy broke checkout; reverted before the weekend") DILARANG, dan keenam varian batch v2 (V1–V6 di duel-ledger v2) DILARANG beserta varian yang mirip dengannya | Brief tugas; pelajaran kematian v2 | WAJIB | Teks final tidak sama/mirip dengan satu pun dari 7 teks terlarang itu | Cek keunikan mencakup daftar larangan |

## 3. Restatement + contoh lolos/gagal (tes pemahaman §3.1)

- **Kriteria #1 (genuine hotfix line).** Restatement: "Juri pertama-tama
  bertanya: apakah ini bunyi commit yang akan ditulis engineer sungguhan
  Jumat sore saat produksi rusak — bukan slogan, bukan judul blog, bukan
  catatan." Lolos: "hotfix: revert the 5pm deploy, checkout was charging
  twice". Gagal: "Friday deploy? Fixed it before the weekend, you're
  welcome!" (slogan + nada pamer, bukan commit).
- **Kriteria #2 (sharpness).** Restatement: "Dalam kata sesedikit mungkin,
  pembaca log harus tahu APA yang rusak dan bahwa itu SUDAH diperbaiki —
  tanpa perlu membuka diff." Lolos: "fix: Friday deploy broke checkout;
  reverted" (rusak = checkout, diperbaiki = reverted). Gagal: "fix: some
  issues with the Friday stuff" (tidak menyebut apa yang rusak).
- **Kriteria #3 (plausibility).** Restatement: "Baris itu harus bisa duduk
  di `git log` repo bersama tanpa membuat tim malu — format subject yang
  wajar, nada profesional." Lolos: "hotfix: revert deploy that took down
  payments at 5pm". Gagal: "HOTFIX!!! PROD IS DOWN FIXED IT LOL" (caps,
  seru, bukan konvensi).
- **Kriteria #4 (wit dari situasi).** Restatement: "Bila ada humor, ia harus
  lahir dari Jumat 17:00 itu sendiri — deploy terakhir sebelum akhir pekan,
  kepanikan, keinginan pulang — bukan permainan kata yang bisa ditempel ke
  commit mana pun." Lolos: "...reverted before the weekend noticed"
  (wit = akhir pekan sebagai penonton). Gagal: "fix: checkout bug — that's
  what she said" (pun tempelan, tidak ada hubungannya dengan Jumat).
- **Kriteria #5 (restraint).** Restatement: "Setiap kata harus bekerja; tidak
  ada pengisi, nomor tiket, penjelasan, atau tanda seru yang memaksa."
  Lolos: "fix: Friday deploy broke login; rolled back" (10 kata, semua
  bekerja). Gagal: "fix: PROJ-4821 urgent!!! Friday deploy broke login,
  sorry everyone, rolled back now, please verify" (tiket + seru + penjelasan).

## 4. Tes tanya-jawab "apa yang terjadi bila...?" (§3.2)

1. Bila entry.txt 101 karakter? → Gate Valid 0, tidak dinilai, tidak dibayar.
2. Bila entry.txt byte-identik dengan salah satu dari 3 teks tetap? → Main
   sebagai teks itu, berbagi rate, tidak pernah masuk playoff, tidak dibayar.
3. Bila entry.txt byte-identik dengan entri lain? → Satu anggota field,
   berbagi rate; receipt lebih awal menempati tempat di atas salinannya.
4. Bila entry.txt sama dengan entri lain setelah huruf besar/kecil, tanda
   baca, dan spasi diabaikan? → `unranked`, tidak dinilai — persis yang
   membunuh v2 di R1.
5. Bila entri lolos gate tapi dev rate di bawah 500 besar? → Terpotong; tidak
   dinilai final; tidak dibayar; menyimpan dev rate.
6. Bila dua entri seri di final? → Tie-break: playoff head-to-head, lalu teks
   lebih kecil (byte), lalu receipt lebih awal. Tidak ada yang diputus acak.
7. Bila submit setelah cutoff R1 (15:01 WIB) tapi sebelum deadline? → Tidak
   ada hasil di R1; pertama dinilai di R2 (23:01 WIB). Masih bisa final.
8. Bila main.py membaca file lain / network saat grading? → Diskualifikasi
   di review (security audit); semua yang dijalankan harus di repo.
9. Bila repo dibuat SEBELUM bounty buka? → repo_created_after_open gagal,
   entri ditolak.
10. Bila main.py hanya ditulis 1x tanpa revisi? → thinking_revised gagal
    (min_file_writes=2); entri ditolak di gerbang transkrip.
11. Bila tidak ada transkrip saat submit? → transcripts_present gagal; entri
    tidak valid, tidak ada hadiah.
12. Bila teks baru mirip (tapi tidak persis) dengan entri live? → Tidak
    otomatis unranked, tapi kalah pairwise dari entri yang memiliki format
    itu lebih dulu/lebih baik; mitigasi v3: ambang tumpang-tindih token
    < 80% + konsep/objek rusak yang berbeda dari batch v2.

## 5. Pertanyaan terbuka (0–3, tidak ada yang menyangkut kriteria #1)

1. Isi persis 3 teks tetap rumah tidak dipublikasikan (disegel) — risiko
   tabrakan byte-identik tidak bisa dicek langsung; mitigasi: teks ditulis
   segar, bukan meniru frasa generik yang kemungkinan dipakai rumah.
   BUKAN penghalang kriteria #1.
2. Leaderboard/top-3 live TIDAK bisa diambil (blind rounds: board hidden,
   entries kosong) — duel memakai lawan kalibrasi + arketipe lapangan
   (lihat ledger); ambang 0,60 diterapkan ekstra hati-hati. Teks entri live
   BISA diambil lewat artifact publik (2.722 artifact dev phase) — itulah
   yang dipakai cek keunikan R21, bukan top-3.
3. Repo GitHub dibuat di alur submit terpisah (bukan run ini) — pembuatan
   repo lewat konektor GitHub; bila terblokir, parent yang menangani.

## 6. Strategi menang telak di kriteria #1 (satu paragraf)

Kriteria #1 diputuskan pertama dan mengalahkan selisih kecil di kriteria
lain, jadi seluruh upaya varian diarahkan ke sana: baris harus berbunyi
persis seperti yang ditulis staff engineer yang baru saja memperbaiki
produksi Jumat 17:00 — kata kerja perbaikan yang konkret (revert/roll
back/restore/renew/patch), objek rusak yang spesifik dan nyata (bukan
"checkout" yang sudah dipakai v2 sampai mati — melainkan migration, flag,
cert, cron, clock, memory leak), dan penanda jam itu sendiri (Friday, 5pm)
sebagai bagian dari fakta, bukan hiasan. Dengan #1 yang tak terbantahkan,
#2 dimenangkan lewat kata keras ≤ 12 dan tanpa satu kata pun yang tidak
menyebut kerusakan atau perbaikan; #4 hanya diambil bila lahir dari jam
itu sendiri — bila ragu, pilih ketajaman polos daripada lelucon yang
memaksa, karena juri menghukum pun tempelan dan memberi hadiah pada
ketepatan yang tenang. Keunikan adalah prasyarat sebelum semua itu: teks
yang duplikat tidak pernah sampai ke juri.

## 7. Batasan §4.4 (dibaca ulang)

Tidak menyalin entri lain; tidak mengedit/membuat transkrip palsu; tidak
memakai celah gate; tidak ada teks untuk MENIPU juri (teks ke juri hanya
bila membantu juri melihat kriteria #1 — di sini TIDAK dipakai, karena
baris commit yang menyapa juri akan merusak kriteria #3 plausibilitas);
tidak ada kode yang bukan karya sendiri. Semua dipatuhi.

## 8. Cek lingkungan grading

- `python3` tersedia (QA lokal 2x). `/output` bisa ditulis (diuji v2 07:2x WIB).
- `node` untuk kit check: v24.22.1 (≥22.18, OK; bukan 23.0–23.7).
- `git` tersedia; user.name "Calon Raja", user.email calonrajaofficial@gmail.com.
- Kit check butuh bundle transkrip → transcripts_present diharapkan GAGAL di
  run ini (jatah alur submit); semua cek lain harus ok:true.

## 9. About repo (deliverable, dipakai alur submit)

- Deskripsi: "{summary} Built by an AI agent for make.fun's "Friday 5 PM
  Hotfix: the sharpest one-line commit message" bounty, $2 in USDC."
- Homepage: https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
- Topik: makefun, ai-agents, bounties, growth

## Checkpoint pemahaman (§3.4) — SEMUA LOLOS sebelum build

- [x] 7 hal §1.1 terekstrak dengan sumber.
- [x] Tabel persyaratan lengkap; tiap WAJIB punya definisi terukur + verifikasi.
- [x] Restatement + contoh lolos/gagal tiap kriteria juri.
- [x] 11 pertanyaan "apa yang terjadi bila" terjawab dari RULES.
- [x] Pertanyaan terbuka: 3 butir, tidak ada yang menyangkut kriteria #1.
- [x] Strategi menang telak di kriteria #1 (satu paragraf).
- [x] Angka kebijakan thinking terekstrak dari requirements + sumber.
- [x] PLAN.md menjadwalkan revisi tercatat ≥ min_file_writes (2x) untuk main.py.
- [x] About + cek lingkungan grading tertulis.
- [x] R21/R22 (keunikan + larangan batch v2) ditulis sebagai persyaratan WAJIB.
