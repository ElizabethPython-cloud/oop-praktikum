import math

# a. Buat class Bentuk dengan method luas() yang mengembalikan 0
class Bentuk:
    def luas(self):
        return 0

# b. Buat class Persegi dan Lingkaran yang meng-override method luas()
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

# c. Demonstrasikan pemanggilan method luas() dari objek masing-masing class
b = Bentuk()
p = Persegi(4)
l = Lingkaran(7)

print(f"Luas Bentuk: {b.luas()}")
print(f"Luas Persegi: {p.luas()}")
print(f"Luas Lingkaran: {l.luas():.2f}")