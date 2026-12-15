import random

class Vertex:
    def __init__(self, value):
        self.value = value
        self.children = []

def increasing(parentValue, childValue, strict):
    if strict:
        return childValue > parentValue
    return childValue >= parentValue

def buildBranch(sequence, parentIndex, strict):
    vertex = Vertex(sequence[parentIndex])
    for childIndex in range(parentIndex + 1, len(sequence)):
        if increasing(sequence[parentIndex], sequence[childIndex], strict):
            child = buildBranch(sequence, childIndex, strict)
            vertex.children.append(child)
    return vertex

def buildTree(sequence, strict=True):
    root = Vertex(None)
    for index in range(len(sequence)):
        branch = buildBranch(sequence, index, strict)
        root.children.append(branch)
    return root

def longestPath(vertex):
    result = []
    for child in vertex.children:
        rest = longestPath(child)
        path = [child.value] + rest
        if len(path) > len(result):
            result = path
    return result

def lmis(sequence, strict=True):
    root = buildTree(sequence, strict)
    return longestPath(root)

def inputDeret():
    while True:
        teks = input("Masukkan deret angka (pisahkan dengan spasi): ")
        try:
            deret = [int(x) for x in teks.split()]
            if deret:
                return deret
            print("Deret tidak boleh kosong.")
        except ValueError:
            print("Input harus berupa angka bulat.")

def deretAcak():
    while True:
        try:
            n = int(input("Jumlah angka (1-20): "))
            if 1 <= n <= 20:
                return [random.randint(1, 50) for _ in range(n)]
            print("Jumlah harus antara 1 dan 20.")
        except ValueError:
            print("Input harus berupa angka bulat.")

def main():
    while True:
        print("\n=== LARGEST MONOTONICALLY INCREASING SUBSEQUENCE ===")
        print("1. Input deret manual")
        print("2. Deret acak")
        print("3. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            deret = inputDeret()
        elif pilihan == "2":
            deret = deretAcak()
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")
            continue

        strict = input("Boleh ada angka sama berurutan? (y/n): ").lower() != "y"
        hasil = lmis(deret, strict)

        print("\nDeret       :", deret)
        print("Subsequence :", hasil)
        print("Panjang     :", len(hasil))
main()