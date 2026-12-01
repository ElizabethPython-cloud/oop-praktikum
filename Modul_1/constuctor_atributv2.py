# --- Bagian a: Buat class Kendaraan dengan class attribute bahan_bakar ---
class Kendaraan:
    bahan_bakar = "Bensin"

    # --- Bagian b: Gunakan constructor untuk inisialisasi merk, warna, dan tahun ---
    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"{self.merk} warna {self.warna} tahun {self.tahun} (Bahan bakar: {self.bahan_bakar})"


# --- Bagian c: Demonstrasikan perbedaan akses instance attribute dan class attribute ---
kendaraan1 = Kendaraan("Toyota Avanza", "Hitam", 2022)
kendaraan2 = Kendaraan("Honda Beat", "Merah", 2024)

# Akses instance attribute (berbeda tiap object)
print("Instance attribute kendaraan1:", kendaraan1.merk, kendaraan1.warna, kendaraan1.tahun)
print("Instance attribute kendaraan2:", kendaraan2.merk, kendaraan2.warna, kendaraan2.tahun)

# Akses class attribute langsung dari class maupun dari object
print("Class attribute via class:", Kendaraan.bahan_bakar)
print("Class attribute via object:", kendaraan1.bahan_bakar)

# Jika class attribute diubah lewat class, semua object yang belum meng-override ikut berubah
Kendaraan.bahan_bakar = "Pertamax"
print("Setelah diubah via class -> kendaraan1:", kendaraan1.bahan_bakar)
print("Setelah diubah via class -> kendaraan2:", kendaraan2.bahan_bakar)

# Jika diubah lewat object tertentu, hanya membuat instance attribute baru pada object tersebut
kendaraan2.bahan_bakar = "Listrik"
print("Setelah diubah via kendaraan2 -> kendaraan1:", kendaraan1.bahan_bakar)
print("Setelah diubah via kendaraan2 -> kendaraan2:", kendaraan2.bahan_bakar)