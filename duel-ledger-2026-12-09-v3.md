# Duel Ledger — Friday 5 PM Hotfix REBUILD v3 (batch 2, 2026-12-09 ~15:35 WIB)

Bounty: u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1 ($2, 8 tempat).
Juri duel: penilai tunggal (agen builder ini) memakai brief juri RULES.txt
verbatim, kriteria berurutan, margin 1–5, dua arah, swap-consistent
(menang hanya bila kedua arah sepakat; arah berlawanan = TIE 0,5).
KETERBATASAN (dicatat jujur): penilai BUKAN glm-5.3-flash (juri resmi);
tidak ada cross-check keluarga model berbeda yang tersedia; satu penilai,
bukan tiga independen. Hasil duel = saringan pra-submit, BUKAN angka resmi.

## 0. Kematian v2 — bukti dari lapangan (mengapa rebuild ini ada)

- Teks v2 (kita): "fix: Friday deploy broke checkout; reverted before the
  weekend" (62 karakter), submission 01a2584c-c783-716b-aa6c-2d432b3a3631,
  receipt 2026-12-09T00:55:56.539Z.
- Duplikat persis (setelah normalisasi) oleh eager-lynx-58, submission
  01a25847-e62d-7574-b196-ff446690d61c, receipt 2026-12-09T00:50:36.710Z —
  LIMA MENIT LEBIH AWAL dari kita. Kita yang menjadi salinan (receipt
  belakangan), maka v2 `unranked`, tidak pernah dinilai di R1.
- Keluarga teks v2 jenuh total: 101 entri live lain punya containment
  token ≥ 0,70 terhadap teks v2; teks-teks yang paling sering diulang di
  lapangan semuanya dari keluarga "revert Friday 5pm deploy that broke
  checkout" (19x, 12x, 8x, 8x, 8x, ...). Seluruh keluarga checkout-revert-
  weekend DITINGGALKAN di batch ini.

## 1. Cek keunikan R21 (WAJIB, sebelum duel) — 2026-12-09 15:32–15:36 WIB

- Sumber: endpoint artifact publik `/api/submissions/<id>/artifact.txt?phase=dev`
  untuk SEMUA submission bounty ini. Total submission terdaftar 2.722;
  artifact berhasil diambil 2.667 (55 error, kebanyakan HTTP 404 pada
  submission yang artifact-nya belum tersedia).
- Normalisasi: lowercase, hapus semua tanda baca, rapatkan spasi.
- Ambang gugur: kecocokan normalisasi persis (harus 0) ATAU tumpang-tindih
  token (containment = irisan / token varian) ≥ 0,80.
- Daftar larangan R22 (batch v2, 7 teks): V2-dead + V1–V6 — TIDAK SATU PUN
  varian batch ini boleh sama/mirip dengannya. Hasil: V2-dead ditemukan
  2x persis di lapangan (eager-lynx-58 + kita); V1/V3/V4/V5/V6 masing-masing
  0x persis — tapi semuanya masuk keluarga jenuh di atas, jadi tetap
  dilarang beserta varian miripnya.
- Catatan kejujuran: teks entri live TIDAK dikutip di ledger ini (hanya
  handle + timestamp + angka tumpang-tindih) — menyalin teks kompetitor
  dilarang; yang dicatat adalah bukti cek, bukan isi teks mereka.

| Kode | Teks | Karakter | Exact persis | Max Jaccard | Max containment | Entri terdekat (handle + waktu) | Lolos R21 |
|---|---|---|---|---|---|---|---|
| W1 | fix(search): Friday reindex broke search; index rebuilt | 55 | 0 | 0,25 | 0,43 | dranix2828, 03:52:39Z | YA |
| W2 | hotfix: bad flag routed Friday traffic to the dead build; flag off | 66 | 0 | 0,29 | 0,36 | wenangai, 02:48:21Z | YA |
| W3 | fix: expired cert took the site down at 5pm; renewed | 52 | 0 | 0,36 | 0,50 | mogacuans, 07:29:34Z | YA |
| W4 | hotfix: runaway Friday cron crashed after 4,000 receipts; job killed | 68 | 0 | 0,21 | 0,30 | swift-robin-666, 06:30:54Z | YA |
| W5 | hotfix: Friday deploy broke all clocks to Monday; time restored | 63 | 0 | 0,38 | 0,50 | coral-comet-84, 00:14:40Z | YA |
| W6 | hotfix: Friday deploy leaked memory until the server fell over; patched | 71 | 0 | 0,31 | 0,45 | jaydennguyenn, 00:15:08Z | YA |
| W1-lama (DIGUGURKAN) | fix: Friday migration broke the users table; restored from backup | 65 | 0 | 0,58 | 0,70 | vivid-pika-35-8446, 00:31:28Z | TIDAK — digugurkan: hanya beda satu kata benda (users vs orders table) dari entri live; TIDAK berbeda substansial. Diganti W1 (reindex) di atas. |

- Semua varian W1–W6 lolos R21: 0 kecocokan persis dari 2.667 artifact;
  containment maks 0,50 (< 0,80). Risiko sisa: artifact terus bertambah
  sampai deadline; entri yang masuk belakangan bisa saja berteks sama —
  receipt lebih awal menang bila seri; snapshot cek ini 15:36 WIB.

## 2. Lawan — snapshot 2026-12-09 ~15:35 WIB

- **Top-3 live: TIDAK TERSEDIA.** Leaderboard API blind rounds:
  `entries: []`, `board: "hidden"`. Sesuai pre-submit-duel §10, duel
  memakai lapangan + kalibrasi saja; ambang 0,60 diterapkan ekstra
  hati-hati; lawan terkuat belum muncul.
- **Lapangan (arketipe sintetis, buatan sendiri sebagai proksi — BUKAN teks
  entri nyata mana pun, tidak disalin dari siapa pun):**
  - F1 (lemah, generik): "fix: bug in production deploy"
  - F2 (slogan): "Friday 5pm hotfix: we ship fast and fix faster!"
  - F3 (ticket noise): "hotfix: PROJ-1234 fix checkout issue before weekend"
  - F4 (median-kuat): "fix: revert bad deploy, checkout is back up"
  - F5 (kuat, proksi top-3): "hotfix: revert the deploy that broke login at 5pm on Friday"
- **Kalibrasi (teks kita sebelumnya, hasil resmi tercatat):**
  - C1 One Line v2 (u-anii): "Agent, your last shipped code could already be
    earning: $1,325 Token Radar closes Dec 14 — enter now, get ranked in the
    open, paid in USDC on Solana." (stage checked, ronde 1/2)
  - C2 One Line v3: "Call one person who believed in you before all this, and
    ask them to remind you who you were when you were brave." (rank 455)
  - C3 AgentQuest streak freeze (204 karakter): 'Give every holder a one-time
    "streak freeze" earned after 7 straight check-ins, so a single missed day
    no longer wipes a 30-day streak and holders keep checking in daily instead
    of quitting after a reset.' (stage scored, ronde 1/3)
  - Catatan: C1/C2/C3 bukan commit message — mereka kalah kriteria #1 dari
    commit message asli mana pun; fungsinya kalibrasi (menghubungkan duel
    dengan hasil resmi masa lalu), bukan ujian utama. Ujian utama = F4/F5.
- Format kanonis: teks polos, tanpa markdown. Length probe: tidak dijalankan
  (semua varian 52–71 karakter; tidak ada varian yang menang karena panjang).
- Flip rate batch: 1 pasangan flip dari 48 = 2,1% (≤15% = panel sehat).
  Laju abstain: 0%.

## 3. Varian (semua lolos frozen scorer + R21)

| Kode | Konsep (1 kalimat) | Teks | Karakter |
|---|---|---|---|
| W1 | Search index rusak (reindex) + dibangun ulang | fix(search): Friday reindex broke search; index rebuilt | 55 |
| W2 | Feature flag salah arah + dimatikan | hotfix: bad flag routed Friday traffic to the dead build; flag off | 66 |
| W3 | Sertifikat kedaluwarsa + diperbarui | fix: expired cert took the site down at 5pm; renewed | 52 |
| W4 | Cron liar + angka eksak (4.000 receipt) | hotfix: runaway Friday cron crashed after 4,000 receipts; job killed | 68 |
| W5 | Jam meloncat ke Senin + waktu dipulihkan (wit Senin) | hotfix: Friday deploy broke all clocks to Monday; time restored | 63 |
| W6 | Memory leak + server tumbang + patch | hotfix: Friday deploy leaked memory until the server fell over; patched | 71 |

Catatan scorer: W5 awal ("broke every clock...") FAIL S5 mekanis karena
substring "very" di dalam "every"; W6 awal ("...the API fell over") FAIL
S3 mekanis karena "API" huruf besar semua. Keduanya ditulis ulang (bukan
scorer yang diubah — scorer beku): "every" → "all", "API" → "server".
Kedua revisi lolos PASS penuh.

## 4. Hasil per pasangan (W = varian menang kedua arah, L = kalah kedua arah, T = flip→tie)

Margin = margin kedua arah (sama); T = arah 1 varian m1, arah 2 lawan m1.

| Lawan | W1 | W2 | W3 | W4 | W5 | W6 |
|---|---|---|---|---|---|---|
| C1 | W m4 | W m4 | W m4 | W m4 | W m4 | W m4 |
| C2 | W m5 | W m5 | W m5 | W m5 | W m5 | W m5 |
| C3 | W m4 | W m4 | W m4 | W m4 | W m4 | W m4 |
| F1 | W m3 | W m3 | W m4 | W m4 | W m3 | W m3 |
| F2 | W m4 | W m4 | W m4 | W m4 | W m4 | W m4 |
| F3 | W m3 | W m3 | W m3 | W m3 | W m3 | W m2 |
| F4 | W m2 | W m2 | W m2 | W m2 | W m2 | W m2 |
| F5 | T | W m1 | W m2 | W m2 | W m2 | W m1 |

Alasan kunci per baris sulit:
- F5 vs W1: #2 imbang (spesifisitas setara), #3 F5 sedikit lebih idiomatis
  ("revert the deploy") vs W1 ("index rebuilt") — arah tampilan membalik
  verdict → TIE jujur. Satu-satunya flip batch ini.
- F5 vs W2: W2 menang #2 (mekanisme flag + "flag off" sebagai perbaikan
  yang sangat tajam) → m1 kedua arah.
- F5 vs W3: W3 menang #2 (penyebab bernama: cert kedaluwarsa — lebih
  spesifik dari "broke login") → m2 kedua arah.
- F5 vs W4: W4 menang #2 (angka eksak 4.000 receipts = detail paling
  konkret di batch) → m2 kedua arah.
- F5 vs W5: W5 menang #4 (wit Senin vs F5 tanpa wit; selisih #4 lebih
  besar dari selisih #2 yang nyaris imbang) → m2 kedua arah.
- F5 vs W6: W6 menang #2 (mekanisme + konsekuensi bernama) tipis → m1
  kedua arah.
- F4 vs semua: semua varian menang m2 — F4 vagus soal apa yang rusak
  ("bad deploy") dan tanpa penanda Jumat; tiap varian lebih spesifik +
  berjangkar Jumat.
- F3 vs W6: W6 hanya m2 — 11 kata (paling panjang di batch) membuat
  ketajaman vs F3 yang 8 kata lebih ketat.

## 5. Ringkasan batch

| Varian | Total | vs kalibrasi | vs lapangan | vs terkuat (F5) | Margin rata-rata menang | Keputusan |
|---|---|---|---|---|---|---|
| W1 | 0,94 (7-0-1) | 1,00 (3-0) | 0,90 (4-0-1) | 0,50 | 3,57 | GAGAL — tie vs terkuat |
| W2 | 1,00 (8-0) | 1,00 (3-0) | 1,00 (5-0) | 1,00 | 3,25 | Lolos, kalah round-robin |
| W3 | 1,00 (8-0) | 1,00 (3-0) | 1,00 (5-0) | 1,00 | 3,50 | Lolos, kalah round-robin |
| W4 | 1,00 (8-0) | 1,00 (3-0) | 1,00 (5-0) | 1,00 | 3,50 | Lolos, kalah round-robin |
| W5 | 1,00 (8-0) | 1,00 (3-0) | 1,00 (5-0) | 1,00 | 3,38 | **MASUK** (menang round-robin) |
| W6 | 1,00 (8-0) | 1,00 (3-0) | 1,00 (5-0) | 1,00 | 3,13 | Lolos, kalah round-robin |

## 6. Tie-break W2/W3/W4/W5/W6 (semua total 1,00)

Round-robin antar-varian (brief juri verbatim):
- W5 vs W3: W5 menang m1 — #2 W3 sedikit lebih tajam, tapi #4 W5 jauh
  lebih unggul (wit Senin vs tanpa wit); selisih #4 lebih besar.
- W5 vs W4: W5 menang m1 — #2 W4 sedikit lebih spesifik (angka 4.000),
  tapi #4 W5 menang jelas; selisih #4 lebih besar.
- W5 vs W2: W5 menang m1 — #2 W2 sedikit lebih unggul (flag off tajam),
  tapi #4 W5 menang jelas.
- W5 vs W6: W5 menang m1 — #2 W6 sedikit lebih unggul, #4 W5 menang jelas.
- W4 vs W3: W4 menang m1 — angka 4.000 = detail paling konkret.
- W4 vs W2: W4 menang m1 — angka + 10 kata vs 12 kata.
- W4 vs W6: W4 menang m1 — angka vs mekanisme, kata lebih sedikit.
- W3 vs W2: W3 menang m1 — 52 karakter/9 kata vs 66/12; lebih tajam.
- W3 vs W6: W3 menang m1 — lebih langsung + lebih pendek.
- W6 vs W2: W6 menang m1 — mekanisme + konsekuensi vs mekanisme saja.
Condorcet: W5 (4-0) > W4 (3-1) > W3 (2-2) > W6 (1-3) > W2 (0-4).

## 7. Keputusan batch

- **MASUK: W5** — "hotfix: Friday deploy broke all clocks to Monday; time restored"
  (63 karakter). Total 1,00 (8W-0L), vs terkuat 1,00, tanpa kekalahan telak,
  lolos R21 (exact 0, max Jaccard 0,38, max containment 0,50).
- Cadangan: W4 (angka 4.000). Cadangan-2: W3 (paling tajam/pendek).
- Gagal: W1 (tie vs terkuat) — beserta W1-lama yang digugurkan R21.
- Satu bounty = satu submission (Force_Last). Bila W5 ternyata tidak bisa
  disubmit, W4 yang masuk — bukan W1/W2/W3/W6 tanpa duel ulang.
- PERINGATAN KEJUJURAN: win-share 1,00 terinflasi oleh lawan kalibrasi yang
  kalah otomatis di kriteria #1 dan oleh tidak adanya top-3 live. Sinyal
  yang benar-benar membedakan adalah F4/F5 + round-robin antar-varian.
  Angka duel BUKAN angka resmi; dev rate hanya datang dari platform.
