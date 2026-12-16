# Teori Graf - Kelompok 5

Repository tugas praktikum Teori Graf (Teknik Informatika ITS).

| Folder | Isi |
|--------|-----|
| [`Praktikum 1/`](Praktikum%201/) | Largest Monotonically Increasing Subsequence (LMIS) |
| [`Praktikum 2/`](Praktikum%202/) | - |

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
