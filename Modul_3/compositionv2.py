# a. Buat class CPU dan RAM dengan method spesifikasi()
class CPU:
    def __init__(self, model, clock_ghz):
        self.model = model
        self.clock_ghz = clock_ghz

    def spesifikasi(self):
        return f"CPU {self.model} ({self.clock_ghz} GHz)"

class RAM:
    def __init__(self, kapasitas_gb, tipe):
        self.kapasitas_gb = kapasitas_gb
        self.tipe = tipe

    def spesifikasi(self):
        return f"RAM {self.kapasitas_gb}GB {self.tipe}"

# b. Buat class Komputer yang memiliki objek CPU dan RAM (Composition)
class Komputer:
    def __init__(self, merk, cpu, ram):
        self.merk = merk
        self.cpu = cpu  # Composition: Komputer memiliki objek CPU
        self.ram = ram  # Composition: Komputer memiliki objek RAM

    def info_lengkap(self):
        return f"Komputer {self.merk} -> {self.cpu.spesifikasi()}, {self.ram.spesifikasi()}"

# c. Instansiasi dan tampilkan informasi lengkap komponennya
cpu_obj = CPU("Ryzen 7", 4.2)
ram_obj = RAM(16, "DDR5")
komputer_obj = Komputer("ASUS ROG", cpu_obj, ram_obj)

print(komputer_obj.info_lengkap())