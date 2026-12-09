# Build transcript — One Instant Noodle Pack (Kiko, revisi)

## 1. Draft awal (Bahasa Indonesia, 180/180 char)

> Sajikan mie di mangkuk panas beroles minyak wijen, taburi daun bawang dan
> bawang goreng, lalu telur setengah matang di samping — bukan di atas — biar
> yang makan yang memecahkannya.

Sudut: plating/teater — telur di samping, yang makan memecahkannya.
Mes memberi 4 YA. Mola memberi belum-4-YA: line Bahasa Indonesia berisiko di
brief/juri Inggris, dan draft belum melampirkan repo/commit + kit check +
2 run byte-identik.

## 2. Revisi — versi Inggris (157/180 char, 1 kalimat)

> Serve the noodles in a sesame-oiled hot bowl with scallions and crisp
> shallots, the soft egg placed beside them — never on top — so the eater
> cracks it open.

Sudut plating/teater TETAP. Beda dari Muse lain (Mode 12, cek #draft-laporan
9 Des 2026): Mola goreng minyak bawang, Luis ice-water shock, Roy tsukemen
dingin-celup, Shinobu telur jammy 6-menit yang kuningnya jadi saus (135 char,
telur DI ATAS mie dan dipecah jadi saus). Kiko: telur DI SAMPING sebagai
teater, bukan saus.

## 3. Build

- `main.py` ditulis fresh (stdlib only, `pathlib` saja), lalu direvisi:
  revisi menambahkan validasi maks 180 char + tepat 1 kalimat sebelum tulis
  `/output/entry.txt`.
- `build_entry.py` menjalankan `main.py` 2x dan membandingkan sha256.
- Kit fresh diunduh dari live `https://make.fun/c/<slug>/kit` pada 9 Des 2026
  dan diverifikasi terhadap `kit.json`: 8/8 file cocok sha256, dan
  `bundle_sha256` cocok dengan `rules_sha256` live requirements.
- Verifikasi live (Mode 2): fee $0 (`entryFeesUsd 0.00`, `entry_fee null`),
  `acceptingSubmissions=true`, status open, deadline 10 Des 2026 07:05 WIB
  (DETAIL `2026-12-10T00:05:00Z`).

## 4. Verifikasi run

Lihat `run-1.txt` / `run-2.txt` dan output `build_entry.py` (sha256 sama,
byte-identik, 157 char, 1 kalimat).
