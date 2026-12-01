# --- Bagian a: Buat class Dosen dengan atribut nama dan nidn ---
class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    # --- Bagian b: Tambahkan method ajar_mata_kuliah() dengan parameter mata_kuliah ---
    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) mengajar mata kuliah {mata_kuliah}."


# --- Bagian c: Instansiasi 2 object dosen dan panggil methodnya ---
dosen1 = Dosen("Dr. Andi Wijaya, M.Kom.", "11223344")
dosen2 = Dosen("Rina Kusuma, S.Kom., M.T.", "55667788")

print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Basis Data"))