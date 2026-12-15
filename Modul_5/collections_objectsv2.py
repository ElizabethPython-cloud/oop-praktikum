# 1.a. Buat class Buku dengan atribut: judul, penulis, tahun.
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"'{self.judul}' oleh {self.penulis} ({self.tahun})"

# 1.b. Buat list yang berisi 5 objek buku.
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi Manusia", "Pramoedya Ananta Toer", 1980),
    Buku("Sang Pemimpi", "Andrea Hirata", 2006),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Perahu Kertas", "Dee Lestari", 2009)
]

# 1.c. Implementasikan fungsi untuk mencari buku berdasarkan penulis.
def cari_buku_by_penulis(list_buku, nama_penulis):
    hasil = []
    for buku in list_buku:
        if nama_penulis.lower() in buku.penulis.lower():
            hasil.append(buku)
    return hasil

# 1.d. Tampilkan hasil pencarian.
penulis_dicari = "Andrea Hirata"
hasil_pencarian = cari_buku_by_penulis(daftar_buku, penulis_dicari)

print(f"=== Hasil Pencarian Buku Penulis: {penulis_dicari} ===")
if hasil_pencarian:
    for buku in hasil_pencarian:
        print(buku.info())
else:
    print("Buku tidak ditemukan.")
