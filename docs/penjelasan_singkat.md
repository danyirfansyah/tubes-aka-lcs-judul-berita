## Masalah

Portal berita sering memuat beberapa artikel tentang peristiwa yang sama dengan judul yang hanya sedikit berbeda.
Aplikasi ini mengukur **seberapa mirip dua judul berita** untuk mendeteksi potensi duplikasi, memakai
**Longest Common Subsequence (LCS)**: barisan terpanjang yang muncul di kedua judul dengan urutan yang sama
(tidak harus bersebelahan).

Contoh per kata:

- Judul 1: olimpiade tokyo 2020 **resmi** ditunda tahun depan
- Judul 2: **pm jepang** olimpiade tokyo 2020 ditunda tahun depan
- LCS: `olimpiade tokyo 2020 ditunda tahun depan` (6 kata)
- Kemiripan = 2 × 6 / (7 + 8) × 100% = **80%**

## Algoritma 1: Iteratif (Dynamic Programming)

```
for i = 1 to n:
    for j = 1 to m:
        if a[i] == b[j]:  L[i][j] = L[i-1][j-1] + 1
        else:             L[i][j] = max(L[i-1][j], L[i][j-1])
return L[n][m]
```

Setiap sel tabel diisi tepat satu kali dengan kerja konstan, jadi ada n·m langkah.

- T(n, m) = Σᵢ₌₁ⁿ Σⱼ₌₁ᵐ c = c·n·m → **O(n·m)**; untuk n = m: **O(n²)**
- Memori: O(n·m) bila seluruh tabel disimpan, O(m) bila hanya dua baris (dipakai saat uji running time).

## Algoritma 2: Rekursif (langsung dari definisi, tanpa memo)

```
LCS(i, j):
    if i == 0 or j == 0:   return 0
    if a[i] == b[j]:       return LCS(i-1, j-1) + 1
    return max(LCS(i-1, j), LCS(i, j-1))
```

Saat dua elemen berbeda, fungsi memanggil dirinya **dua kali**, dan submasalah yang sama dihitung berulang.

- Kasus terburuk (tidak ada elemen yang cocok): T(n, m) = T(n−1, m) + T(n, m−1) + c
- Jumlah panggilan = 2·C(n+m, n) − 1, dibatasi atas oleh 2ⁿ⁺ᵐ → **O(2ⁿ⁺ᵐ)** (eksponensial). Untuk n = m, naik sekitar 4 kali setiap n bertambah 1
- Kasus terbaik (kedua string identik): hanya n + 1 panggilan, O(n). Karena itu hasil pengukuran bergantung isi teks.

## Kenapa iteratif lebih tepat untuk kasus ini

Judul berita rata-rata 9 kata. Rekursif masih cepat untuk judul yang sangat mirip, tetapi melambat tajam
untuk judul yang berbeda. Mencari judul mirip di antara ribuan judul berarti ribuan perbandingan, jadi hanya
algoritma O(n·m) yang layak dipakai. Rekursif bisa dipercepat dengan memoization (menyimpan hasil LCS(i, j)),
yang membuatnya O(n·m) juga, tetapi itu pada dasarnya Dynamic Programming top-down.
