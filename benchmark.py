"""
benchmark.py
============
Mengukur running time LCS iteratif vs LCS rekursif untuk berbagai ukuran masukan n,
lalu menyimpan tabel (CSV) dan grafik (PNG) ke folder `hasil/`.

Ukuran masukan n = panjang masing-masing string (jumlah karakter). Kedua string diambil dari
potongan judul berita asli di dataset, jadi isinya teks sungguhan, bukan huruf acak.

Cara pakai (dari folder proyek):
    python benchmark.py                          # ukuran bawaan, sampai 10000
    python benchmark.py --ukuran 1 10 20 50 100  # ukuran sendiri
    python benchmark.py --batas-rekursif 10      # batas waktu rekursif per ukuran (detik)
"""

import argparse
import csv
import os
import statistics
import time

from lcs import BatasTerlampaui, bersihkan, lcs_iteratif, lcs_rekursif

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATASET = os.path.join(FOLDER, "data", "judul_berita_sampel.csv")

UKURAN_BAWAAN = [1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]


def korpus_judul(path=DATASET):
    """Gabungkan semua judul (sudah dibersihkan) menjadi satu teks panjang."""
    with open(path, encoding="utf-8") as f:
        judul = [bersihkan(baris["title"]) for baris in csv.DictReader(f)]
    return " ".join(judul)


def pasangan_input(korpus, n):
    """Dua potongan teks sepanjang n karakter dari bagian korpus yang berbeda."""
    tengah = len(korpus) // 2
    return korpus[:n], korpus[tengah:tengah + n]


def ukur(fungsi, ulang_minimal_detik=0.2, maks_ulang=1000):
    """Jalankan fungsi berulang kali sampai total >= ulang_minimal_detik, kembalikan rata-rata (detik)."""
    waktu = []
    total = 0.0
    while total < ulang_minimal_detik and len(waktu) < maks_ulang:
        t0 = time.perf_counter()
        hasil = fungsi()
        dt = time.perf_counter() - t0
        waktu.append(dt)
        total += dt
    return statistics.mean(waktu), hasil


def jalankan(ukuran, batas_rekursif=5.0, korpus=None, laporan=None):
    """
    Mengembalikan list baris hasil:
    {n, iteratif_detik, langkah_iteratif, rekursif_detik, panggilan_rekursif, lcs, status_rekursif}
    """
    korpus = korpus or korpus_judul()
    hasil = []
    rekursif_berhenti = False
    for n in ukuran:
        a, b = pasangan_input(korpus, n)
        t_it, (panjang, _) = ukur(lambda: lcs_iteratif(a, b))
        baris = {
            "n": n,
            "iteratif_detik": t_it,
            "langkah_iteratif": len(a) * len(b),
            "rekursif_detik": None,
            "panggilan_rekursif": None,
            "lcs": panjang,
            "status_rekursif": "",
        }
        if rekursif_berhenti:
            baris["status_rekursif"] = "tidak dijalankan"
        else:
            try:
                t_rek, (panjang_r, panggilan) = ukur(lambda: lcs_rekursif(a, b, batas_detik=batas_rekursif),
                                                     ulang_minimal_detik=0.05)
                assert panjang_r == panjang, "Hasil rekursif dan iteratif harus sama"
                baris["rekursif_detik"] = t_rek
                baris["panggilan_rekursif"] = panggilan
                baris["status_rekursif"] = "selesai"
            except BatasTerlampaui as e:
                baris["status_rekursif"] = f"dihentikan: > {batas_rekursif:g} detik ({e.args[0]:,} panggilan)"
                rekursif_berhenti = True
        hasil.append(baris)
        if laporan:
            laporan(baris)
    return hasil


def buat_grafik(hasil, path_png=None):
    """Grafik running time (sumbu y logaritmik) untuk kedua algoritma."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=120)
    n_it = [h["n"] for h in hasil]
    t_it = [h["iteratif_detik"] * 1000 for h in hasil]
    rek = [h for h in hasil if h["rekursif_detik"] is not None]
    ax.plot(n_it, t_it, marker="o", color="#1f4e8c", label="Iteratif (DP)  O(n·m)")
    if rek:
        ax.plot([h["n"] for h in rek], [h["rekursif_detik"] * 1000 for h in rek],
                marker="s", color="#c0392b", label="Rekursif (tanpa memo)  O(2^(n+m))")
        stop = [h for h in hasil if h["status_rekursif"].startswith("dihentikan")]
        if stop:
            ax.axvline(stop[0]["n"], color="#c0392b", linestyle=":", linewidth=1)
            ax.annotate(f"rekursif dihentikan\ndi n = {stop[0]['n']}", xy=(stop[0]["n"], max(t_it)),
                        fontsize=8, color="#c0392b", ha="left", va="top")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Ukuran masukan n (karakter per string, skala log)")
    ax.set_ylabel("Running time (milidetik, skala log)")
    ax.set_title("Running time LCS: iteratif vs rekursif")
    ax.grid(True, which="major", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    if path_png:
        fig.savefig(path_png)
    return fig


def buat_grafik_linear(hasil, path_png=None):
    """Dua grafik skala biasa (linear), satu per algoritma, untuk melihat bentuk kurvanya di laporan."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (k1, k2) = plt.subplots(1, 2, figsize=(10, 4), dpi=120)
    k1.plot([h["n"] for h in hasil], [h["iteratif_detik"] * 1000 for h in hasil], marker="o", color="#1f4e8c")
    k1.set_title("Iteratif (DP): kurva kuadratik")
    k1.set_xlabel("n (karakter)")
    k1.set_ylabel("Running time (ms)")
    k1.grid(True, alpha=0.3)
    rek = [h for h in hasil if h["rekursif_detik"] is not None]
    k2.plot([h["n"] for h in rek], [h["rekursif_detik"] * 1000 for h in rek], marker="s", color="#c0392b")
    k2.set_title("Rekursif tanpa memo: kurva eksponensial")
    k2.set_xlabel("n (karakter)")
    k2.set_ylabel("Running time (ms)")
    k2.grid(True, alpha=0.3)
    fig.tight_layout()
    if path_png:
        fig.savefig(path_png)
    return fig


def simpan_csv(hasil, path):
    kolom = ["n", "iteratif_detik", "langkah_iteratif", "rekursif_detik", "panggilan_rekursif", "lcs", "status_rekursif"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=kolom)
        w.writeheader()
        w.writerows(hasil)


def main():
    p = argparse.ArgumentParser(description="Uji running time LCS iteratif vs rekursif")
    p.add_argument("--ukuran", type=int, nargs="+", default=UKURAN_BAWAAN)
    p.add_argument("--batas-rekursif", type=float, default=5.0, help="batas waktu rekursif per ukuran (detik)")
    args = p.parse_args()

    os.makedirs(os.path.join(FOLDER, "hasil"), exist_ok=True)

    def cetak(h):
        rek = f"{h['rekursif_detik'] * 1000:12.3f} ms" if h["rekursif_detik"] is not None else f"{'-':>15}"
        print(f"n={h['n']:>6} | iteratif {h['iteratif_detik'] * 1000:12.3f} ms | rekursif {rek} | {h['status_rekursif']}")

    hasil = jalankan(args.ukuran, args.batas_rekursif, laporan=cetak)
    simpan_csv(hasil, os.path.join(FOLDER, "hasil", "running_time.csv"))
    buat_grafik(hasil, os.path.join(FOLDER, "hasil", "grafik_running_time.png"))
    buat_grafik_linear(hasil, os.path.join(FOLDER, "hasil", "grafik_linear.png"))
    print("Tersimpan: hasil/running_time.csv, hasil/grafik_running_time.png, hasil/grafik_linear.png")


if __name__ == "__main__":
    main()
