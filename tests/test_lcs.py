# ini buat ngetes kode lcs nya bener atau nggak
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lcs import (BatasTerlampaui, bersihkan, jadi_barisan, kemiripan, lcs_iteratif,
                 lcs_rekursif, rekonstruksi)


# ini nyoba semua kemungkinan, buat pembanding
def lcs_brute_force(a, b):
    terbaik = 0
    for r in range(len(a) + 1):
        for idx in itertools.combinations(range(len(a)), r):
            kandidat = [a[i] for i in idx]
            it = iter(b)
            if all(x in it for x in kandidat):
                terbaik = max(terbaik, r)
    return terbaik


# ini ngecek urutan s ada di dalam t atau nggak
def adalah_subsekuens(s, t):
    it = iter(t)
    return all(x in it for x in s)


# tes pakai contoh dari buku
def test_contoh_buku():
    assert lcs_iteratif("ABCBDAB", "BDCABA")[0] == 4
    assert lcs_rekursif("ABCBDAB", "BDCABA")[0] == 4


# tes kalau kosong, sama persis, atau beda semua
def test_kasus_tepi():
    for a, b, harap in [("", "", 0), ("abc", "", 0), ("", "abc", 0), ("abc", "abc", 3), ("abc", "def", 0)]:
        assert lcs_iteratif(a, b)[0] == harap
        assert lcs_iteratif(a, b, simpan_tabel=True)[0] == harap
        assert lcs_rekursif(a, b)[0] == harap


# tes pakai data acak, hasilnya harus sama kayak brute force
def test_acak_dibanding_brute_force():
    rng = random.Random(7)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        harap = lcs_brute_force(a, b)
        p1, _ = lcs_iteratif(a, b)
        p2, L = lcs_iteratif(a, b, simpan_tabel=True)
        p3, _ = lcs_rekursif(a, b)
        assert p1 == p2 == p3 == harap
        isi = rekonstruksi(a, b, L)
        assert len(isi) == harap and adalah_subsekuens(isi, a) and adalah_subsekuens(isi, b)


# tes pakai judul berita, dibandingin per kata
def test_per_kata():
    a = jadi_barisan("Olimpiade Tokyo 2020 Resmi Ditunda Tahun Depan")
    b = jadi_barisan("PM Jepang: Olimpiade Tokyo 2020 Ditunda Tahun Depan")
    panjang, L = lcs_iteratif(a, b, simpan_tabel=True)
    assert rekonstruksi(a, b, L) == ["olimpiade", "tokyo", "2020", "ditunda", "tahun", "depan"]
    assert round(kemiripan(panjang, len(a), len(b)), 1) == 80.0


# tes fungsi bersihin teks
def test_bersihkan():
    assert bersihkan("Kabar Baik!  3 Pasien, Sembuh") == "kabar baik 3 pasien sembuh"


# tes rekursifnya beneran berhenti kalau kelamaan
def test_batas_waktu_rekursif():
    a = "abcdefghijklmnopqrstuvwxyz"
    b = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    try:
        lcs_rekursif(a, b, batas_detik=0.01)
        assert False
    except BatasTerlampaui:
        pass
