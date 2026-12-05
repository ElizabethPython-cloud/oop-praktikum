# b. Buat class Person dengan atribut nama dan umur
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"

# c. Buat class Mahasiswa yang mewarisi Person, tambahkan atribut nim
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        # d. Gunakan super() untuk inisialisasi atribut dari parent class
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama} (NIM: {self.nim}), Umur: {self.umur} tahun"

# e. Instansiasi objek dan panggil method info()
p = Person("Budi", 30)
m = Mahasiswa("Andi", 20, "202310123")

print(p.info())
print(m.info())