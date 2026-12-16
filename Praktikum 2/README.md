# The Knight's Tour

Program Python untuk mencari **rute perjalanan kuda** pada papan catur 8 × 8. Kuda diletakkan di satu kotak, lalu bergerak dengan aturan kuda (huruf "L") sampai **seluruh 64 kotak** terlewati tepat satu kali.

Ada dua jenis perjalanan:

| Jenis | Keterangan |
|-------|------------|
| **Open tour**   | Perjalanan berhenti di kotak mana saja |
| **Closed tour** | Kotak terakhir harus bisa **menyerang** kotak awal (kembali ke awal), membentuk siklus |

> **Closed tour** artinya kotak terakhir masih berjarak satu langkah kuda dari kotak awal, sehingga kalau diteruskan kuda bisa kembali ke titik awal.

---

## Algoritma

Program memakai **aturan Warnsdorff**:

- Dari kotak sekarang, lihat semua langkah sah (8 arah gerakan kuda).
- Pilih kotak yang **jumlah langkah lanjutannya paling sedikit**, supaya kotak "sempit" di sudut/pinggir tidak tertinggal.
- Lanjutkan sampai semua kotak terisi.

Aturan Warnsdorff bersifat *greedy*, jadi kadang bisa **jalan buntu** (berhenti sebelum 64 kotak) atau untuk closed tour berakhir di kotak yang tidak menyerang kotak awal. Karena itu pencarian diulang beberapa kali (maksimal 2000 percobaan). Setiap percobaan, langkah yang nilainya seri diacak, sehingga hasilnya berbeda-beda sampai ketemu rute yang cocok.

---

## Fitur

- Menu pilih **open tour** atau **closed tour**.
- Input titik awal kuda (default `1 1` di sudut kiri atas).
- Menampilkan **papan** berisi nomor urutan langkah dan daftar **rute** koordinat.
- Menyimpan **gambar rute** (PNG) seperti pada soal, lengkap dengan garis putus-putus untuk closed tour.
- Menampilkan **animasi live**: kuda bergerak kotak demi kotak di jendela matplotlib, sekaligus menyimpan **GIF** animasinya.

---

## Cara Menjalankan

**Kebutuhan:** Python 3 dan library `matplotlib`.

```bash
pip install matplotlib
```

Jalankan program:

```bash
python knight_tour.py
```

Jika `python` tidak dikenali (macOS/Linux), pakai:

```bash
python3 knight_tour.py
```

**Alur penggunaan:**

1. Pilih menu: `1` open tour, `2` closed tour, atau `3` keluar.
2. Masukkan titik awal, misalnya `1 1` (baris kolom). Tekan Enter untuk memakai default.
3. Program menampilkan papan, rute, menyimpan gambar `rute_<jenis>_<baris>-<kolom>.png`, lalu membuka **jendela animasi live** dan menyimpan `animasi_<jenis>_<baris>-<kolom>.gif`.
4. Tutup jendela animasi untuk kembali ke menu.

---

## Contoh

```
=== THE KNIGHT'S TOUR ===
1. Open tour
2. Closed tour
3. Keluar
Pilih menu: 2
Titik awal kuda (baris kolom 1-8) [Enter = 1 1]: 1 1

Papan perjalanan kuda (angka = urutan langkah):
   1  52  15  32  59  28  13  30
  16  33  64  51  14  31  58  27
  63   2  53  46  55  60  29  12
  34  17  48  61  50  45  26  57
   3  62  43  54  47  56  11  40
  18  35  20  49  44  41   8  25
  21   4  37  42  23   6  39  10
  36  19  22   5  38   9  24   7

Rute : (1,1) -> (3,2) -> ... -> (3,1) -> (2,3)
Jenis : Closed tour (kotak akhir bisa menyerang kotak awal)
Rute ditemukan pada percobaan ke-22

Gambar rute disimpan sebagai: rute_closed_1-1.png
Animasi disimpan sebagai: animasi_closed_1-1.gif
Menampilkan animasi live... (tutup jendela untuk kembali ke menu)
```

Angka `1` pada papan adalah titik awal, angka `64` adalah titik akhir. Pada closed tour, kotak bernomor `64` berjarak satu langkah kuda dari kotak bernomor `1`.

---

## Hasil

Animasi di bawah ini adalah keluaran program untuk titik awal `1 1` (dibuat otomatis saat dijalankan).

**Open tour** (`animasi_open_1-1.gif`):

![Open tour](animasi_open_1-1.gif)

**Closed tour** (`animasi_closed_1-1.gif`):

![Closed tour](animasi_closed_1-1.gif)

---

## Catatan

- Untuk closed tour, rute **tidak selalu ada** dari sembarang titik, tetapi pada papan 8 × 8 semua kotak sebenarnya bisa (program akan menemukannya).
- Kalau setelah 2000 percobaan tetap tidak ketemu, program menampilkan pesan dan bisa dicoba lagi (hasil dibuat acak, jadi tiap jalan bisa beda).
- Jendela animasi butuh lingkungan yang punya tampilan (desktop). Kalau dijalankan tanpa tampilan, GIF-nya tetap tersimpan.
- Gambar (PNG) dan animasi (GIF) disimpan di folder tempat program dijalankan.
