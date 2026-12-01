# --- Bagian a: Buat class ManajerInventori dengan methods: tambah_barang, hapus_barang, lihat_inventori ---
class ManajerInventori:
    def __init__(self):
        self.inventori = {}

    def tambah_barang(self, nama_barang, jumlah):
        if jumlah <= 0:
            return "Jumlah barang harus lebih dari 0."
        # --- Bagian b: Penambahan stok barang ---
        if nama_barang in self.inventori:
            self.inventori[nama_barang] += jumlah
        else:
            self.inventori[nama_barang] = jumlah
        return f"Stok {nama_barang} ditambah {jumlah}. Total stok: {self.inventori[nama_barang]}"

    def hapus_barang(self, nama_barang, jumlah):
        if nama_barang not in self.inventori:
            return f"Barang '{nama_barang}' tidak ditemukan di inventori."
        if jumlah <= 0:
            return "Jumlah yang dikurangi harus lebih dari 0."
        # --- Bagian b: Pengurangan stok barang ---
        if jumlah > self.inventori[nama_barang]:
            return f"Stok {nama_barang} tidak mencukupi (tersisa {self.inventori[nama_barang]})."
        self.inventori[nama_barang] -= jumlah
        if self.inventori[nama_barang] == 0:
            del self.inventori[nama_barang]
            return f"Stok {nama_barang} habis dan dihapus dari inventori."
        return f"Stok {nama_barang} dikurangi {jumlah}. Sisa stok: {self.inventori[nama_barang]}"

    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori kosong."
        daftar = ["Daftar Inventori:"]
        for barang, stok in self.inventori.items():
            daftar.append(f"- {barang}: {stok}")
        return "\n".join(daftar)


# --- Bagian c: Demonstrasikan semua method yang telah dibuat ---
inventori = ManajerInventori()

print(inventori.tambah_barang("Keyboard Mechanical", 10))
print(inventori.tambah_barang("Mouse Wireless", 15))
print(inventori.tambah_barang("Keyboard Mechanical", 5))
print()
print(inventori.lihat_inventori())
print()
print(inventori.hapus_barang("Mouse Wireless", 5))
print(inventori.hapus_barang("Keyboard Mechanical", 15))
print()
print(inventori.lihat_inventori())