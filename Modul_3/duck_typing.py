# a. Buat dua class berbeda (Laptop, Smartphone) dengan method nyalakan()
class Laptop:
    def nyalakan(self):
        return "Laptop dinyalakan, sistem operasi booting..."

class Smartphone:
    def nyalakan(self):
        return "Smartphone dinyalakan, layar menyala..."

# b. Buat fungsi tes_nyala(obj) yang memanggil method nyalakan()
def tes_nyala(obj):
    print(obj.nyalakan())

# c. Demonstrasikan duck typing dengan memanggil fungsi tersebut untuk kedua objek
laptop = Laptop()
smartphone = Smartphone()

tes_nyala(laptop)
tes_nyala(smartphone)