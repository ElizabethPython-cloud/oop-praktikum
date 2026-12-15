import tkinter as tk
from tkinter import messagebox, ttk


# 1. Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self):
        return f"{self.nim} | {self.nama} | {self.jurusan} | IPK: {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        if not 0.0 <= ipk_baru <= 4.0:
            raise ValueError("IPK harus berada di antara 0.00 - 4.00")
        self.ipk = ipk_baru


# 2. Collections: dictionary objek Mahasiswa dengan NIM sebagai key
class DataMahasiswa:
    def __init__(self):
        self.data = {}

    def tambah(self, mahasiswa):
        if mahasiswa.nim in self.data:
            raise KeyError(f"NIM {mahasiswa.nim} sudah terdaftar")
        self.data[mahasiswa.nim] = mahasiswa

    def hapus(self, nim):
        return self.data.pop(nim)

    def cari(self, kata_kunci):
        kata_kunci = kata_kunci.lower()
        return [m for m in self.data.values()
                if kata_kunci in m.nim.lower() or kata_kunci in m.nama.lower()]

    def tampilkan_semua(self):
        return list(self.data.values())

    def filter_jurusan(self, jurusan):
        if jurusan == "Semua":
            return self.tampilkan_semua()
        return [m for m in self.data.values() if m.jurusan == jurusan]

    def daftar_jurusan(self):
        return sorted({m.jurusan for m in self.data.values()})

    # 4. Fitur tambahan
    def rata_rata_ipk(self):
        if not self.data:
            return 0.0
        return sum(m.ipk for m in self.data.values()) / len(self.data)

    def ipk_tertinggi(self):
        if not self.data:
            return None
        return max(self.data.values(), key=lambda m: m.ipk)

    def export_txt(self, nama_file):
        with open(nama_file, "w", encoding="utf-8") as file:
            file.write("DATA MAHASISWA\n")
            file.write("=" * 60 + "\n")
            for m in self.data.values():
                file.write(m.info() + "\n")
            file.write("=" * 60 + "\n")
            file.write(f"Jumlah mahasiswa : {len(self.data)}\n")
            file.write(f"Rata-rata IPK    : {self.rata_rata_ipk():.2f}\n")


# 3. GUI Sistem Manajemen Mahasiswa
class AplikasiMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("720x560")
        self.data_mhs = DataMahasiswa()

        # 3.a. Frame input data mahasiswa
        frame_input = tk.LabelFrame(root, text="Input Data Mahasiswa", padx=10, pady=5)
        frame_input.pack(fill=tk.X, padx=10, pady=5)
        self.entries = {}
        for i, label in enumerate(["NIM", "Nama", "Jurusan", "IPK"]):
            tk.Label(frame_input, text=f"{label}:").grid(row=i // 2, column=(i % 2) * 2, sticky=tk.W, padx=5, pady=3)
            entry = tk.Entry(frame_input, width=28)
            entry.grid(row=i // 2, column=(i % 2) * 2 + 1, padx=5, pady=3)
            self.entries[label] = entry

        # 3.b. Tombol operasi CRUD
        frame_crud = tk.Frame(root)
        frame_crud.pack(pady=5)
        tombol_crud = [("Tambah", self.tambah), ("Tampilkan Semua", self.tampilkan_semua),
                       ("Update IPK", self.update), ("Hapus", self.hapus), ("Bersihkan", self.bersihkan_input)]
        for teks, perintah in tombol_crud:
            tk.Button(frame_crud, text=teks, width=13, command=perintah).pack(side=tk.LEFT, padx=3)

        # 3.d. Pencarian NIM/Nama & 3.e. Filter jurusan
        frame_cari = tk.Frame(root)
        frame_cari.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(frame_cari, text="Cari NIM/Nama:").pack(side=tk.LEFT)
        self.entry_cari = tk.Entry(frame_cari, width=20)
        self.entry_cari.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_cari, text="Cari", width=8, command=self.cari).pack(side=tk.LEFT)
        tk.Label(frame_cari, text="   Filter Jurusan:").pack(side=tk.LEFT)
        self.combo_jurusan = ttk.Combobox(frame_cari, values=["Semua"], state="readonly", width=18)
        self.combo_jurusan.current(0)
        self.combo_jurusan.pack(side=tk.LEFT, padx=5)
        self.combo_jurusan.bind("<<ComboboxSelected>>", lambda event: self.filter())

        # 3.c. Treeview untuk menampilkan daftar mahasiswa
        kolom = ("NIM", "Nama", "Jurusan", "IPK")
        self.tree = ttk.Treeview(root, columns=kolom, show="headings", height=11)
        for nama_kolom, lebar in zip(kolom, (110, 220, 200, 80)):
            self.tree.heading(nama_kolom, text=nama_kolom)
            self.tree.column(nama_kolom, width=lebar, anchor=tk.CENTER if nama_kolom in ("NIM", "IPK") else tk.W)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form_dari_tabel)

        # 4. Tombol fitur tambahan
        frame_fitur = tk.Frame(root)
        frame_fitur.pack(pady=8)
        tk.Button(frame_fitur, text="Rata-rata IPK", width=15, command=self.tampil_rata_rata).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_fitur, text="IPK Tertinggi", width=15, command=self.tampil_tertinggi).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_fitur, text="Export ke TXT", width=15, command=self.export).pack(side=tk.LEFT, padx=4)

    # 5.d. Validasi input
    def ambil_input(self):
        nim = self.entries["NIM"].get().strip()
        nama = self.entries["Nama"].get().strip()
        jurusan = self.entries["Jurusan"].get().strip()
        ipk_teks = self.entries["IPK"].get().strip()
        if not (nim and nama and jurusan and ipk_teks):
            raise ValueError("Semua field (NIM, Nama, Jurusan, IPK) wajib diisi!")
        if not nim.isdigit():
            raise ValueError("NIM hanya boleh berisi angka!")
        try:
            ipk = float(ipk_teks.replace(",", "."))
        except ValueError:
            raise ValueError("IPK harus berupa angka, contoh: 3.75")
        if not 0.0 <= ipk <= 4.0:
            raise ValueError("IPK harus berada di antara 0.00 - 4.00")
        return nim, nama, jurusan, ipk

    def tambah(self):
        try:
            nim, nama, jurusan, ipk = self.ambil_input()
            self.data_mhs.tambah(Mahasiswa(nim, nama, jurusan, ipk))
        except ValueError as e:
            messagebox.showerror("Input Tidak Valid", str(e))
            return
        except KeyError as e:
            messagebox.showerror("Data Duplikat", str(e).strip("'"))
            return
        self.perbarui_jurusan()
        self.tampilkan_semua()
        self.bersihkan_input()
        messagebox.showinfo("Sukses", f"Mahasiswa {nama} berhasil ditambahkan!")

    def update(self):
        nim = self.entries["NIM"].get().strip()
        if nim not in self.data_mhs.data:
            messagebox.showwarning("Peringatan", "Pilih atau masukkan NIM yang sudah terdaftar!")
            return
        try:
            ipk_baru = float(self.entries["IPK"].get().strip().replace(",", "."))
            self.data_mhs.data[nim].update_ipk(ipk_baru)
        except ValueError as e:
            messagebox.showerror("Input Tidak Valid", f"IPK tidak valid. {e}")
            return
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"IPK mahasiswa {nim} berhasil diperbarui menjadi {ipk_baru:.2f}")

    def hapus(self):
        terpilih = self.tree.selection()
        if not terpilih:
            messagebox.showwarning("Peringatan", "Pilih mahasiswa yang akan dihapus!")
            return
        nim = str(self.tree.item(terpilih[0])["values"][0])
        if messagebox.askyesno("Konfirmasi", f"Hapus mahasiswa dengan NIM {nim}?"):
            mhs = self.data_mhs.hapus(nim)
            self.perbarui_jurusan()
            self.tampilkan_semua()
            self.bersihkan_input()
            messagebox.showinfo("Sukses", f"Mahasiswa {mhs.nama} berhasil dihapus!")

    def cari(self):
        kata_kunci = self.entry_cari.get().strip()
        if not kata_kunci:
            messagebox.showwarning("Peringatan", "Masukkan NIM atau Nama yang dicari!")
            return
        hasil = self.data_mhs.cari(kata_kunci)
        self.isi_tabel(hasil)
        if not hasil:
            messagebox.showinfo("Hasil Pencarian", f"Mahasiswa '{kata_kunci}' tidak ditemukan.")

    def filter(self):
        self.isi_tabel(self.data_mhs.filter_jurusan(self.combo_jurusan.get()))

    def tampilkan_semua(self):
        self.combo_jurusan.current(0)
        self.isi_tabel(self.data_mhs.tampilkan_semua())

    def tampil_rata_rata(self):
        if not self.data_mhs.data:
            messagebox.showwarning("Peringatan", "Belum ada data mahasiswa!")
            return
        messagebox.showinfo("Rata-rata IPK",
                            f"Rata-rata IPK {len(self.data_mhs.data)} mahasiswa: {self.data_mhs.rata_rata_ipk():.2f}")

    def tampil_tertinggi(self):
        mhs = self.data_mhs.ipk_tertinggi()
        if mhs is None:
            messagebox.showwarning("Peringatan", "Belum ada data mahasiswa!")
            return
        messagebox.showinfo("IPK Tertinggi", f"Mahasiswa dengan IPK tertinggi:\n{mhs.info()}")

    def export(self):
        if not self.data_mhs.data:
            messagebox.showwarning("Peringatan", "Belum ada data untuk diekspor!")
            return
        try:
            self.data_mhs.export_txt("data_mahasiswa.txt")
            messagebox.showinfo("Export Berhasil", "Data berhasil diekspor ke file data_mahasiswa.txt")
        except OSError as e:
            messagebox.showerror("Export Gagal", f"Gagal menyimpan file: {e}")

    def isi_tabel(self, daftar):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for m in daftar:
            self.tree.insert("", tk.END, values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))

    def isi_form_dari_tabel(self, event):
        terpilih = self.tree.selection()
        if terpilih:
            nilai = self.tree.item(terpilih[0])["values"]
            self.bersihkan_input()
            for label, isi in zip(["NIM", "Nama", "Jurusan", "IPK"], nilai):
                self.entries[label].insert(0, str(isi))

    def perbarui_jurusan(self):
        self.combo_jurusan["values"] = ["Semua"] + self.data_mhs.daftar_jurusan()

    def bersihkan_input(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiMahasiswa(root)
    root.mainloop()
