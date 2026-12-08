# Cek Kemiripan Judul Berita

Tugas Besar Analisis Kompleksitas Algoritma, topik 136

Aplikasi ini mengecek seberapa mirip dua judul berita. caranya pakai LCS, yaitu mencari urutan kata atau huruf terpanjang yang sama di kedua judul

LCS-nya kami buat dengan dua cara, lalu kami bandingkan mana yang lebih cepat:

- Iteratif: hasil hitungan disimpan di tabel, jadi tidak perlu dihitung ulang. kompleksitasnya O(n·m)
- Rekursif: fungsi memanggil dirinya sendiri, dan banyak hitungan yang diulang. kompleksitas terburuknya O(2ⁿ⁺ᵐ)

![Tampilan aplikasi](docs/gambar/tab1_bandingkan.png)

## Isi aplikasi

- Bandingkan dua judul dan lihat persentase kemiripannya
- Cari judul yang mirip dari 5.004 judul berita
- Uji waktu jalan kedua cara
- Baca penjelasan singkat algoritmanya

## Cara menjalankan

Pastikan sudah ada Python 3.10 ke atas. buka terminal di folder proyek ini, lalu ketik:

```bash
pip install -r requirements.txt
python app.py
```

Setelah itu buka http://127.0.0.1:7860 di peramban (Chrome, Edge, atau lainnya)

Kalau mau mengukur waktu jalan dan membuat grafiknya (hasilnya masuk ke folder `hasil/`):

```bash
python benchmark.py
```

Kalau mau mencoba apakah algoritmanya benar:

```bash
pip install pytest
python -m pytest
```

## Hasilnya

n adalah panjang data yang dibandingkan

| n | Iteratif | Rekursif |
|---:|---:|---:|
| 10 | 0,01 ms | 16,7 ms |
| 14 | 0,01 ms | 3,2 detik |
| 16 | 0,02 ms | lebih dari 5 detik, dihentikan |
| 10000 | 8,1 detik | tidak dijalankan |

Jadi cara iteratif jauh lebih cepat. cara rekursif sudah kewalahan walaupun datanya masih kecil

![Grafik waktu jalan](hasil/grafik_running_time.png)

Penjelasan lengkapnya ada di [docs/DOKUMENTASI.md](docs/DOKUMENTASI.md)

## Sumber data

Judul beritanya dari detik.com, diambil dari [kumpulan data judul berita Indonesia](https://github.com/ibamibrahim/dataset-judul-berita-indonesia) buatan Ibrahim. kami hanya pakai sebagian, yaitu 5.004 judul. data aslinya tidak mencantumkan lisensi, jadi kami pakai hanya untuk tugas kuliah

## Anggota kelompok

- Dany Irfansyah - 103012680004
- Arya Meidi Abiyasa - 103012680024
