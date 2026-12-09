from abc import ABC, abstractmethod
import math

class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari

class PersegiPanjang(Bentuk):
    # d. Tambahkan parameter warna pada PersegiPanjang
    def __init__(self, panjang, lebar, warna):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    # d. Tampilkan warnanya dalam info objek
    def info(self):
        return f"Persegi Panjang (Panjang: {self.panjang}, Lebar: {self.lebar}, Warna: {self.warna})"

# b. Tambahkan class Persegi dengan atribut sisi dan implementasi luas() & keliling()
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

    def keliling(self):
        return 4 * self.sisi

# a. Contoh penggunaan dasar
l = Lingkaran(5)
# d. Instansiasi PersegiPanjang dengan parameter warna
p = PersegiPanjang(4, 3, "Biru")
# c. Instansiasi objek Persegi
s = Persegi(6)

print(f"Luas Lingkaran: {l.luas():.2f}")
print(f"Keliling Lingkaran: {l.keliling():.2f}")

# d. Tampilkan info objek PersegiPanjang beserta warnanya
print(p.info())
print(f"Luas Persegi Panjang: {p.luas()}")
print(f"Keliling Persegi Panjang: {p.keliling()}")

# c. Tampilkan luas dan keliling Persegi
print(f"Luas Persegi: {s.luas()}")
print(f"Keliling Persegi: {s.keliling()}")