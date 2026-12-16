# Teori Graf - Kelompok 5

Repository tugas praktikum Teori Graf (Teknik Informatika ITS).

| Folder | Isi |
|--------|-----|
| [`Praktikum 1/`](Praktikum%201/) | Largest Monotonically Increasing Subsequence (LMIS) |
| [`Praktikum 2/`](Praktikum%202/) | The Knight's Tour |

---

# Praktikum 1 - Largest Monotonically Increasing Subsequence (LMIS)

Program Python untuk mencari **subsequence naik terpanjang** dari sebuah deret angka, menggunakan **tree**.

## Konsep

Dari deretan angka, pilih angka **tanpa mengubah urutan** sehingga nilainya **makin besar**, dan ambil sebanyak mungkin.
Contoh `2 5 3 7`: `2 5 7` valid (panjang 3), `5 3 7` tidak valid karena turun.

Deret dijadikan **tree**:
- **Root**: titik kosong di puncak.
- **Branch**: setiap angka di deret menjadi cabang dari root.
- **Child**: angka di kanan yang lebih besar menjadi anak dari sebuah **vertex** (angka).
- **Path**: satu jalur dari atas ke bawah = satu subsequence naik.

Jawabannya adalah **path terpanjang**.

## Struktur Kode

File: `Praktikum 1/algoritma_LMIS.py`

**Class `Vertex`** (satu node di tree)
- `value`: angka yang disimpan (root bernilai `None`).
- `children`: daftar child dari vertex ini.

**Fungsi algoritma**
- `increasing(parentValue, childValue, strict)`: mengecek apakah child boleh jadi anak dari parent (lebih besar, atau boleh sama jika tidak ketat).
- `buildBranch(sequence, parentIndex, strict)`: membuat satu branch beserta semua child-nya secara rekursif.
- `buildTree(sequence, strict)`: membuat root, lalu memasang satu branch untuk setiap angka.
- `longestPath(vertex)`: mencari path terpanjang dari sebuah vertex ke bawah.
- `lmis(sequence, strict)`: fungsi utama, yaitu `buildTree` lalu `longestPath`.

**Fungsi program**
- `inputDeret()`: membaca deret angka dari pengguna dan memvalidasinya.
- `deretAcak()`: membuat deret angka acak (1-20 angka, nilai 1-50).
- `main()`: menu utama.

## Fitur dan Alur Penggunaan

1. Pilih menu: `1` input manual, `2` deret acak, `3` keluar.
2. Isi input:
   - Menu 1: ketik deret angka dipisah spasi, contoh `4 1 13 7 0 2 8 11 3`.
   - Menu 2: ketik jumlah angka acak (1-20).
3. Pilih apakah angka sama boleh berurutan: `y` = boleh, `n` = tidak boleh.
4. Hasil ditampilkan (deret, subsequence, panjang), lalu kembali ke menu.

Input yang salah (bukan angka bulat, kosong, di luar 1-20) akan ditolak dan diminta ulang.

## Cara Menjalankan

**Kebutuhan:** Python 3 (tanpa library tambahan).

**Download repo**

```bash
git clone https://github.com/M4rcode/Teori-Graf-5.git
cd Teori-Graf-5/"Praktikum 1"
```

**Windows** (Command Prompt atau PowerShell)

```bash
python --version
python algoritma_LMIS.py
```

Jika `python` tidak dikenali, coba `py algoritma_LMIS.py`.

**macOS (Apple Silicon M1/M2/M3/M4)** (Terminal)

```bash
python3 --version
python3 algoritma_LMIS.py
```

Jika Python belum terpasang, install dengan `brew install python` atau unduh dari [python.org](https://www.python.org/downloads/).

## Contoh

```
Pilih menu: 1
Masukkan deret angka (pisahkan dengan spasi): 4 1 13 7 0 2 8 11 3
Boleh ada angka sama berurutan? (y/n): n

Deret       : [4, 1, 13, 7, 0, 2, 8, 11, 3]
Subsequence : [4, 7, 8, 11]
Panjang     : 4
```

## Catatan

- Jika ada beberapa jawaban dengan panjang sama, program menampilkan yang pertama ditemukan.
- Kompleksitas O(2^n), jadi gunakan deret yang tidak terlalu panjang (deret acak dibatasi 20 angka).

---

# Praktikum 2 - The Knight's Tour

Program Python untuk mencari **rute kuda** pada papan catur 8 × 8. Kuda bergerak dengan aturan kuda (huruf "L") untuk mengunjungi **seluruh 64 kotak** tepat satu kali.

## Konsep

Ada dua jenis perjalanan:
- **Open tour**: perjalanan berhenti di kotak mana saja.
- **Closed tour**: kotak terakhir bisa **menyerang** kotak awal (selisihnya satu langkah kuda), jadi membentuk siklus.

Algoritma yang dipakai adalah **aturan Warnsdorff**: dari kotak sekarang, pilih kotak lanjutan yang **jumlah langkah berikutnya paling sedikit**. Karena sifatnya *greedy*, pencarian diulang dengan pengacakan sampai mendapat rute yang lengkap (dan menutup untuk closed tour).

## Struktur Kode

File: `Praktikum 2/knight_tour.py`

**Fungsi algoritma**
- `langkahSah(papan, x, y)`: mengecek koordinat masih di papan dan belum dikunjungi.
- `hitungLangkahLanjutan(papan, x, y)`: nilai Warnsdorff, yaitu banyak langkah sah dari sebuah kotak.
- `daftarKandidat(papan, x, y)`: mengumpulkan langkah sah dari sebuah kotak, diurutkan dari yang nilai Warnsdorff-nya paling kecil.
- `bisaSerang(x1, y1, x2, y2)`: mengecek apakah dua kotak berjarak satu langkah kuda.
- `satuPercobaan(xAwal, yAwal)`: satu kali jalan penuh memakai Warnsdorff.
- `cariTour(xAwal, yAwal, tutup)`: mengulang `satuPercobaan` sampai dapat rute yang sesuai.

**Fungsi program**
- `cetakPapan(papan)`: menampilkan papan berisi nomor urutan langkah.
- `cetakRute(rute)`: menampilkan daftar koordinat rute.
- `gambarRute(rute, tutup, namaFile)`: menggambar rute statis dan menyimpannya sebagai PNG.
- `tampilkanAnimasi(rute, tutup, namaGif)`: menampilkan animasi live dan menyimpannya sebagai GIF.
- `inputTitikAwal()`, `jalankanTour()`, `main()`: input dan menu utama.

## Fitur dan Alur Penggunaan

1. Pilih menu: `1` open tour, `2` closed tour, `3` keluar.
2. Masukkan titik awal (baris kolom), default `1 1`.
3. Program menampilkan papan, rute, menyimpan PNG, lalu membuka **jendela animasi live** dan menyimpan `animasi_<jenis>_<baris>-<kolom>.gif`.

## Cara Menjalankan

**Kebutuhan:** Python 3 dan `matplotlib` (`pip install matplotlib`).

```bash
cd "Praktikum 2"
python knight_tour.py
```

## Contoh

```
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
Gambar rute disimpan sebagai: rute_closed_1-1.png
Animasi disimpan sebagai: animasi_closed_1-1.gif
Menampilkan animasi live... (tutup jendela untuk kembali ke menu)
```

## Hasil

Animasi keluaran program untuk titik awal `1 1`:

**Open tour** (`Praktikum 2/animasi_open_1-1.gif`):

![Open tour](Praktikum%202/animasi_open_1-1.gif)

**Closed tour** (`Praktikum 2/animasi_closed_1-1.gif`):

![Closed tour](Praktikum%202/animasi_closed_1-1.gif)

## Catatan

- Angka `1` pada papan adalah titik awal dan angka `64` adalah titik akhir.
- Saat dijalankan, muncul **jendela animasi live** yang memperlihatkan kuda bergerak kotak demi kotak; tutup jendela untuk kembali ke menu.
- Rute dibuat acak, jadi tiap kali dijalankan bisa menghasilkan rute yang berbeda.
- Gambar (PNG) dan animasi (GIF) disimpan di folder tempat program dijalankan.
