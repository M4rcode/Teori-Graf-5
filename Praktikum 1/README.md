# Largest Monotonically Increasing Subsequence (LMIS)

Program Python untuk mencari **subsequence naik terpanjang** dari sebuah deret angka.

---

## Algoritma

Program menggunakan pendekatan **pohon (tree)**:

1. Setiap elemen deret dijadikan cabang dari sebuah *root*.
2. Elemen sesudahnya yang memenuhi syarat naik dijadikan anak, secara rekursif.
3. Setiap jalur pada pohon adalah satu subsequence naik. Jalur terpanjang dicari dengan `longestPath`.

| Mode        | Syarat   | Keterangan                 |
|-------------|----------|----------------------------|
| Ketat       | `a < b`  | Angka sama tidak boleh     |
| Tidak ketat | `a <= b` | Angka sama boleh berurutan |

> **Kompleksitas:** O(2ⁿ), sehingga deret acak dibatasi maksimal 20 angka.

---

## Fitur

- Menu yang bisa digunakan berulang kali
- Input deret manual atau acak (1–20 angka, nilai 1–50)
- Pilihan mode ketat atau tidak ketat
- Validasi input

---

## Cara Menggunakan

**Kebutuhan:** Python 3, tanpa library tambahan.

Jalankan program dengan perintah:

```bash
python algoritma_LMIS.py
```

**Alur penggunaan:**

1. Pilih menu: `1` input manual, `2` deret acak, atau `3` keluar.
2. Masukkan deret angka (dipisah spasi) atau jumlah angka acak.
3. Pilih mode: `y` untuk tidak ketat, `n` untuk ketat.
4. Hasil ditampilkan, lalu program kembali ke menu.

---

## Contoh

**Input manual (mode ketat):**

```
Pilih menu: 1
Masukkan deret angka (pisahkan dengan spasi): 5 2 8 6 3 6 9 7
Boleh ada angka sama berurutan? (y/n): n

Deret       : [5, 2, 8, 6, 3, 6, 9, 7]
Subsequence : [2, 3, 6, 9]
Panjang     : 4
```

**Perbandingan mode** untuk deret `1 3 3 2 4`:

| Mode        | Subsequence    | Panjang |
|-------------|----------------|---------|
| Ketat       | `[1, 3, 4]`    | 3       |
| Tidak ketat | `[1, 3, 3, 4]` | 4       |

**Input tidak valid:**

```
Masukkan deret angka (pisahkan dengan spasi): 5 2 a
Input harus berupa angka bulat.
```
