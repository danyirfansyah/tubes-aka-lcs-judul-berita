# ini kode lcs, ada dua cara: iteratif sama rekursif
import re
import time


# ini buat ngecilin huruf, buang tanda baca, sama rapiin spasi
def bersihkan(teks):
    teks = teks.lower()
    teks = re.sub(r"[^0-9a-z\s]", " ", teks)
    return " ".join(teks.split())


# ini buat mecah judul jadi per kata atau per huruf
def jadi_barisan(teks, satuan="kata"):
    bersih = bersihkan(teks)
    return bersih.split() if satuan == "kata" else bersih


# ini cara iteratif, isi tabel dari kecil ke besar
def lcs_iteratif(a, b, simpan_tabel=False):
    n, m = len(a), len(b)
    # kalau mau lihat tabelnya, semua baris disimpan
    if simpan_tabel:
        L = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if a[i - 1] == b[j - 1]:
                    L[i][j] = L[i - 1][j - 1] + 1
                else:
                    L[i][j] = max(L[i - 1][j], L[i][j - 1])
        return L[n][m], L

    # kalau cuma butuh panjangnya, cukup simpan dua baris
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


# ini nelusurin tabel dari kanan bawah buat cari kata yang cocok
def pasangan_cocok(a, b, L):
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


# ini buat ngambil isi lcs nya
def rekonstruksi(a, b, L):
    return [a[i] for i, _ in pasangan_cocok(a, b, L)]


# ini error kalau rekursifnya kelamaan
class BatasTerlampaui(Exception):
    pass


# ini cara rekursif, tanpa memo jadi banyak hitungan yang diulang
def lcs_rekursif(a, b, batas_detik=None):
    panggilan = [0]
    mulai = time.perf_counter()

    def f(i, j):
        panggilan[0] += 1
        if batas_detik is not None and panggilan[0] % 20000 == 0:
            if time.perf_counter() - mulai > batas_detik:
                raise BatasTerlampaui(panggilan[0])
        # kalau salah satunya habis, berarti 0
        if i == 0 or j == 0:
            return 0
        # kalau sama tambah 1, kalau beda coba dua-duanya ambil yang paling besar
        if a[i - 1] == b[j - 1]:
            return f(i - 1, j - 1) + 1
        return max(f(i - 1, j), f(i, j - 1))

    return f(len(a), len(b)), panggilan[0]


# ini ngitung persen kemiripannya
def kemiripan(panjang_lcs, n, m):
    if n + m == 0:
        return 100.0
    return 200.0 * panjang_lcs / (n + m)
