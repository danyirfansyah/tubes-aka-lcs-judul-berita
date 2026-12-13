"""
lcs.py
======
Dua algoritma Longest Common Subsequence (LCS) yang dibandingkan di tugas besar ini:

1. lcs_iteratif  -> Dynamic Programming bottom-up (tabel), kompleksitas waktu O(n * m)
2. lcs_rekursif  -> rekursi langsung dari definisi LCS (tanpa memo), kompleksitas waktu O(2^(n+m))
                    pada kasus terburuk

Keduanya menerima dua barisan `a` dan `b`. Barisan bisa berupa string (dibandingkan per karakter)
atau list kata (dibandingkan per kata). Keduanya selalu menghasilkan PANJANG LCS yang sama;
yang berbeda hanya waktu yang dibutuhkan.
"""

import re
import time


# --------------------------------------------------------------------------------------
# Praproses teks
# --------------------------------------------------------------------------------------
def bersihkan(teks):
    """Huruf kecil, buang tanda baca, rapikan spasi. Contoh: 'Kabar Baik!' -> 'kabar baik'."""
    teks = teks.lower()
    teks = re.sub(r"[^0-9a-z\s]", " ", teks)
    return " ".join(teks.split())


def jadi_barisan(teks, satuan="kata"):
    """Ubah teks menjadi barisan yang akan dibandingkan: list kata, atau string karakter."""
    bersih = bersihkan(teks)
    return bersih.split() if satuan == "kata" else bersih


# --------------------------------------------------------------------------------------
# Algoritma 1: ITERATIF (Dynamic Programming bottom-up)
# --------------------------------------------------------------------------------------
def lcs_iteratif(a, b, simpan_tabel=False):
    """
    Mengisi tabel L berukuran (n+1) x (m+1), baris demi baris.
    L[i][j] = panjang LCS dari a[:i] dan b[:j].

        L[i][j] = L[i-1][j-1] + 1               jika a[i-1] == b[j-1]
        L[i][j] = max(L[i-1][j], L[i][j-1])     jika berbeda

    Setiap sel diisi tepat satu kali, jadi ada n*m langkah dasar -> O(n*m).

    simpan_tabel=False : hanya menyimpan 2 baris (hemat memori, dipakai untuk uji running time).
    simpan_tabel=True  : menyimpan seluruh tabel (dipakai untuk menampilkan tabel dan
                         merekonstruksi isi LCS).

    Mengembalikan (panjang_lcs, tabel_atau_None).
    """
    n, m = len(a), len(b)
    if simpan_tabel:
        L = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if a[i - 1] == b[j - 1]:
                    L[i][j] = L[i - 1][j - 1] + 1
                else:
                    L[i][j] = max(L[i - 1][j], L[i][j - 1])
        return L[n][m], L

    sebelum = [0] * (m + 1)
    for i in range(1, n + 1):
        sekarang = [0] * (m + 1)
        ai = a[i - 1]
        for j in range(1, m + 1):
            if ai == b[j - 1]:
                sekarang[j] = sebelum[j - 1] + 1
            else:
                sekarang[j] = sebelum[j] if sebelum[j] >= sekarang[j - 1] else sekarang[j - 1]
        sebelum = sekarang
    return sebelum[m], None


def pasangan_cocok(a, b, L):
    """
    Telusuri tabel dari pojok kanan bawah ke kiri atas.
    Mengembalikan daftar pasangan indeks (i, j) dengan a[i] == b[j] yang membentuk LCS, urut dari depan.
    """
    i, j = len(a), len(b)
    pasangan = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            pasangan.append((i - 1, j - 1))
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    pasangan.reverse()
    return pasangan


def rekonstruksi(a, b, L):
    """Isi LCS (bukan hanya panjangnya), diambil dari tabel hasil lcs_iteratif(..., simpan_tabel=True)."""
    return [a[i] for i, _ in pasangan_cocok(a, b, L)]


# --------------------------------------------------------------------------------------
# Algoritma 2: REKURSIF (langsung dari definisi, tanpa memo)
# --------------------------------------------------------------------------------------
class BatasTerlampaui(Exception):
    """Dilempar jika rekursi melewati batas waktu, supaya aplikasi tidak macet."""


def lcs_rekursif(a, b, batas_detik=None):
    """
    Definisi rekursif LCS(i, j) untuk a[:i] dan b[:j]:

        LCS(0, j) = LCS(i, 0) = 0                                  (basis)
        LCS(i, j) = LCS(i-1, j-1) + 1          jika a[i-1] == b[j-1]
        LCS(i, j) = max(LCS(i-1, j), LCS(i, j-1))   jika berbeda

    Saat karakter berbeda, fungsi memanggil dirinya DUA kali. Submasalah yang sama dihitung
    berulang-ulang, sehingga pada kasus terburuk jumlah panggilan mendekati 2^(n+m).
    Relasi rekurensi kasus terburuk: T(n, m) = T(n-1, m) + T(n, m-1) + c.

    Mengembalikan (panjang_lcs, jumlah_panggilan).
    Melempar BatasTerlampaui jika waktu melewati `batas_detik`.
    """
    panggilan = [0]
    mulai = time.perf_counter()

    def f(i, j):
        panggilan[0] += 1
        if batas_detik is not None and panggilan[0] % 20000 == 0:
            if time.perf_counter() - mulai > batas_detik:
                raise BatasTerlampaui(panggilan[0])
        if i == 0 or j == 0:
            return 0
        if a[i - 1] == b[j - 1]:
            return f(i - 1, j - 1) + 1
        return max(f(i - 1, j), f(i, j - 1))

    return f(len(a), len(b)), panggilan[0]


# --------------------------------------------------------------------------------------
# Ukuran kemiripan
# --------------------------------------------------------------------------------------
def kemiripan(panjang_lcs, n, m):
    """Kemiripan (%) = 2 * |LCS| / (n + m) * 100. Nilai 100% berarti kedua barisan identik."""
    if n + m == 0:
        return 100.0
    return 200.0 * panjang_lcs / (n + m)
