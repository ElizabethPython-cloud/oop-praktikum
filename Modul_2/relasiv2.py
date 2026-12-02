# relasi aggregation
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # agregasi: Nilai dapat berdiri sendiri

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    # <--- BAGIAN F: Method rata_rata() pada class Mahasiswa --->
    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        return round(sum(n.skor for n in self.daftar_nilai) / len(self.daftar_nilai), 2)
    # <--- AKHIR BAGIAN F --->


class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []  # agregasi

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# relasi composition
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


if __name__ == "__main__":
    uni = Universitas("Universitas A")
    prodi_ti = uni.buat_program("Teknik Informatika")

    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk1)
    prodi_ti.tambah_matakuliah(mk2)

    # <--- BAGIAN A: Tambahkan 2 Program Studi baru ke universitas yang sudah ada --->
    prodi_si = uni.buat_program("Sistem Informasi")
    prodi_te = uni.buat_program("Teknik Elektro")
    # <--- AKHIR BAGIAN A --->

    # <--- BAGIAN B: Tambahkan minimal 2 Mata Kuliah pada masing-masing Prodi baru --->
    mk3 = MataKuliah("SI101", "Basis Data")
    mk4 = MataKuliah("SI102", "Analisis Perancangan Sistem")
    prodi_si.tambah_matakuliah(mk3)
    prodi_si.tambah_matakuliah(mk4)

    mk5 = MataKuliah("TE101", "Rangkaian Listrik")
    mk6 = MataKuliah("TE102", "Sistem Kendali")
    prodi_te.tambah_matakuliah(mk5)
    prodi_te.tambah_matakuliah(mk6)
    # <--- AKHIR BAGIAN B --->

    # <--- BAGIAN C: Buat 3 Mahasiswa, lalu buat objek Nilai & tambahkan dengan tambah_nilai() --->
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Andi")

    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 78))
    m1.tambah_nilai(Nilai("SI101", 88))

    m2.tambah_nilai(Nilai("TI101", 90))
    m2.tambah_nilai(Nilai("SI101", 84))
    m2.tambah_nilai(Nilai("SI102", 92))

    m3.tambah_nilai(Nilai("TE101", 80))
    m3.tambah_nilai(Nilai("TE102", 86))
    m3.tambah_nilai(Nilai("TI101", 75))
    # <--- AKHIR BAGIAN C --->

    # <--- BAGIAN D: Tampilkan daftar mata kuliah dari setiap Program Studi --->
    print("=== DAFTAR MATA KULIAH TIAP PROGRAM STUDI (BAGIAN D) ===")
    for prodi in uni.programs:
        list_mk = [f"{mk.kode} - {mk.nama}" for mk in prodi.daftar_matakuliah]
        print(f"{prodi.nama}: {', '.join(list_mk) if list_mk else '-'}")
    # <--- AKHIR BAGIAN D --->

    # <--- BAGIAN E & F: Tampilkan daftar nilai & rata-rata setiap mahasiswa --->
    print("\n=== DAFTAR NILAI & RATA-RATA MAHASISWA (BAGIAN E & F) ===")
    semua_mahasiswa = [m1, m2, m3]
    for m in semua_mahasiswa:
        rincian_nilai = ", ".join([f"{n.kode_mk}: {n.skor}" for n in m.daftar_nilai])
        print(f"{m.nim} - {m.nama}")
        print(f"  Nilai     : {rincian_nilai if rincian_nilai else '-'}")
        print(f"  Rata-rata : {m.rata_rata()}")
    # <--- AKHIR BAGIAN E & F --->

    # <--- BAGIAN G: Panggil fungsi report_program untuk setiap Program Studi --->
    print("\n=== LAPORAN PROGRAM STUDI (BAGIAN G) ===")

    def report_program(prodi: ProgramStudi, daftar_mhs: list[Mahasiswa]):
        print(f"Program Studi: {prodi.nama}")
        print("Matakuliah:", ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
        print("Mahasiswa dan rata-rata nilai:")
        for m in daftar_mhs:
            relevan = [n for n in m.daftar_nilai if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)]
            if relevan:
                avg = sum(n.skor for n in relevan) / len(relevan)
                print(f"  {m.nim} {m.nama}: {round(avg, 2)}")
        print("-" * 40)

    for prodi in uni.programs:
        report_program(prodi, semua_mahasiswa)
    # <--- AKHIR BAGIAN G --->