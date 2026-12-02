# <--- BAGIAN A: Buat class Mahasiswa (nim & nama public, semester protected, IPK private) --->
class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    # Getter & Setter untuk protected (_semester)
    def get_semester(self):
        return self._semester

    def set_semester(self, semester_baru):
        if semester_baru < 1 or semester_baru > 14:
            raise ValueError("Semester harus berada di antara 1 sampai 14.")
        self._semester = semester_baru

    # Getter & Setter untuk private (__ipk)
    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada di antara 0.0 dan 4.0.")
        self.__ipk = round(ipk_baru, 2)
# <--- AKHIR BAGIAN A --->


if __name__ == "__main__":
    # <--- BAGIAN B: Buat 2 objek Mahasiswa dan tampilkan nim, nama, semester, dan IPK --->
    mhs1 = Mahasiswa("23001", "Budi Santoso", 3, 3.45)
    mhs2 = Mahasiswa("23002", "Siti Aminah", 5, 3.80)

    print("=== DATA AWAL (BAGIAN B) ===")
    print(f"Mhs 1: {mhs1.nim} - {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"Mhs 2: {mhs2.nim} - {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")
    # <--- AKHIR BAGIAN B --->

    # <--- BAGIAN C: Ganti semester dan IPK --->
    mhs1.set_semester(4)
    mhs1.set_ipk(3.60)

    mhs2.set_semester(6)
    mhs2.set_ipk(3.92)

    print("\n=== DATA SETELAH MODIFIKASI (BAGIAN C) ===")
    print(f"Mhs 1: {mhs1.nim} - {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"Mhs 2: {mhs2.nim} - {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")
    # <--- AKHIR BAGIAN C --->