# =====================================================================
# [BAGIAN A] STRUKTUR CLASS & ATRIBUT
# - Class yang dibuat: Buku, Anggota, Peminjaman, serta Perpustakaan
# - Class Buku: public (judul, penulis, kode_buku), protected (_stok), private (__lokasi_rak)
# - Class Anggota: public (id_anggota, nama), protected (_maks_pinjam), private (__status_aktif), aggregation (daftar_peminjaman)
# - Class Peminjaman: kode_buku, tanggal_pinjam, tanggal_kembali, status
# =====================================================================

class Buku:
    def __init__(self, kode_buku: str, judul: str, penulis: str, stok: int, lokasi_rak: str):
        # [BAGIAN A.2.a] Atribut Public
        self.kode_buku = kode_buku
        self.judul = judul
        self.penulis = penulis
        # [BAGIAN A.2.b] Atribut Protected
        self._stok = stok
        # [BAGIAN A.2.c] Atribut Private
        self.__lokasi_rak = lokasi_rak

    # [BAGIAN B.1.a] Getter & Setter lokasi rak
    def get_lokasi_rak(self) -> str:
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru: str):
        if not lokasi_baru.strip():
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru

    # [BAGIAN B.1.b] Method tambah_stok & kurangi_stok
    def tambah_stok(self, jumlah: int):
        if jumlah < 0:
            raise ValueError("Jumlah penambahan stok tidak boleh negatif.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int):
        if jumlah < 0:
            raise ValueError("Jumlah pengurangan stok tidak boleh negatif.")
        if jumlah > self._stok:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi.")
        self._stok -= jumlah

    def get_stok(self) -> int:
        return self._stok

    def info_buku(self) -> str:
        return (
            f"[{self.kode_buku}] {self.judul} - {self.penulis} "
            f"| Stok: {self._stok} | Rak: {self.__lokasi_rak}"
        )


class Peminjaman:
    def __init__(self, buku: Buku, tanggal_pinjam: str, tanggal_kembali: str = "-", status: str = "Dipinjam"):
        # [BAGIAN C.1] Relasi Buku <-> Peminjaman (Association)
        self.buku = buku
        # [BAGIAN A.4] Atribut Class Peminjaman
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    def tandai_kembali(self, tanggal_kembali: str):
        self.tanggal_kembali = tanggal_kembali
        self.status = "Dikembalikan"

    # [BAGIAN B.3] Method info_peminjaman() pada Class Peminjaman
    def info_peminjaman(self) -> str:
        return (
            f"Kode: {self.kode_buku} | Judul: {self.buku.judul} | "
            f"Pinjam: {self.tanggal_pinjam} | Kembali: {self.tanggal_kembali} | "
            f"Status: {self.status}"
        )


class Anggota:
    def __init__(self, id_anggota: str, nama: str, maks_pinjam: int = 3, status_aktif: bool = True):
        # [BAGIAN A.3.a] Atribut Public
        self.id_anggota = id_anggota
        self.nama = nama
        # [BAGIAN A.3.b] Atribut Protected
        self._maks_pinjam = maks_pinjam
        # [BAGIAN A.3.c] Atribut Private
        self.__status_aktif = status_aktif
        # [BAGIAN A.3.d] & [BAGIAN C.2] Relasi Anggota <-> Peminjaman (Aggregation)
        self.daftar_peminjaman: list[Peminjaman] = []

    # [BAGIAN B.2.a] Getter & Setter status
    def get_status(self) -> bool:
        return self.__status_aktif

    def set_status(self, aktif: bool):
        self.__status_aktif = bool(aktif)

    # [BAGIAN B.2.b] Method pinjam_buku() & kembalikan_buku()
    def pinjam_buku(self, buku: Buku, tanggal_pinjam: str):
        if not self.__status_aktif:
            print(f"Gagal: Anggota {self.nama} tidak aktif.")
            return

        aktif_dipinjam = [p for p in self.daftar_peminjaman if p.status == "Dipinjam"]
        if len(aktif_dipinjam) >= self._maks_pinjam:
            print(f"Gagal: {self.nama} sudah mencapai batas maksimal pinjam ({self._maks_pinjam}).")
            return

        if buku.get_stok() <= 0:
            print(f"Gagal: Stok buku '{buku.judul}' habis.")
            return

        buku.kurangi_stok(1)
        pinjam = Peminjaman(buku=buku, tanggal_pinjam=tanggal_pinjam)
        self.daftar_peminjaman.append(pinjam)
        print(f"Berhasil: {self.nama} meminjam '{buku.judul}' ({buku.kode_buku}).")

    def kembalikan_buku(self, kode_buku: str, tanggal_kembali: str):
        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":
                p.tandai_kembali(tanggal_kembali)
                p.buku.tambah_stok(1)
                print(f"Berhasil: {self.nama} mengembalikan '{p.buku.judul}' ({kode_buku}).")
                return
        print(f"Tidak ditemukan peminjaman aktif dengan kode {kode_buku} untuk {self.nama}.")

    def info_anggota(self) -> str:
        status_teks = "Aktif" if self.__status_aktif else "Nonaktif"
        return (
            f"ID: {self.id_anggota} | Nama: {self.nama} | "
            f"Maks Pinjam: {self._maks_pinjam} | Status: {status_teks}"
        )


# [BAGIAN C.3] Relasi Perpustakaan <-> Buku (Composition)
class Perpustakaan:
    def __init__(self, nama: str):
        self.nama = nama
        self.koleksi_buku: list[Buku] = []

    def tambah_buku(self, kode_buku: str, judul: str, penulis: str, stok: int, lokasi_rak: str) -> Buku:
        buku = Buku(kode_buku, judul, penulis, stok, lokasi_rak)
        self.koleksi_buku.append(buku)
        return buku


if __name__ == "__main__":
    perpus = Perpustakaan("Perpustakaan STITEK")

    # [BAGIAN D.1] Buat 3 buku
    b1 = perpus.tambah_buku("BK01", "Pemrograman Python", "Budi Raharjo", 4, "Rak A1")
    b2 = perpus.tambah_buku("BK02", "Struktur Data & Algoritma", "Rinaldi Munir", 3, "Rak A2")
    b3 = perpus.tambah_buku("BK03", "Basis Data Lanjut", "Rosa A.S.", 2, "Rak B1")

    # [BAGIAN D.2] Buat 2 anggota
    agt1 = Anggota("AGT01", "Andi Pratama", maks_pinjam=3, status_aktif=True)
    agt2 = Anggota("AGT02", "Dewi Lestari", maks_pinjam=2, status_aktif=True)

    print("=== [BAGIAN D.3 & D.4] PROSES PEMINJAMAN ===")
    # [BAGIAN D.3] Anggota 1 pinjam 2 buku
    agt1.pinjam_buku(b1, "2026-12-01")
    agt1.pinjam_buku(b2, "2026-12-01")

    # [BAGIAN D.4] Anggota 2 pinjam 1 buku
    agt2.pinjam_buku(b3, "2026-12-01")

    print("\n=== [BAGIAN D.5] PROSES PENGEMBALIAN BUKU ===")
    # [BAGIAN D.5] Pengembalian buku
    agt1.kembalikan_buku("BK01", "2026-12-02")

    # [BAGIAN E.1] Informasi buku dan stoknya
    print("\n=== [BAGIAN E.1] INFORMASI BUKU DAN STOKNYA ===")
    for b in perpus.koleksi_buku:
        print(b.info_buku())

    # [BAGIAN E.2] Informasi anggota
    print("\n=== [BAGIAN E.2] INFORMASI ANGGOTA ===")
    for agt in [agt1, agt2]:
        print(agt.info_anggota())

    # [BAGIAN E.3] Daftar peminjaman masing-masing anggota
    print("\n=== [BAGIAN E.3] DAFTAR PEMINJAMAN MASING-MASING ANGGOTA ===")
    for agt in [agt1, agt2]:
        print(f"Daftar Peminjaman - {agt.nama} ({agt.id_anggota}):")
        if not agt.daftar_peminjaman:
            print("  Belum ada riwayat peminjaman.")
        else:
            for p in agt.daftar_peminjaman:
                print("  -", p.info_peminjaman())