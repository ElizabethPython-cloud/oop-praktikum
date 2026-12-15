import tkinter as tk
from tkinter import messagebox, ttk

# 5.b. Gunakan list of objects untuk menyimpan data tugas.
class Tugas:
    def __init__(self, judul, deadline):
        self.judul = judul
        self.deadline = deadline
        self.selesai = False

    def tandai_selesai(self):
        self.selesai = True

    def status(self):
        return "Selesai" if self.selesai else "Belum Selesai"

# 5.a. Buat aplikasi GUI untuk manajemen tugas (to-do list).
class AplikasiTodoList:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("560x400")

        self.daftar_tugas = []      # list of objects Tugas
        self.index_edit = None      # index tugas yang sedang diedit

        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()
        tk.Label(frame_input, text="Tugas:").grid(row=0, column=0, sticky=tk.W)
        self.entry_judul = tk.Entry(frame_input, width=35)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(frame_input, text="Deadline:").grid(row=1, column=0, sticky=tk.W)
        self.entry_deadline = tk.Entry(frame_input, width=35)
        self.entry_deadline.grid(row=1, column=1, padx=5, pady=5)

        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=5)
        tk.Button(frame_tombol, text="Tambah", width=10, command=self.tambah_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Edit", width=10, command=self.edit_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Hapus", width=10, command=self.hapus_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Tandai Selesai", width=12, command=self.tandai_selesai).pack(side=tk.LEFT, padx=4)

        # 5.d. Tampilkan tugas dalam Treeview.
        self.tree = ttk.Treeview(root, columns=("No", "Tugas", "Deadline", "Status"), show="headings", height=10)
        for kolom, lebar in [("No", 40), ("Tugas", 250), ("Deadline", 110), ("Status", 110)]:
            self.tree.heading(kolom, text=kolom)
            self.tree.column(kolom, width=lebar, anchor=tk.W if kolom == "Tugas" else tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # 5.c. Implementasikan fitur: tambah, hapus, edit, dan tandai selesai.
    def tambah_tugas(self):
        judul = self.entry_judul.get().strip()
        deadline = self.entry_deadline.get().strip()
        if not judul or not deadline:
            messagebox.showwarning("Peringatan", "Tugas dan deadline wajib diisi!")
            return
        if self.index_edit is not None:          # mode simpan hasil edit
            tugas = self.daftar_tugas[self.index_edit]
            tugas.judul, tugas.deadline = judul, deadline
            self.index_edit = None
            messagebox.showinfo("Sukses", "Tugas berhasil diperbarui!")
        else:
            self.daftar_tugas.append(Tugas(judul, deadline))
        self.kosongkan_input()
        self.refresh_tabel()

    def ambil_index_terpilih(self):
        terpilih = self.tree.selection()
        if not terpilih:
            messagebox.showwarning("Peringatan", "Pilih tugas terlebih dahulu!")
            return None
        return self.tree.index(terpilih[0])

    def edit_tugas(self):
        index = self.ambil_index_terpilih()
        if index is None:
            return
        tugas = self.daftar_tugas[index]
        self.kosongkan_input()
        self.entry_judul.insert(0, tugas.judul)
        self.entry_deadline.insert(0, tugas.deadline)
        self.index_edit = index
        messagebox.showinfo("Edit", "Ubah data pada kolom input, lalu klik Tambah untuk menyimpan.")

    def hapus_tugas(self):
        index = self.ambil_index_terpilih()
        if index is None:
            return
        tugas = self.daftar_tugas.pop(index)
        self.refresh_tabel()
        messagebox.showinfo("Sukses", f"Tugas '{tugas.judul}' berhasil dihapus!")

    def tandai_selesai(self):
        index = self.ambil_index_terpilih()
        if index is None:
            return
        self.daftar_tugas[index].tandai_selesai()
        self.refresh_tabel()

    def kosongkan_input(self):
        self.entry_judul.delete(0, tk.END)
        self.entry_deadline.delete(0, tk.END)

    def refresh_tabel(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for i, tugas in enumerate(self.daftar_tugas, start=1):
            self.tree.insert("", tk.END, values=(i, tugas.judul, tugas.deadline, tugas.status()))

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodoList(root)
    root.mainloop()
