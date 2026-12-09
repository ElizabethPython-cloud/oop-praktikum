from abc import ABC, abstractmethod

# ==========================================================
# 4. Custom Exception
# ==========================================================
# 4.1) Buat custom exception PoinTidakValidError
class PoinTidakValidError(Exception):
    """Exception khusus jika poin bernilai negatif."""
    pass


# ==========================================================
# 1. Abstraction
# ==========================================================
# Buat abstract class Pengguna
class Pengguna(ABC):
    def __init__(self, nama):
        # 1.1) Atribut: nama
        self.nama = nama

    # 1.2) Abstract method: akses()
    @abstractmethod
    def akses(self):
        pass


# Buat satu class turunan untuk mengaktifkan abstraksi: Member
class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        
        # 4.2) Jika poin < 0 raise PoinTidakValidError
        if poin < 0:
            raise PoinTidakValidError("Poin tidak boleh kurang dari 0 (negatif)!")
        
        # 1.1) Atribut: poin (pada class Member)
        self.poin = poin

    # 1.2) Implementasikan akses() untuk menampilkan hak akses member
    def akses(self):
        return f"Hak akses {self.nama}: Member (Dapat menukar poin dan mendapat diskon khusus)."

    # ==========================================================
    # 2. Special Methods (Pada class Member)
    # ==========================================================
    # 2.1) __str__() -> menampilkan "Member: Nama – Poin: X"
    def __str__(self):
        return f"Member: {self.nama} – Poin: {self.poin}"

    # 2.2) __add__() -> menjumlahkan poin dua member
    def __add__(self, other):
        if isinstance(other, Member):
            return self.poin + other.poin
        return NotImplemented

    # 2.3) __len__() -> mengembalikan panjang nama
    def __len__(self):
        return len(self.nama)


# ==========================================================
# 3. Exception Handling (Fungsi Helper Input)
# ==========================================================
def input_member(urutan):
    while True:
        try:
            nama = input(f"\nMasukkan nama Member {urutan}: ").strip()
            if nama == "":
                raise ValueError("Nama tidak boleh kosong!")

            # 3.1) Program meminta input poin dari user
            poin_input = input(f"Masukkan poin untuk {nama}: ").strip()

            # 3.3) Jika input kosong tampilkan pesan kesalahan
            if poin_input == "":
                raise ValueError("Input poin tidak boleh kosong!")

            # 3.2) Jika input bukan angka tangani dengan ValueError
            poin = int(poin_input)

            # Membuat objek (akan memicu PoinTidakValidError jika poin < 0)
            return Member(nama, poin)

        # 3.2 & 3.3) Penanganan ValueError (bukan angka atau input kosong)
        except ValueError as ve:
            print(f"[Error Input] {ve} (Pastikan poin berupa angka dan tidak kosong).")
        
        # 4.3) Tangani exception PoinTidakValidError
        except PoinTidakValidError as pe:
            print(f"[Error Poin] {pe}")


# ==========================================================
# 5. Program Utama (Buat 2 objek Member dan tampilkan)
# ==========================================================
if __name__ == "__main__":
    print("=== SISTEM MANAJEMEN MEMBER ===")

    # 5) Membuat 2 objek Member dari input user
    # 5.4) Saat menjalankan ini, coba masukkan poin negatif dulu untuk uji exception
    m1 = input_member(1)
    m2 = input_member(2)

    print("\n=== HASIL DATA MEMBER ===")
    # 5.1) Info Member (print()) -> memanggil __str__()
    print(m1)
    print(m1.akses())
    print("-" * 40)
    print(m2)
    print(m2.akses())

    print("\n=== UJI SPECIAL METHODS ===")
    # 5.2) Jumlah poin (m1 + m2) -> memanggil __add__()
    print(f"Total poin (m1 + m2): {m1 + m2}")

    # 5.3) Panjang nama (len(m1)) -> memanggil __len__()
    print(f"Panjang nama m1 ({m1.nama}): {len(m1)} karakter")
    print(f"Panjang nama m2 ({m2.nama}): {len(m2)} karakter")