---
title: LCS Kemiripan Judul Berita
emoji: 📰
colorFrom: blue
colorTo: red
sdk: gradio
sdk_version: 6.32.0
app_file: app.py
pinned: false
short_description: LCS iteratif vs rekursif untuk deteksi judul berita mirip
---

# Deteksi Kemiripan Judul Berita dengan LCS

Tugas Besar Analisis Kompleksitas Algoritma (CII2C2).
Topik No. 136 di PDF (No. 139 di daftar baru): Teks & Berita, Indonesian News Title.

Satu kejadian sering ditulis berkali-kali oleh portal berita dengan judul yang sedikit berbeda.
Aplikasi ini menghitung seberapa mirip dua judul berita, lalu menandai pasangan yang kemungkinan
duplikat. Untuk menghitungnya kami memakai Longest Common Subsequence (LCS), yaitu barisan kata
terpanjang yang muncul di kedua judul dengan urutan yang sama (tidak harus bersebelahan).

Contoh:

- Judul 1: Olimpiade Tokyo 2020 Resmi Ditunda Tahun Depan
- Judul 2: PM Jepang: Olimpiade Tokyo 2020 Ditunda Tahun Depan
- LCS: olimpiade tokyo 2020 ditunda tahun depan (6 kata)
- Kemiripan = 2 × 6 / (7 + 8) × 100% = 80%

Selain itu, kami membandingkan dua cara menghitung LCS:

| Algoritma | Cara kerja | Waktu |
|---|---|---|
| Iteratif | Dynamic Programming, mengisi tabel (n+1) × (m+1) | O(n·m), kalau n = m jadi O(n²) |
| Rekursif | Langsung dari definisi LCS, tanpa memo | O(2^(n+m)) pada kasus terburuk |

![Tampilan aplikasi](docs/gambar/tab1_bandingkan.png)

## Isi aplikasi

1. **Bandingkan 2 Judul**: hasilnya persentase kemiripan, isi LCS, kata yang cocok (diberi warna), tabel DP, dan waktu kedua algoritma.
2. **Cari Judul Mirip**: mencari judul yang paling mirip dari 5.004 judul berita detik.com.
3. **Uji Running Time**: mengukur waktu kedua algoritma untuk berbagai ukuran masukan (1 sampai 10000), lengkap dengan grafik dan tabel.
4. **Penjelasan**: ringkasan algoritma dan analisis kompleksitasnya.

## Cara menjalankan

Butuh Python 3.10 atau lebih baru.

```bash
git clone https://github.com/danyirfansyah/tubes-aka-lcs-judul-berita.git
cd tubes-aka-lcs-judul-berita
pip install -r requirements.txt
python app.py
```

Lalu buka alamat yang muncul di terminal, biasanya http://127.0.0.1:7860.

Perintah lain yang bisa dipakai:

```bash
python benchmark.py     # ukur running time, hasilnya disimpan di folder hasil/
python -m pytest        # cek kebenaran algoritma (perlu: pip install pytest)
```

## Hasil pengukuran

Diukur dengan `python benchmark.py` di MacBook Air 13 inci (chip M4, RAM 16 GB, Python 3.13). Di komputer
lain angkanya akan berbeda, tapi bentuk kurvanya sama. Di sini n adalah panjang tiap string dalam karakter, dan kedua string
dibuat sama panjang. Kami pakai karakter karena sebagian besar judul berita hanya 7 sampai 12 kata, jadi tidak
bisa dipakai untuk n sampai 10000.

| n | Iteratif | Rekursif | Panggilan rekursif |
|---:|---:|---:|---:|
| 1 | 0,0004 ms | 0,0009 ms | 3 |
| 10 | 0,0050 ms | 14,4 ms | 137.915 |
| 12 | 0,0074 ms | 174,9 ms | 1.677.275 |
| 14 | 0,0097 ms | 2.519 ms | 23.512.689 |
| 16 | 0,013 ms | dihentikan (> 5 detik) | > 45 juta |
| 100 | 0,55 ms | tidak dijalankan | |
| 1000 | 47,9 ms | tidak dijalankan | |
| 10000 | 5.258 ms | tidak dijalankan | |

Versi rekursif sengaja dihentikan setelah 5 detik karena waktunya naik sangat cepat. Versi iteratif tetap
bisa mengerjakan n = 10000.

![Grafik running time](hasil/grafik_running_time.png)

Penjelasan lengkap dan analisis kompleksitasnya ada di [docs/DOKUMENTASI.md](docs/DOKUMENTASI.md).

## Keterbatasan

LCS hanya melihat kata yang sama dan urutannya, bukan arti kalimat. Dua judul yang artinya sama tapi
memakai kata berbeda akan dianggap tidak mirip.

## Isi folder

```
├── app.py                  # aplikasi web (Gradio)
├── lcs.py                  # LCS iteratif dan rekursif
├── benchmark.py            # pengukuran running time dan grafik
├── requirements.txt
├── data/
│   └── judul_berita_sampel.csv   # 5.004 judul berita (sampel)
├── docs/
│   ├── DOKUMENTASI.md            # dokumentasi lengkap
│   ├── penjelasan_singkat.md     # teks untuk tab "Penjelasan"
│   └── gambar/                   # screenshot aplikasi
├── hasil/                  # keluaran benchmark.py (CSV, grafik, log)
└── tests/
    └── test_lcs.py         # tes kebenaran algoritma
```

## Sumber data

Kami mengambil sampel 5.004 judul (556 per kategori, 9 kategori) dari
[Indonesian News Title Dataset](https://github.com/ibamibrahim/dataset-judul-berita-indonesia) buatan Ibrahim,
yang berisi lebih dari 90.000 judul berita detik.com. Repositori aslinya tidak mencantumkan lisensi, jadi
data ini hanya dipakai untuk keperluan akademik dan sumbernya kami cantumkan.

## Anggota kelompok

| Nama | NIM |
|---|---|
| Dany Irfansyah | 103012680004 |
| Arya Meidi Abiyasa | 103012680024 |
