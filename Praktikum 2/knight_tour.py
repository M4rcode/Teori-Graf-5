import random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

UKURAN = 8  # papan catur 8 x 8
MAKS_PERCOBAAN = 2000  # batas percobaan mencari rute
KECEPATAN = 150  # jeda antar langkah animasi (milidetik)

# 8 kemungkinan gerakan kuda (dx, dy)
GERAK = [
    (1, 2), (2, 1), (2, -1), (1, -2),
    (-1, -2), (-2, -1), (-2, 1), (-1, 2),
]


def siapkanPapan():
    # papan kosong, 0 artinya kotak belum dikunjungi
    return [[0] * UKURAN for _ in range(UKURAN)]


def langkahSah(papan, x, y):
    # langkah sah kalau masih di dalam papan dan belum pernah dikunjungi
    return 0 <= x < UKURAN and 0 <= y < UKURAN and papan[x][y] == 0


def hitungLangkahLanjutan(papan, x, y):
    # aturan Warnsdorff: hitung berapa banyak langkah sah dari kotak (x, y)
    jumlah = 0
    for dx, dy in GERAK:
        if langkahSah(papan, x + dx, y + dy):
            jumlah += 1
    return jumlah


def daftarKandidat(papan, x, y):
    # kumpulkan semua langkah sah dari (x, y), beri nilai Warnsdorff
    kandidat = []
    for dx, dy in GERAK:
        nx = x + dx
        ny = y + dy
        if langkahSah(papan, nx, ny):
            kandidat.append((nx, ny, hitungLangkahLanjutan(papan, nx, ny)))

    random.shuffle(kandidat)  # acak dulu, biar urutan yang nilainya sama bervariasi
    kandidat.sort(key=lambda k: k[2])  # Warnsdorff: pilih lanjutan paling sedikit dulu

    hasil = []
    for nx, ny, nilai in kandidat:
        hasil.append((nx, ny))
    return hasil


def bisaSerang(x1, y1, x2, y2):
    # cek apakah kuda di (x1, y1) bisa menyerang kotak (x2, y2)
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)
    return (dx == 1 and dy == 2) or (dx == 2 and dy == 1)


def satuPercobaan(xAwal, yAwal):
    # satu kali jalan pakai aturan Warnsdorff (greedy), tanpa mundur
    papan = siapkanPapan()
    x = xAwal
    y = yAwal
    papan[x][y] = 1
    rute = [(x, y)]

    for langkah in range(2, UKURAN * UKURAN + 1):
        kandidat = daftarKandidat(papan, x, y)
        if not kandidat:
            return None, None  # kena jalan buntu, percobaan ini gagal
        x, y = kandidat[0]
        papan[x][y] = langkah
        rute.append((x, y))

    return papan, rute


def cariTour(xAwal, yAwal, tutup):
    # Warnsdorff bisa gagal / tidak menutup, jadi diulang beberapa kali.
    # Setiap percobaan urutan yang nilainya sama diacak, jadi hasilnya beda-beda.
    for percobaan in range(1, MAKS_PERCOBAAN + 1):
        papan, rute = satuPercobaan(xAwal, yAwal)
        if papan is None:
            continue
        if not tutup:
            return papan, rute, percobaan
        # closed tour: kotak terakhir harus bisa menyerang kotak awal
        xAkhir, yAkhir = rute[-1]
        if bisaSerang(xAkhir, yAkhir, xAwal, yAwal):
            return papan, rute, percobaan
    return None, None, MAKS_PERCOBAAN


def cetakPapan(papan):
    print("\nPapan perjalanan kuda (angka = urutan langkah):")
    for x in range(UKURAN):
        baris = ""
        for y in range(UKURAN):
            baris += "%4d" % papan[x][y]
        print(baris)


def cetakRute(rute):
    bagian = []
    for x, y in rute:
        bagian.append("(%d,%d)" % (x + 1, y + 1))
    print("\nRute : " + " -> ".join(bagian))


def gambarRute(rute, tutup, namaFile):
    fig, ax = plt.subplots(figsize=(6, 6))

    # gambar garis kotak papan
    for i in range(UKURAN + 1):
        ax.plot([0, UKURAN], [i, i], color="black", linewidth=0.8)
        ax.plot([i, i], [0, UKURAN], color="black", linewidth=0.8)

    # pusat tiap kotak ada di (x + 0.5, y + 0.5)
    xs = []
    ys = []
    for x, y in rute:
        xs.append(x + 0.5)
        ys.append(y + 0.5)

    # garis rute perjalanan kuda
    ax.plot(xs, ys, color="tab:blue", linewidth=1.2, marker="o", markersize=3)

    # kalau closed tour, tarik garis putus-putus dari kotak akhir ke kotak awal
    if tutup:
        ax.plot([xs[-1], xs[0]], [ys[-1], ys[0]], color="red",
                linestyle="--", linewidth=1)

    # tandai titik awal (hijau) dan titik akhir (merah)
    ax.plot(xs[0], ys[0], "o", color="green", markersize=9)
    ax.plot(xs[-1], ys[-1], "o", color="red", markersize=9)
    ax.annotate("awal", (xs[0], ys[0]), textcoords="offset points",
                xytext=(9, -9), color="green", fontsize=9)
    ax.annotate("akhir", (xs[-1], ys[-1]), textcoords="offset points",
                xytext=(9, -9), color="red", fontsize=9)

    jenis = "Closed Tour" if tutup else "Open Tour"
    ax.set_title("The Knight's Tour - " + jenis)
    ax.set_xlim(0, UKURAN)
    ax.set_ylim(0, UKURAN)
    ax.invert_yaxis()  # baris 1 di atas
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    plt.savefig(namaFile, dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("\nGambar rute disimpan sebagai:", namaFile)


def tampilkanAnimasi(rute, tutup, namaGif):
    # animasi live: kuda bergerak kotak demi kotak, garis rute ikut memanjang
    fig, ax = plt.subplots(figsize=(6, 6))

    # garis kotak papan
    for i in range(UKURAN + 1):
        ax.plot([0, UKURAN], [i, i], color="black", linewidth=0.8)
        ax.plot([i, i], [0, UKURAN], color="black", linewidth=0.8)

    # pusat tiap kotak ada di (x + 0.5, y + 0.5)
    xs = []
    ys = []
    for x, y in rute:
        xs.append(x + 0.5)
        ys.append(y + 0.5)

    jenis = "Closed Tour" if tutup else "Open Tour"
    ax.set_title("The Knight's Tour - " + jenis)
    ax.set_xlim(0, UKURAN)
    ax.set_ylim(0, UKURAN)
    ax.invert_yaxis()  # baris 1 di atas
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    # tandai kotak awal (hijau)
    ax.plot(xs[0], ys[0], "o", color="green", markersize=9)

    # objek yang berubah setiap frame
    garis, = ax.plot([], [], color="tab:blue", linewidth=1.2,
                     marker="o", markersize=3)
    kuda, = ax.plot([], [], "o", color="red", markersize=11)
    garisTutup, = ax.plot([], [], color="red", linestyle="--", linewidth=1)
    nomor = ax.text(0, 0, "", fontsize=9, color="red")

    def perbarui(frame):
        garis.set_data(xs[:frame + 1], ys[:frame + 1])
        kuda.set_data([xs[frame]], [ys[frame]])
        nomor.set_position((xs[frame] + 0.18, ys[frame] - 0.18))
        nomor.set_text(str(frame + 1))
        # kalau sudah sampai kotak terakhir pada closed tour, tarik garis penutup
        if tutup and frame == len(rute) - 1:
            garisTutup.set_data([xs[-1], xs[0]], [ys[-1], ys[0]])
        return garis, kuda, garisTutup, nomor

    anim = FuncAnimation(fig, perbarui, frames=len(rute),
                         interval=KECEPATAN, repeat=False, blit=True)

    # simpan animasinya jadi GIF
    fps = max(1, round(1000 / KECEPATAN))
    anim.save(namaGif, writer=PillowWriter(fps=fps))
    print("Animasi disimpan sebagai:", namaGif)

    print("Menampilkan animasi live... (tutup jendela untuk kembali ke menu)")
    plt.show()


def inputTitikAwal():
    while True:
        teks = input("Titik awal kuda (baris kolom 1-8) [Enter = 1 1]: ").strip()
        if teks == "":
            return 0, 0
        bagian = teks.split()
        if len(bagian) == 2:
            try:
                x = int(bagian[0]) - 1
                y = int(bagian[1]) - 1
                if 0 <= x < UKURAN and 0 <= y < UKURAN:
                    return x, y
            except ValueError:
                pass
        print("Input tidak valid. Contoh yang benar: 1 1")


def jalankanTour(tutup):
    xAwal, yAwal = inputTitikAwal()
    papan, rute, percobaan = cariTour(xAwal, yAwal, tutup)

    if papan is None:
        print("\nMaaf, rute tidak ditemukan setelah %d percobaan." % MAKS_PERCOBAAN)
        return

    cetakPapan(papan)
    cetakRute(rute)

    if tutup:
        print("Jenis : Closed tour (kotak akhir bisa menyerang kotak awal)")
    else:
        print("Jenis : Open tour (berhenti di kotak mana saja)")
    print("Rute ditemukan pada percobaan ke-%d" % percobaan)

    jenis = "closed" if tutup else "open"
    namaFile = "rute_%s_%d-%d.png" % (jenis, xAwal + 1, yAwal + 1)
    gambarRute(rute, tutup, namaFile)

    namaGif = "animasi_%s_%d-%d.gif" % (jenis, xAwal + 1, yAwal + 1)
    tampilkanAnimasi(rute, tutup, namaGif)


def main():
    while True:
        print("\n=== THE KNIGHT'S TOUR ===")
        print("1. Open tour")
        print("2. Closed tour")
        print("3. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            jalankanTour(False)
        elif pilihan == "2":
            jalankanTour(True)
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


main()
