# Dokumentasi: Deteksi Kemiripan Judul Berita dengan LCS

Tugas Besar Analisis Kompleksitas Algoritma (CII2C2), Semester Ganjil 2026/2027
Topik No. 136 (No. Baru 139): **Teks & Berita, Indonesian News Title**, mendeteksi potensi duplikasi/kemiripan
tinggi antara dua artikel berita.

Daftar isi

1. [Masalah yang diangkat](#1-masalah-yang-diangkat)
2. [Pemilihan algoritma](#2-pemilihan-algoritma)
3. [Algoritma iteratif dan analisisnya](#3-algoritma-iteratif-dynamic-programming)
4. [Algoritma rekursif dan analisisnya](#4-algoritma-rekursif-tanpa-memo)
5. [Ukuran kemiripan](#5-ukuran-kemiripan)
6. [Desain pengukuran running time](#6-desain-pengukuran-running-time)
7. [Hasil dan analisis](#7-hasil-dan-analisis)
8. [Cara memakai aplikasi](#8-cara-memakai-aplikasi)
9. [Menjalankan di komputer sendiri](#9-menjalankan-di-komputer-sendiri)
10. [Mengunggah ke GitHub dan Hugging Face](#10-mengunggah-ke-github-dan-hugging-face)
11. [Penjelasan kode](#11-penjelasan-kode)
12. [Batasan](#12-batasan)

---

## 1. Masalah yang diangkat

Portal berita sering menerbitkan beberapa artikel tentang peristiwa yang sama dengan judul yang hanya sedikit
berbeda, misalnya:

- *Olimpiade Tokyo 2020 Resmi Ditunda Tahun Depan*
- *PM Jepang: Olimpiade Tokyo 2020 Ditunda Tahun Depan*

Untuk mendeteksi duplikasi, kita perlu ukuran seberapa mirip dua judul. Kata-katanya tidak selalu persis sama,
dan satu kata sisipan sudah menggeser posisi kata-kata sesudahnya, jadi membandingkan kata demi kata pada posisi
yang sama tidak cukup.

**Longest Common Subsequence (LCS)** cocok untuk masalah ini. LCS adalah barisan terpanjang yang muncul di kedua
judul dengan **urutan yang sama**, tetapi **tidak harus bersebelahan**. Untuk contoh di atas, LCS per kata adalah
`olimpiade tokyo 2020 ditunda tahun depan` (6 kata). Kata sisipan seperti "resmi" atau "PM Jepang" dilewati.

Data: sampel 5.004 judul berita detik.com dari *Indonesian News Title Dataset*
(556 judul per kategori: finance, food, health, hot, inet, news, oto, sport, travel).

## 2. Pemilihan algoritma

Deskripsi tugas meminta satu algoritma **iteratif** dan satu **rekursif** untuk masalah yang sama.

| | Iteratif | Rekursif |
|---|---|---|
| Nama | LCS Dynamic Programming (bottom-up) | LCS rekursif dari definisi (tanpa memo) |
| Ide | Isi tabel dari submasalah kecil ke besar; tiap submasalah dihitung **sekali** | Pecah masalah langsung sesuai definisi; submasalah yang sama dihitung **berulang kali** |
| Kompleksitas waktu | O(n·m) | O(2ⁿ⁺ᵐ) kasus terburuk |
| Memori | O(n·m) tabel penuh, atau O(m) dua baris | O(n + m) untuk tumpukan rekursi |

**Alasan pemilihan.** LCS punya definisi rekursif yang alami (lihat bagian 4), jadi versi rekursif adalah cara
paling langsung untuk menulisnya. Kelemahannya, banyak submasalah yang tumpang tindih. Dynamic Programming
menyelesaikan masalah yang sama tanpa perhitungan ulang. Pasangan ini memperlihatkan dengan jelas efek perbedaan
efisiensi yang menjadi tujuan tugas besar: hasilnya selalu sama, tetapi waktunya sangat berbeda.

## 3. Algoritma iteratif (Dynamic Programming)

`L[i][j]` = panjang LCS dari `a[1..i]` dan `b[1..j]`.

```
function LCS_Iteratif(a[1..n], b[1..m]):
    buat tabel L[0..n][0..m], isi baris 0 dan kolom 0 dengan 0
    for i ← 1 to n:
        for j ← 1 to m:
            if a[i] = b[j]:
                L[i][j] ← L[i-1][j-1] + 1
            else:
                L[i][j] ← max(L[i-1][j], L[i][j-1])
    return L[n][m]
```

**Analisis.** Badan perulangan dalam (satu perbandingan, satu penjumlahan atau `max`, satu penugasan) bekerja
dengan waktu konstan c. Perulangan dalam berjalan m kali, perulangan luar n kali:

```
T(n, m) = Σ(i=1..n) Σ(j=1..m) c  =  c · n · m
```

Ditambah inisialisasi tabel (n+1)(m+1), totalnya tetap sebanding dengan n·m, jadi **T(n, m) ∈ O(n·m)**.
Untuk dua string sama panjang (n = m), **T(n) ∈ O(n²)**. Kasus terbaik dan terburuk sama, karena semua sel
selalu diisi.

**Isi LCS (bukan hanya panjangnya)** didapat dengan menelusuri tabel dari `L[n][m]` ke kiri atas: kalau
`a[i] = b[j]`, elemen itu bagian dari LCS dan kita bergerak diagonal; kalau tidak, bergerak ke sel tetangga yang
nilainya lebih besar. Penelusuran ini paling banyak n + m langkah, O(n + m).

## 4. Algoritma rekursif (tanpa memo)

Definisi LCS secara rekursif:

```
LCS(i, j) = 0                                   jika i = 0 atau j = 0
LCS(i, j) = LCS(i-1, j-1) + 1                   jika a[i] = b[j]
LCS(i, j) = max( LCS(i-1, j), LCS(i, j-1) )     jika a[i] ≠ b[j]
```

```
function LCS_Rekursif(a, b, i, j):
    if i = 0 or j = 0: return 0
    if a[i] = b[j]:    return LCS_Rekursif(a, b, i-1, j-1) + 1
    return max(LCS_Rekursif(a, b, i-1, j), LCS_Rekursif(a, b, i, j-1))
```

**Relasi rekurensi kasus terburuk** (tidak ada elemen yang cocok, jadi selalu memanggil dua kali):

```
T(n, m) = T(n-1, m) + T(n, m-1) + c       untuk n, m > 0
T(0, m) = T(n, 0) = c
```

Jumlah panggilan fungsi untuk rekurensi ini tepat **2·C(n+m, n) − 1**, dengan C(n+m, n) koefisien binomial.
Rumus ini bisa dibuktikan dengan induksi pada n + m, dan sudah kami cek dengan program untuk semua n, m ≤ 6. Cek dengan hasil program: untuk n = m = 4 tanpa elemen cocok, program mencatat **139** panggilan,
dan 2·C(8, 4) − 1 = 2·70 − 1 = 139.

Karena C(n+m, n) ≤ 2ⁿ⁺ᵐ, **T(n, m) ∈ O(2ⁿ⁺ᵐ)**. Untuk n = m, C(2n, n) ≈ 4ⁿ/√(πn), jadi waktunya naik sekitar
**4 kali setiap n bertambah 1** pada kasus terburuk. Ini pertumbuhan eksponensial.

**Kasus terbaik:** kalau kedua string identik, setiap langkah langsung cocok dan hanya ada n + 1 panggilan,
O(n). Karena itu, untuk judul yang sangat mirip, rekursif terlihat cepat. Begitu judulnya berbeda, waktunya
naik sangat cepat.

**Akar masalahnya:** submasalah yang sama, misalnya LCS(i−1, j−1), dihitung berkali-kali lewat jalur berbeda.
Jika hasil setiap LCS(i, j) disimpan (*memoization*), rekursif menjadi O(n·m), tetapi itu pada dasarnya Dynamic
Programming versi top-down.

## 5. Ukuran kemiripan

```
kemiripan = 2 × |LCS| / (n + m) × 100%
```

dengan n dan m panjang kedua judul (dalam kata atau karakter). Nilainya 100% jika kedua judul identik dan 0%
jika tidak ada elemen yang sama.

Contoh: |LCS| = 6, n = 7, m = 8 → 2 × 6 / 15 × 100% = **80%**.

Aplikasi menandai pasangan sebagai **potensi duplikasi** jika kemiripan ≥ ambang (bawaan 60%, bisa diubah).
Angka 60% adalah pilihan kami untuk demo, bukan standar baku. Sebagai gambaran, kami mengambil 20.000 pasangan judul
acak dari dataset, diulang dengan 5 pengacakan berbeda (total 100.000 pasangan). Sekitar 99% pasangan punya kemiripan
19% atau kurang, dan hanya satu pasangan yang mencapai 60%: dua resep dengan pola judul yang sama ("Masak Apa Hari Ini:
... yang Sedap", 60,9%). Empat contoh pasangan mirip di tab 1 punya kemiripan antara 71% dan 91%. Salah satunya, resep
ayam goreng Thailand dan Taiwan (71,4%), sebenarnya dua resep berbeda: judul berpola sama bisa ikut terdeteksi.

Teks dibersihkan dulu: huruf kecil, tanda baca dibuang, spasi dirapikan. Perbandingan bisa per **kata** (bawaan,
lebih bermakna untuk judul) atau per **karakter**.

## 6. Desain pengukuran running time

| Aspek | Pilihan |
|---|---|
| Ukuran masukan n | Panjang tiap string dalam **karakter**; kedua string sama panjang (m = n) |
| Isi string | Potongan teks judul berita asli dari dataset, diambil dari dua bagian berbeda supaya isinya tidak identik |
| Ukuran yang diuji | 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000 |
| Cara ukur | `time.perf_counter()`; diulang sampai total ≥ 0,2 detik (iteratif) atau ≥ 0,05 detik (rekursif), paling banyak 1.000 kali, lalu dirata-rata |
| Batas waktu rekursif | 5 detik per ukuran. Jika terlampaui, ukuran itu dicatat "dihentikan" dan ukuran yang lebih besar tidak dijalankan |
| Langkah dasar | Iteratif: jumlah sel tabel n·m. Rekursif: jumlah panggilan fungsi |
| Pemeriksaan | Setiap ukuran yang selesai, hasil LCS rekursif dicek sama dengan iteratif |

Kenapa n dalam karakter, bukan kata? Sebagian besar judul berita hanya 7 sampai 12 kata (median 9, paling panjang 17), sehingga tidak bisa mencapai n = 10000
seperti yang diminta deskripsi tugas. Dengan karakter, kita bisa membuat string sepanjang apa pun dari teks asli.

Kenapa memakai batas waktu? Dari hasil di bagian 7, waktu rekursif naik sekitar 14 kali dari n = 12 ke 14.
Maka n = 20 diperkirakan butuh sekitar 14 × 14 × 14 ≈ 2.700 kali waktu n = 14 (2,5 detik), yaitu sekitar 1,9 jam atau lebih.
Tanpa batas waktu, pengukuran tidak praktis.

## 7. Hasil dan analisis

Diukur dengan `python benchmark.py` di MacBook Air 13 inci (chip M4, 2025, RAM 16 GB) dengan Python 3.13.
Data lengkap: `hasil/running_time.csv`.

| n | Iteratif (ms) | Sel tabel | Rekursif (ms) | Panggilan rekursif |
|---:|---:|---:|---:|---:|
| 1 | 0,0004 | 1 | 0,0009 | 3 |
| 2 | 0,0006 | 4 | 0,0026 | 11 |
| 4 | 0,0015 | 16 | 0,0156 | 139 |
| 6 | 0,0023 | 36 | 0,1226 | 1.176 |
| 8 | 0,0036 | 64 | 0,4296 | 4.177 |
| 10 | 0,0050 | 100 | 14,39 | 137.915 |
| 12 | 0,0074 | 144 | 174,9 | 1.677.275 |
| 14 | 0,0097 | 196 | 2.519 | 23.512.689 |
| 16 | 0,0130 | 256 | dihentikan (> 5 detik) | > 45.200.000 |
| 20 | 0,0220 | 400 | tidak dijalankan |  |
| 100 | 0,546 | 10.000 | tidak dijalankan |  |
| 1000 | 47,93 | 1.000.000 | tidak dijalankan |  |
| 2000 | 200,5 | 4.000.000 | tidak dijalankan |  |
| 5000 | 1.294,1 | 25.000.000 | tidak dijalankan |  |
| 10000 | 5.258,4 | 100.000.000 | tidak dijalankan |  |

![Grafik log-log](../hasil/grafik_running_time.png)

![Grafik skala biasa](../hasil/grafik_linear.png)

**Iteratif tumbuh kuadratik.**

- n 1000 → 2000 (×2): waktu ×4,2; sel tabel ×4.
- n 5000 → 10000 (×2): waktu ×4,1; sel tabel ×4.
- n 100 → 1000 (×10): waktu ×88; sel tabel ×100.

Rasio waktu mengikuti rasio n², sesuai O(n²). Penyimpangan dari 4 dan 100 (×4,2 dan ×88) kemungkinan berasal dari
efek memori dan cache serta ketidakpastian ukur, bukan dari algoritmanya. Pada grafik log-log, garis iteratif lurus dengan kemiringan sekitar 2, yang
merupakan ciri polinomial berderajat 2.

**Rekursif tumbuh eksponensial.**

- n 10 → 12: panggilan ×12,2.
- n 12 → 14: panggilan ×14,0, waktu ×14,4.

Mulai n = 8, setiap n bertambah 2 waktunya naik lebih dari 10 kali lipat (pada n yang lebih kecil kenaikannya belum
teratur). Untuk kasus terburuk tanpa karakter yang cocok, rasio panggilan dari n = 12 ke 14 adalah C(28, 14) / C(24, 12)
≈ 14,8, dan makin mendekati 16 (= 4²) kalau n makin besar. Hasil kami (×14,0) sedikit di bawahnya karena teks asli
punya beberapa karakter yang cocok, sehingga tidak selalu terjadi dua panggilan. Pada grafik log-log, kurva
rekursif melengkung naik tajam, yang merupakan ciri pertumbuhan eksponensial.

**Perbandingan langsung.** Pada n = 14, iteratif butuh 0,0097 ms dan rekursif 2.519 ms, sekitar **260.000 kali
lebih lambat**, untuk hasil yang sama persis (LCS = 4). Iteratif bahkan menyelesaikan n = 10000 dalam 5,3 detik,
sedangkan rekursif sudah melewati 5 detik di n = 16.

**Kesimpulan.** Untuk deteksi kemiripan judul berita, algoritma **iteratif (Dynamic Programming)** adalah pilihan
yang tepat. Pencarian judul mirip di dataset (tab 2) membandingkan satu judul dengan 5.004 judul dan selesai dalam
kurang dari 0,1 detik. Dengan rekursif, jumlah panggilan pada 300 pasangan judul
acak (per kata) rata-rata sekitar 520.000 dan paling banyak 19,3 juta. Dengan kecepatan sekitar 9,3 juta panggilan per
detik (dari data n = 14), pasangan terberat butuh sekitar 2 detik, dan satu kali pencarian ke 5.004 judul sekitar 4
sampai 5 menit.

## 8. Cara memakai aplikasi

### Tab 1: Bandingkan 2 Judul

![Tab 1](gambar/tab1_bandingkan.png)

1. Isi dua judul, atau klik salah satu contoh pasangan dari dataset.
2. Pilih perbandingan per **kata** atau per **karakter**, dan atur ambang duplikasi.
3. Klik **Hitung kemiripan**.

Hasil yang muncul:
- persentase kemiripan dan status (potensi duplikasi atau tidak), beserta perhitungannya;
- isi LCS, dan kata yang cocok ditandai kuning di kedua judul;
- tabel waktu iteratif vs rekursif untuk pasangan itu, beserta jumlah langkahnya;
- tabel DP lengkap, dengan jalur penelusuran balik ditandai kuning (jika tabel tidak terlalu besar).

Coba bandingkan per **karakter** untuk dua judul yang berbeda (contoh terakhir). Rekursif akan dihentikan setelah
3 detik, sedangkan iteratif selesai dalam sepersekian milidetik.

### Tab 2: Cari Judul Mirip

![Tab 2](gambar/tab2_cari.png)

Ketik sebuah judul. Aplikasi membandingkannya dengan seluruh 5.004 judul di dataset memakai LCS iteratif dan
menampilkan judul paling mirip.

### Tab 3: Uji Running Time

![Tab 3](gambar/tab3_running_time.png)

1. Isi daftar ukuran masukan (maksimal 10000), dipisah koma.
2. Atur batas waktu rekursif per ukuran.
3. Klik **Jalankan pengukuran**. Hasilnya berupa grafik, tabel, dan ringkasan cara membaca hasil.

Ukuran sampai 2000 selesai dalam beberapa detik. Ukuran 5000 dan 10000 bisa butuh puluhan detik, terutama di
server gratis.

### Tab 4: Penjelasan

Ringkasan algoritma dan kompleksitasnya, untuk dibaca saat presentasi.

## 9. Menjalankan di komputer sendiri

1. Pasang Python 3.10 atau lebih baru.
2. Buka terminal di folder proyek, lalu:

   ```bash
   pip install -r requirements.txt
   python app.py
   ```

3. Buka alamat yang muncul, biasanya http://127.0.0.1:7860.

Pengukuran untuk laporan (menulis `hasil/running_time.csv`, `hasil/grafik_running_time.png`,
`hasil/grafik_linear.png`):

```bash
python benchmark.py
python benchmark.py --ukuran 1 10 20 50 100 --batas-rekursif 10
```

Uji kebenaran (membandingkan kedua algoritma dengan *brute force* pada 300 pasangan string acak):

```bash
pip install pytest
python -m pytest
```

## 10. Mengunggah ke GitHub dan Hugging Face

### GitHub

1. Buat repositori baru di https://github.com/new (misalnya `tubes-aka-lcs-judul-berita`), pilih *Public*.
2. Cara termudah: klik **uploading an existing file**, lalu seret semua isi folder proyek (bukan foldernya),
   kemudian **Commit changes**.
3. Atau lewat terminal:

   ```bash
   git init
   git add .
   git commit -m "Tugas besar AKA: LCS kemiripan judul berita"
   git branch -M main
   git remote add origin https://github.com/<username>/tubes-aka-lcs-judul-berita.git
   git push -u origin main
   ```

### Hugging Face Spaces (aplikasi bisa dibuka online)

1. Buat akun di https://huggingface.co, lalu buka https://huggingface.co/new-space.
2. Isi nama Space, pilih SDK **Gradio**, hardware **CPU basic (gratis)**, lalu **Create Space**.
3. Buka tab **Files** → **Add file** → **Upload files**, unggah semua isi folder proyek, lalu **Commit**.
4. Tunggu proses *build* (beberapa menit). Aplikasi akan muncul di tab **App**.

Bagian paling atas `README.md` (di antara tanda `---`) adalah konfigurasi untuk Hugging Face: `sdk: gradio` dan
`app_file: app.py`. Jangan dihapus. Kalau *build* gagal karena versi Gradio, ubah baris `sdk_version` ke versi yang
ditawarkan Hugging Face saat membuat Space.

## 11. Penjelasan kode

| File | Fungsi penting | Isi |
|---|---|---|
| `lcs.py` | `lcs_iteratif(a, b, simpan_tabel)` | Algoritma iteratif. `simpan_tabel=True` menyimpan seluruh tabel (untuk tampilan), `False` hanya dua baris (untuk pengukuran) |
| | `lcs_rekursif(a, b, batas_detik)` | Algoritma rekursif; mengembalikan panjang LCS dan jumlah panggilan; berhenti jika melewati batas waktu |
| | `pasangan_cocok`, `rekonstruksi` | Penelusuran balik tabel untuk isi LCS |
| | `bersihkan`, `jadi_barisan` | Praproses teks |
| | `kemiripan` | Rumus 2·\|LCS\|/(n+m)·100% |
| `benchmark.py` | `jalankan(ukuran, batas_rekursif)` | Mengukur kedua algoritma di tiap ukuran |
| | `buat_grafik`, `buat_grafik_linear` | Membuat grafik |
| `app.py` | `bandingkan`, `cari_mirip`, `uji_running_time` | Fungsi di balik tab 1, 2, 3 |
| `tests/test_lcs.py` | | Uji kebenaran, termasuk perbandingan dengan *brute force* |

## 12. Batasan

- Running time bergantung pada komputer dan isi teks. Angka di dokumen ini diukur di MacBook Air M4. Di komputer
  lain angkanya akan berbeda, tetapi pola kuadratik vs eksponensial tetap sama.
- Rekursif hanya bisa diukur sampai n sekitar 14 sampai 16 karakter. Ini bukan kesalahan program; itulah akibat
  kompleksitas eksponensial.
- Python membatasi kedalaman rekursi (bawaan 1000). Rekursif aman untuk judul berita, tetapi tidak untuk string
  ribuan karakter. Batas ini tidak pernah tercapai di pengukuran karena rekursif sudah dihentikan oleh batas waktu
  jauh sebelumnya.
- LCS hanya melihat kesamaan kata atau karakter, bukan makna. Dua judul dengan sinonim ("ditunda" vs "diundur")
  dianggap berbeda.
- Judul dengan pola tetap bisa ikut terdeteksi walaupun isinya berbeda, misalnya rubrik "Masak Apa Hari Ini:
  ... yang Sedap" (60,9%) atau resep ayam goreng Thailand dan Taiwan (71,4%).
- Dataset adalah sampel 5.004 dari lebih dari 90.000 judul. Repositori sumber tidak mencantumkan lisensi; data
  dipakai untuk keperluan akademik dengan menyebutkan sumbernya.
