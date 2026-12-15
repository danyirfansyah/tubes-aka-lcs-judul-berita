"""
app.py
======
Aplikasi web (Gradio) untuk tugas besar Analisis Kompleksitas Algoritma:
"Deteksi kemiripan dua judul berita dengan Longest Common Subsequence (LCS)".

Tab di aplikasi:
1. Bandingkan 2 Judul  : hitung kemiripan dua judul, tampilkan LCS dan tabel DP,
                         serta waktu algoritma iteratif vs rekursif untuk pasangan itu.
2. Cari Judul Mirip    : cari judul paling mirip di dataset (5.004 judul detik.com).
3. Uji Running Time    : ukur running time kedua algoritma di berbagai ukuran masukan + grafik.
4. Penjelasan          : ringkasan algoritma dan kompleksitasnya.

Jalankan:  python app.py   lalu buka alamat yang muncul (biasanya http://127.0.0.1:7860)
"""

import csv
import html
import os
import time

import gradio as gr

from benchmark import buat_grafik, jalankan, korpus_judul, ukur
from lcs import (BatasTerlampaui, jadi_barisan, kemiripan, lcs_iteratif, lcs_rekursif,
                 pasangan_cocok)

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATASET = os.path.join(FOLDER, "data", "judul_berita_sampel.csv")

with open(DATASET, encoding="utf-8") as f:
    DATA = list(csv.DictReader(f))
KORPUS = korpus_judul(DATASET)

CONTOH = [
    ["Menggenggam Galaxy Z Flip, Ponsel Layar Lipat Imut Harga Rp 21 Juta",
     "Galaxy Z Flip, Ponsel Layar Lipat Harga Rp 21 Juta"],
    ["Olimpiade Tokyo 2020 Resmi Ditunda Tahun Depan",
     "PM Jepang: Olimpiade Tokyo 2020 Ditunda Tahun Depan"],
    ["Kapan Duit Nasabah Jiwasraya Balik?",
     "Nasib Duit Nasabah Jiwasraya, Kapan Balik?"],
    ["Resep Ayam Goreng Thailand yang Gurih Renyah",
     "Resep Ayam Goreng Taiwan yang Krispi Gurih"],
    ["Bocoran Bill Gates Soal Pembuatan Vaksin Corona",
     "Harga Emas Hari Ini Turun, Dijual Rp 924.000/Gram"],
]

WARNA_COCOK = "#ffe08a"


# --------------------------------------------------------------------------------------
# Tab 1: bandingkan dua judul
# --------------------------------------------------------------------------------------
def tampil_barisan(seq, indeks_cocok, satuan):
    """Tulis barisan dengan elemen yang termasuk LCS diberi latar kuning."""
    potong = []
    for k, x in enumerate(seq):
        teks = html.escape(x if x != " " else " ")
        if k in indeks_cocok:
            potong.append(f"<mark style='background:{WARNA_COCOK};padding:0 2px;border-radius:3px'>{teks}</mark>")
        else:
            potong.append(teks)
    return (" " if satuan == "kata" else "").join(potong)


def tabel_dp_html(a, b, L, jalur):
    """Tabel DP sebagai HTML. Sel yang dilalui saat rekonstruksi LCS diberi warna."""
    sel_jalur = {(i + 1, j + 1) for i, j in jalur}
    gaya_sel = "border:1px solid #ccc;padding:3px 6px;text-align:center;font-family:monospace;font-size:12px"
    kepala = "".join(f"<th style='{gaya_sel};background:#eef3fa'>{html.escape(x)}</th>" for x in [""] + list(b))
    baris = [f"<tr><th style='{gaya_sel};background:#eef3fa'></th>{kepala}</tr>"]
    for i in range(len(a) + 1):
        label = "" if i == 0 else html.escape(a[i - 1])
        isi = []
        for j in range(len(b) + 1):
            latar = f"background:{WARNA_COCOK};font-weight:bold" if (i, j) in sel_jalur else ""
            isi.append(f"<td style='{gaya_sel};{latar}'>{L[i][j]}</td>")
        baris.append(f"<tr><th style='{gaya_sel};background:#eef3fa'>{label}</th>{''.join(isi)}</tr>")
    return ("<div style='overflow-x:auto'><table style='border-collapse:collapse'>"
            + "".join(baris) + "</table></div>")


def bandingkan(judul1, judul2, satuan, ambang):
    if not judul1.strip() or not judul2.strip():
        return "<p>Isi kedua judul terlebih dahulu.</p>", "", ""
    a = jadi_barisan(judul1, satuan)
    b = jadi_barisan(judul2, satuan)

    panjang, L = lcs_iteratif(a, b, simpan_tabel=True)
    jalur = pasangan_cocok(a, b, L)
    persen = kemiripan(panjang, len(a), len(b))
    duplikat = persen >= ambang
    isi_lcs = (" ".join(a[i] for i, _ in jalur) if satuan == "kata" else "".join(a[i] for i, _ in jalur))

    warna = "#b3261e" if duplikat else "#1d7a45"
    status = "POTENSI DUPLIKASI" if duplikat else "Tidak terindikasi duplikasi"
    unit = "kata" if satuan == "kata" else "karakter"
    ringkas = f"""
<div style='font-size:15px;line-height:1.6'>
  <div style='font-size:28px;font-weight:700;color:{warna}'>{persen:.1f}% &nbsp;<span style='font-size:16px'>{status}</span></div>
  <div>Ambang: {ambang:.0f}% &nbsp;·&nbsp; Panjang LCS: <b>{panjang}</b> {unit} &nbsp;·&nbsp;
       Panjang judul: {len(a)} dan {len(b)} {unit}</div>
  <div>Rumus: kemiripan = 2 × |LCS| / (n + m) × 100% = 2 × {panjang} / ({len(a)} + {len(b)}) × 100% = <b>{persen:.1f}%</b></div>
  <div style='margin-top:8px'><b>Isi LCS:</b> <code>{html.escape(isi_lcs) or '(kosong)'}</code></div>
  <div style='margin-top:8px'><b>Judul 1:</b> {tampil_barisan(a, {i for i, _ in jalur}, satuan)}</div>
  <div><b>Judul 2:</b> {tampil_barisan(b, {j for _, j in jalur}, satuan)}</div>
</div>"""

    # Bandingkan waktu kedua algoritma pada pasangan judul ini
    t_it, _ = ukur(lambda: lcs_iteratif(a, b))
    try:
        t_rek, (panjang_r, panggilan) = ukur(lambda: lcs_rekursif(a, b, batas_detik=3.0), ulang_minimal_detik=0.05)
        assert panjang_r == panjang
        rek = (f"| Rekursif (tanpa memo) | {t_rek * 1000:.4f} ms | {panggilan:,} panggilan fungsi | {panjang_r} |")
        rasio = f"Rekursif **{t_rek / t_it:,.1f}× lebih lambat** untuk pasangan judul ini."
    except BatasTerlampaui as e:
        rek = f"| Rekursif (tanpa memo) | > 3 detik, dihentikan | > {e.args[0]:,} panggilan | - |"
        rasio = "Rekursif dihentikan karena terlalu lama. Ini contoh pertumbuhan eksponensial."
    waktu = f"""
### Waktu kedua algoritma untuk pasangan ini
| Algoritma | Running time | Langkah dasar | Panjang LCS |
|---|---|---|---|
| Iteratif (DP) | {t_it * 1000:.4f} ms | {len(a)} × {len(b)} = {len(a) * len(b):,} sel tabel | {panjang} |
{rek}

{rasio}
"""
    if len(a) <= 45 and len(b) <= 45:
        tabel = ("<p><b>Tabel DP</b> (baris = judul 1, kolom = judul 2). "
                 "Sel kuning adalah jalur LCS hasil penelusuran balik dari pojok kanan bawah.</p>"
                 + tabel_dp_html(a, b, L, jalur))
    else:
        tabel = "<p>Tabel DP tidak ditampilkan karena terlalu besar (lebih dari 45 elemen). Coba satuan <i>kata</i>.</p>"
    return ringkas, waktu, tabel


# --------------------------------------------------------------------------------------
# Tab 2: cari judul paling mirip di dataset
# --------------------------------------------------------------------------------------
def cari_mirip(judul, jumlah):
    if not judul.strip():
        return [], "Isi judul terlebih dahulu."
    q = jadi_barisan(judul, "kata")
    hasil = []
    t0 = time.perf_counter()
    for baris in DATA:
        b = jadi_barisan(baris["title"], "kata")
        panjang, _ = lcs_iteratif(q, b)
        hasil.append((kemiripan(panjang, len(q), len(b)), panjang, baris["title"], baris["category"]))
    durasi = time.perf_counter() - t0
    hasil.sort(key=lambda x: -x[0])
    tabel = [[f"{p:.1f}%", l, t, c] for p, l, t, c in hasil[:int(jumlah)]]
    info = (f"Membandingkan dengan {len(DATA):,} judul memakai LCS iteratif selesai dalam {durasi:.2f} detik. "
            f"LCS rekursif tidak dipakai di sini karena untuk judul panjang satu pasangan saja bisa butuh detik-an.")
    return tabel, info


# --------------------------------------------------------------------------------------
# Tab 3: uji running time
# --------------------------------------------------------------------------------------
def uji_running_time(teks_ukuran, batas_rekursif, progress=gr.Progress()):
    try:
        ukuran = sorted({int(x) for x in teks_ukuran.replace(",", " ").split()})
    except ValueError:
        return None, [], "Ukuran harus berupa bilangan bulat dipisah koma, contoh: 1, 10, 20, 50"
    if not ukuran or ukuran[0] < 1:
        return None, [], "Ukuran minimal 1."
    if ukuran[-1] > 10000:
        return None, [], "Ukuran maksimal 10000 supaya server tidak kehabisan waktu."

    selesai = [0]

    def laporan(h):
        selesai[0] += 1
        progress((selesai[0], len(ukuran)), desc=f"Selesai n = {h['n']}")

    hasil = jalankan(ukuran, batas_rekursif, korpus=KORPUS, laporan=laporan)
    fig = buat_grafik(hasil)
    tabel = [[h["n"], f"{h['iteratif_detik'] * 1000:.4f}", f"{h['langkah_iteratif']:,}",
              "-" if h["rekursif_detik"] is None else f"{h['rekursif_detik'] * 1000:.4f}",
              "-" if h["panggilan_rekursif"] is None else f"{h['panggilan_rekursif']:,}",
              h["lcs"], h["status_rekursif"]] for h in hasil]
    return fig, tabel, ringkasan(hasil)


def ringkasan(hasil):
    rek = [h for h in hasil if h["rekursif_detik"] is not None and h["n"] >= 2]
    teks = ["### Cara membaca hasil",
            "- **Iteratif**: jumlah langkah = n × n. Kalau n dikali 10, waktunya kira-kira dikali 100 (kuadratik, O(n²) karena m = n).",
            "- **Rekursif**: waktunya kira-kira berlipat setiap n bertambah sedikit (eksponensial). Ia dihentikan begitu melewati batas waktu, "
            "dan ukuran yang lebih besar tidak dijalankan."]
    if len(rek) >= 2:
        a, b = rek[-2], rek[-1]
        if a["panggilan_rekursif"]:
            teks.append(f"- Contoh dari hasil ini: dari n = {a['n']} ke n = {b['n']}, panggilan rekursif naik "
                        f"{b['panggilan_rekursif'] / a['panggilan_rekursif']:,.1f}× "
                        f"({a['panggilan_rekursif']:,} → {b['panggilan_rekursif']:,}).")
    besar = [h for h in hasil if h["n"] >= 100]
    if len(besar) >= 2:
        a, b = besar[0], besar[-1]
        teks.append(f"- Iteratif dari n = {a['n']} ke n = {b['n']} (×{b['n'] / a['n']:g}): waktu naik "
                    f"{b['iteratif_detik'] / a['iteratif_detik']:,.0f}×, langkah naik {b['langkah_iteratif'] / a['langkah_iteratif']:,.0f}×.")
    return "\n".join(teks)


# --------------------------------------------------------------------------------------
# Tampilan
# --------------------------------------------------------------------------------------
PENJELASAN = open(os.path.join(FOLDER, "docs", "penjelasan_singkat.md"), encoding="utf-8").read()

with gr.Blocks(title="LCS Kemiripan Judul Berita") as demo:
    gr.Markdown(
        "# Deteksi Kemiripan Judul Berita dengan LCS\n"
        "Tugas Besar Analisis Kompleksitas Algoritma · membandingkan **LCS iteratif (Dynamic Programming)** "
        "dan **LCS rekursif** · dataset: judul berita detik.com (Indonesian News Title)."
    )

    with gr.Tab("1. Bandingkan 2 Judul"):
        with gr.Row():
            judul1 = gr.Textbox(label="Judul berita 1", lines=2)
            judul2 = gr.Textbox(label="Judul berita 2", lines=2)
        with gr.Row():
            satuan = gr.Radio(["kata", "karakter"], value="kata", label="Bandingkan per")
            ambang = gr.Slider(10, 100, value=60, step=5, label="Ambang potensi duplikasi (%)")
        tombol1 = gr.Button("Hitung kemiripan", variant="primary")
        gr.Examples(CONTOH, inputs=[judul1, judul2], label="Contoh pasangan judul dari dataset")
        keluar_ringkas = gr.HTML()
        keluar_waktu = gr.Markdown()
        keluar_tabel = gr.HTML()
        tombol1.click(bandingkan, [judul1, judul2, satuan, ambang], [keluar_ringkas, keluar_waktu, keluar_tabel])

    with gr.Tab("2. Cari Judul Mirip"):
        gr.Markdown(f"Cari judul yang paling mirip di dataset ({len(DATA):,} judul detik.com, 9 kategori).")
        kueri = gr.Textbox(label="Judul yang dicari", value="Pemerintah Rilis Aplikasi Pantau Corona")
        jumlah = gr.Slider(5, 30, value=10, step=1, label="Tampilkan berapa judul teratas")
        tombol2 = gr.Button("Cari", variant="primary")
        info2 = gr.Markdown()
        tabel2 = gr.Dataframe(headers=["Kemiripan", "Panjang LCS (kata)", "Judul", "Kategori"], wrap=True)
        tombol2.click(cari_mirip, [kueri, jumlah], [tabel2, info2])

    with gr.Tab("3. Uji Running Time"):
        gr.Markdown(
            "Ukuran masukan **n** = panjang tiap string (karakter). Kedua string diambil dari potongan judul berita asli. "
            "Rekursif dihentikan begitu satu ukuran melewati batas waktu; ukuran yang lebih besar tidak dijalankan untuknya.\n\n"
            "Ukuran sampai 2000 selesai dalam hitungan detik. Ukuran 5000 dan 10000 bisa butuh puluhan detik di server gratis."
        )
        teks_ukuran = gr.Textbox(label="Ukuran masukan (pisahkan dengan koma)",
                                 value="1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 50, 100, 200, 500, 1000, 2000")
        batas = gr.Slider(1, 10, value=3, step=1, label="Batas waktu rekursif per ukuran (detik)")
        tombol3 = gr.Button("Jalankan pengukuran", variant="primary")
        grafik = gr.Plot(label="Grafik running time")
        tabel3 = gr.Dataframe(headers=["n", "Iteratif (ms)", "Langkah iteratif", "Rekursif (ms)",
                                       "Panggilan rekursif", "Panjang LCS", "Status rekursif"], wrap=True)
        ringkas3 = gr.Markdown()
        tombol3.click(uji_running_time, [teks_ukuran, batas], [grafik, tabel3, ringkas3])

    with gr.Tab("4. Penjelasan"):
        gr.Markdown(PENJELASAN)

if __name__ == "__main__":
    demo.launch()
