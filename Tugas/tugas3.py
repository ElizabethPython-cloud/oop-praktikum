# ==============================================================================
# 1. Class Parent: Karyawan
# ==============================================================================
class Karyawan:
    # 1a. Atribut: nama, gaji_pokok
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    # 1b. Method: info_gaji()
    def info_gaji(self):
        return f"Karyawan: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,}"

# ==============================================================================
# 2. Child Class: Manager (inherits Karyawan)
# ==============================================================================
class Manager(Karyawan):
    # 2a. Atribut tambahan: tunjangan
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    # 2b. Override method info_gaji() untuk menampilkan gaji total
    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.tunjangan
        return f"Manager: {self.nama} | Total Gaji: Rp{gaji_total:,} (Pokok: Rp{self.gaji_pokok:,} + Tunjangan: Rp{self.tunjangan:,})"

# ==============================================================================
# 3. Child Class: Programmer (inherits Karyawan)
# ==============================================================================
class Programmer(Karyawan):
    # 3a. Atribut tambahan: bonus
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    # 3b. Override method info_gaji() untuk menampilkan gaji total
    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.bonus
        return f"Programmer: {self.nama} | Total Gaji: Rp{gaji_total:,} (Pokok: Rp{self.gaji_pokok:,} + Bonus: Rp{self.bonus:,})"

# ==============================================================================
# 4. Composition: Class Departemen
# ==============================================================================
class Departemen:
    # 4a. Memiliki daftar karyawan (list of objects)
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []

    # 4b. Method: tambah_karyawan(karyawan)
    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    # 4b. Method: tampilkan_karyawan() (Menerapkan Polymorphism)
    def tampilkan_karyawan(self):
        print(f"=== Daftar Gaji Karyawan Departemen {self.nama_departemen} ===")
        for karyawan in self.daftar_karyawan:
            # Polymorphism: memanggil info_gaji() sesuai tipe objek masing-masing
            print(karyawan.info_gaji())

# ==============================================================================
# 5. Instansiasi
# ==============================================================================
if __name__ == "__main__":
    # Membuat objek Departemen
    dept_it = Departemen("Teknologi Informasi")

    # 5a. Buat 2 Manager dan 2 Programmer
    manager1 = Manager("Andi Pratama", 8000000, 3000000)
    manager2 = Manager("Siti Rahma", 8500000, 3500000)

    programmer1 = Programmer("Budi Santoso", 6000000, 2000000)
    programmer2 = Programmer("Nadia Putri", 6500000, 2500000)

    # 5b. Tambahkan ke dalam departemen
    dept_it.tambah_karyawan(manager1)
    dept_it.tambah_karyawan(manager2)
    dept_it.tambah_karyawan(programmer1)
    dept_it.tambah_karyawan(programmer2)

    # 5c. Tampilkan info gaji semua karyawan
    dept_it.tampilkan_karyawan()