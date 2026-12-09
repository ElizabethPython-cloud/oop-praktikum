class Mahasiswa:
    # a. Praktikkan contoh kode dasar
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # b. Tambahkan method __len__ untuk mengembalikan panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # c. Implementasikan method __eq__ untuk menyatakan dua mahasiswa sama jika nilainya sama
    def __eq__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai == other.nilai
        return False

# a. Contoh penggunaan dasar
a = Mahasiswa("Pouster", 80)
b = Mahasiswa("Ahmad", 90)

print(a)
print(b)

if b > a:
    print(f"{b.nama} memiliki nilai lebih tinggi")
print("Total nilai:", a + b)
print("Nilai Ahmad x 2 =", b * 2)

print("-" * 40)

# d. Buat minimal 2 objek Mahasiswa lalu tampilkan hasil pengujiannya
m1 = Mahasiswa("Rina", 85)
m2 = Mahasiswa("Budi", 85)
m3 = Mahasiswa("Citra", 75)

# d. Representasi string (print(obj))
print(m1)
print(m2)
print("Panjang nama m1:", len(m1))

# d. Perbandingan kesetaraan nilai menggunakan ==
print("m1 == m2:", m1 == m2)
print("m1 == m3:", m1 == m3)

# d. Operasi matematika seperti m1 + m2 dan m1 * 2
print("m1 + m2:", m1 + m2)
print("m1 * 2:", m1 * 2)

# d. Gunakan sorted(list_mahasiswa, key=lambda x: x.nilai) tanpa __lt__
list_mahasiswa = [m1, m2, m3]
terurut = sorted(list_mahasiswa, key=lambda x: x.nilai)

print("Urutan berdasarkan nilai:")
for mhs in terurut:
    print(mhs)