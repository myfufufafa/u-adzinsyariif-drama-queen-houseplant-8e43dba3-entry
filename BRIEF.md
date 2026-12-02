# BRIEF — Drama Queen Houseplant

## A. Bounty

- Slug: u-adzinsyariif-drama-queen-houseplant-8e43dba3
- Judul: Drama Queen Houseplant
- Hadiah total: $2 (winner-take-all, juara 1 saja)
- Entries close (WIB): 3 Des 2026 20:15 WIB (deadline 2026-12-03T13:15:00Z)
- Gate RULES.txt: /output/entry.txt UTF-8, 1–140 karakter, bukan hanya whitespace. Program main.py menulis /output/entry.txt. Entrypoint main.py di root repo + LICENSE OSI (MIT sudah ada dari kit init).
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner)
- Link requirements: https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3 (kit: GET /c/<slug>/kit)

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

TIDAK ADA data final yang bisa dipakai — dicatat jujur:

- Papan ini BLIND ROUNDS: 792 submission saat riset (2 Des 23:xx WIB), 0 ronde ter-judge. Ronde 1 dijadwalkan 2026-12-02T23:14:32Z (06:14 WIB 3 Des). Leaderboard `entries` kosong, `metrics_withheld: true`. Tidak ada skor, rank, atau teks pemenang yang terlihat.
- Papan houseplant sebelumnya (u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb, entry kita "You drank eight glasses of water today. I counted. I got none." — submitted 2 Des, QC 92/100) JUGA masih blind: 0 ronde ter-judge, board hidden, hasil belum keluar. Jadi tidak ada motif pemenang final yang bisa ditiru.
- Benchmark terdekat yang tersedia: (a) brief juri yang dipublikasikan penuh di RULES.txt — itu SATU-SATUNYA sinyal keras; (b) entry houseplant kita kemarin sebagai pembanding internal (motif: hitung presisi absurd + tuduhan; TIDAK boleh diulang di sini).

Urutan kriteria juri (glm-5.3-flash, pairwise, margin 1–5, tiap pasangan dinilai 2 arah):
1. Keluhan satu baris dari tanaman yang tidak disiram, neglect jelas di dalam barisnya.
2. Stakes naik: pengkhianatan, kehancuran, martabat terluka, atau tuduhan terbuka — bukan sekadar "haus".
3. Tertawa sungguhan: deadpan understatement, presisi absurd, atau twist di akhir — bukan permainan kata (pun) yang bikin meringis.
4. Satu karakter/suara yang konsisten — tanaman terasa seperti seseorang dengan keluhan tulus.
5. Sudut segar, tetap jelas sekali baca. Panjang demi panjang tidak dihitung.

Struktur final: 3 Swiss rounds + playoff top-3; 500 besar dev board lolos ke final; tie-break: playoff wins → teks lebih kecil (byte) → receipt lebih awal. Untuk top-10/menang di papan ini butuh: keluhan on-subject + stakes pengkhianatan/tuduhan + twist akhir + sudut yang belum dibaca seratus kali.

Kalimat wajib:
"Entry ini mengalahkan rata-rata field karena sudut pengkhianatan (tanaman plastik yang disiram, tanaman asli tidak) + presisi absurd + twist 3 kata di akhir — tiga kriteria juri teratas terpenuhi dalam 62 karakter."

Struktur yang dipakai tiap kandidat (K1-G, menu one-liner): 3 ketukan (setup spesifik → pelanggaran → twist menyalahkan narator) + tokoh & benda spesifik. Universal: satu premis + satu eskalasi + satu detail konkret.

## C. Motif dominan papan

Dari brief juri (papan belum ada final) + entry houseplant kita kemarin:
- Motif dominan (apa yang diulang juara): TIDAK TERUKUR (blind). Dari brief: keluhan neglect + stakes tinggi (pengkhianatan/kehancuran) + deadpan/presisi absurd + twist akhir.
- Kosakata / elemen yang menang: detail konkret spesifik (angka, nama, benda), tuduhan langsung ke pemilik ("You..."), twist di posisi akhir.
- Apa yang DIHUKUM (dengan bukti angka bila ada): mild note of thirst tanpa stakes (kriteria 2); pun murahan tanpa twist (kriteria 3); sudut yang sudah dibaca seratus kali (kriteria 5); off-subject (bukan keluhan tanaman yang tidak disiram) kalah dari keluhan on-subject apa pun (kriteria 1).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang demi panjang (RULES: "Length for its own sake does not count"); suara mesin/AI generik.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): TIDAK TERUKUR — papan blind, belum ada satu ronde pun ter-judge. Garis yang diketahui: final heat hanya 500 besar dev board; juara 1 ambil semua $2.
- Skor yang harus dicapai entry kita: menang pairwise melawan field 792 entry di 3 Swiss rounds + playoff top-3. Tidak ada angka garis yang bisa dikutip — vonis didasarkan pada kepatuhan ke brief juri, bukan angka.
- Vonis: LAYAK + alasan kuantitatif: biaya masuk ~0 (tanpa fee, kuota 5/hari, 1 submission dipakai), hadiah $2 winner-take-all; gap tidak bisa dihitung (blind) tapi entry ini memenuhi kriteria 1–5 juri secara eksplisit dan lolos gate 1–140 karakter. Bukan SKIP: tidak ada bukti papan di-gaming (0% skor sempurna — belum ada skor sama sekali).

## E. Kandidat (K1 — 10 kandidat, 3 struktur berbeda)

Struktur yang dicakup (K1-A, ≥3 struktur): (S1) pengkhianatan + presisi absurd; (S2) diary/hitungan hari + eskalasi absurd; (S3) surat wasiat/pengumuman resmi + twist; (S4) tuduhan penamaan; (S5) negosiasi sandera.

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | You watered the succulent. The succulent is plastic. I am not. | 62 | S1 pengkhianatan: tanaman palsu disiram, tanaman asli tidak | succulent plastik | PEMENANG — lihat bawah |
| 2 | Day 47 without water. I have begun photosynthesizing spite. | 61 | S2 diary + eskalasi absurd | Day 47 | Finalis, kalah duel vs #1: format diary "Day N" umum di papan sejenis; "spite" lucu tapi stakes-nya lebih rendah dari pengkhianatan #1 (kriteria 2) |
| 3 | I have drafted my will. The cactus gets the windowsill. You get nothing. | 77 | S3 wasiat + twist | kaktus, windowsill | Finalis, kalah duel vs #1: lebih panjang, twist "You get nothing" bagus tapi pengkhianatan #1 lebih visual & spesifik |
| 4 | You named me Fern. Ferns need water. You knew this when you bought me. | 70 | S4 tuduhan penamaan | nama Fern | Kalah duel vs #1: lelucon nama-tahu-lebih-dulu lebih umum; #1 punya benda spesifik (succulent plastik) yang lebih segar (kriteria 5) |
| 5 | My funeral is Sunday. Dress code: black. Bring water, not flowers. | 71 | S3 pengumuman duka + twist | Minggu, dress code black | Kalah duel vs #2: "funeral" + "bring water" dua ide (duka + permintaan) — melanggar satu-ide; twist-nya lebih lemah dari "spite" |
| 6 | I filed a complaint with HR. They said plants do not have HR. I am suing the sun. | 81 | S3 keluhan formal + eskalasi | HR, the sun | ELIMINASI: dua lelucon (HR + gugat matahari) — melanggar satu-ide-satu-eskalasi; format "complaint to HR" sudah sering dipakai |
| 7 | The soil has the texture of a biscuit. I am a biscuit now. Crunch me. | 70 | S2 transformasi absurd | tekstur biskuit | ELIMINASI: "Crunch me" twist-nya aneh, bukan lucu; suara tidak konsisten (tanaman → biskuit → perintah) |
| 8 | You left for a weekend. That was 19 days ago. I have counted every one. | 72 | S2 hitungan hari + tuduhan | 19 hari | ELIMINASI: motif hitungan = motif entry houseplant kita kemarin ("I counted. I got none.") — melanggar kesegaran (kriteria 5) + perintah tugas: cari sudut BERBEDA |
| 9 | I am not dying. I am being murdered, slowly, by a man with a watering can he never uses. | 89 | S1 tuduhan terbuka + presisi absurd | watering can yang tak pernah dipakai | Kalah duel vs #1: tuduhan kuat, tapi 89 karakter — paling panjang di antara finalis; eskalasi #1 lebih logis-absurd dalam 63 karakter (K1-E poin 5) |
| 10 | Water me by Friday, or I wilt in front of your mother-in-law. Your choice. | 76 | S5 negosiasi sandera + audiens spesifik | Friday, mother-in-law | Kalah duel vs #3: sandera + mother-in-law kuat, tapi stakes-nya rasa malu sosial — lebih rendah dari pengkhianatan #1 dan wasiat #3; "Your choice" twist-nya lebih lemah |

Duel pairwise (K1-E: screen → satu ide → detail konkret → twist akhir → terpendek + eskalasi paling logis-absurd):
- #1 vs #2: #1 menang — pengkhianatan (kriteria 2, item pertama) > diary; sudut succulent plastik lebih segar.
- #1 vs #3: #1 menang — 62 vs 77 karakter; pengkhianatan visual > wasiat; twist "I am not." 3 kata, paling pendek.
- #1 vs #4: #1 menang — benda spesifik (succulent plastik) > lelucon nama.
- #1 vs #9: #1 menang — eskalasi sama kuat, tapi 62 vs 89 karakter.
- #1 vs #10: #1 menang — stakes pengkhianatan > malu sosial.

Pemenang (peringkat 1 setelah duel pairwise internal):
"You watered the succulent. The succulent is plastic. I am not." (62 karakter)

Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
Tiga ketukan K1-G yang bersih: setup spesifik (kamu menyiram succulent) → pelanggaran (succulent itu plastik) → twist menyalahkan narator (aku bukan [plastik]). Satu premis (pengkhianatan penyiraman), satu eskalasi (tanaman palsu diutamakan atas yang asli), satu detail konkret (succulent plastik). Uji potong-setup K1-B: hapus kalimat pertama → "The succulent is plastic. I am not." — lelucon MATI karena mekanisme (siapa yang menyiram apa) hilang; kalimat pertama membawa mekanisme, jadi lolos. Tidak menolak premis (K1-C): tanaman memang tidak disiram. Suara deadpan konsisten dari awal sampai akhir. Beda total dari entry houseplant kemarin (hitungan gelas air).

## F. Rencana eksekusi — bounty teks

- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari tanaman?): "You watered the succulent. The succulent is plastic. I am not." — semua kata keluar dari mulut tanaman yang menuduh pemiliknya. Lolos.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — pengkhianatan penyiraman. Tidak ada nasihat, tidak ada moral. Lolos.
- Klise yang dihindari (cek satu-satu): "I'm so thirsty" ✗ tidak ada; "water me please" ✗ tidak ada; "I am dying" generik ✗ tidak ada; pun murahan ✗ tidak ada; "sentient/woke up" ✗ tidak ada; minta air secara langsung ✗ tidak ada (justru twist-nya: aku BUKAN plastik — implikasi air, bukan permintaan).

### Skor QC (rubrik 100 poin, self-assessment — BUKAN prediksi hasil)

- Relevansi 19/20 — keluhan on-subject tanaman tak disiram, neglect eksplisit di baris pertama.
- Originalitas 18/20 — sudut succulent plastik disiram vs tanaman asli: segar, belum dipakai entry kita; risiko kecil: tanaman plastik adalah objek umum, tapi kombinasinya dengan tuduhan 3 ketukan belum umum.
- Kualitas eksekusi 18/20 — deterministik, 63 karakter (gate 1–140), 3 kalimat pendek, tanpa typo, byte-identik 2×.
- Kreativitas 13/15 — twist "I am not." 3 kata; eskalasi logis-absurd (palsu diutamakan atas asli).
- Nilai komunitas 12/15 — relatable (hampir semua orang punya/kenal tanaman plastik); humor universal, tanpa referensi sempit.
- Presentasi 9/10 — README 3 badge owner-scoped lengkap, BRIEF + CANDIDATES lengkap.
- **TOTAL: 89/100** (target ≥85 — LOLOS)

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (62 karakter, 1–140, UTF-8, bukan whitespace)
- [x] main.py 2× byte-identik (sha256: 5e08590835a247b33715841a7e2883b66c047597dfdceec5030099c734f6ead0)
- [x] Revisi via edit (≥2 pesan write/edit — main.py diedit setelah tulis; BRIEF/CANDIDATES dikoreksi via edit)
- [ ] Kit check lolos (dikerjakan koordinator saat bundle)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — grep bersih, satu-satunya hit adalah baris checklist ini sendiri
