# 2.a. Buat class Pelanggan dengan atribut: id_pelanggan, nama, email.
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.id_pelanggan} | {self.nama} | {self.email}"

# 2.b. Buat dictionary yang menyimpan objek pelanggan dengan id sebagai key.
data_pelanggan = {
    "C001": Pelanggan("C001", "Tiara", "tiara@email.com"),
    "C002": Pelanggan("C002", "Rizky", "rizky@email.com"),
    "C003": Pelanggan("C003", "Salsa", "salsa@email.com")
}

# 2.c. Implementasikan fungsi untuk menambah, menghapus, dan mencari pelanggan.
def tambah_pelanggan(data, pelanggan):
    if pelanggan.id_pelanggan in data:
        print(f"Gagal: ID {pelanggan.id_pelanggan} sudah terdaftar.")
    else:
        data[pelanggan.id_pelanggan] = pelanggan
        print(f"Pelanggan {pelanggan.nama} berhasil ditambahkan.")

def hapus_pelanggan(data, id_pelanggan):
    if id_pelanggan in data:
        terhapus = data.pop(id_pelanggan)
        print(f"Pelanggan {terhapus.nama} berhasil dihapus.")
    else:
        print(f"Gagal: ID {id_pelanggan} tidak ditemukan.")

def cari_pelanggan(data, id_pelanggan):
    return data.get(id_pelanggan)

# 2.d. Tampilkan seluruh daftar pelanggan.
def tampilkan_semua(data):
    print("=== Daftar Pelanggan ===")
    for pelanggan in data.values():
        print(pelanggan.info())
    print(f"Total pelanggan: {len(data)}\n")

tampilkan_semua(data_pelanggan)

print("=== Tambah Pelanggan ===")
tambah_pelanggan(data_pelanggan, Pelanggan("C004", "Dimas", "dimas@email.com"))
tambah_pelanggan(data_pelanggan, Pelanggan("C001", "Budi", "budi@email.com"))

print("\n=== Hapus Pelanggan ===")
hapus_pelanggan(data_pelanggan, "C002")
hapus_pelanggan(data_pelanggan, "C009")

print("\n=== Cari Pelanggan ===")
for id_cari in ["C003", "C002"]:
    hasil = cari_pelanggan(data_pelanggan, id_cari)
    if hasil:
        print(f"Ditemukan: {hasil.info()}")
    else:
        print(f"Pelanggan dengan ID {id_cari} tidak ditemukan.")
print()

tampilkan_semua(data_pelanggan)
