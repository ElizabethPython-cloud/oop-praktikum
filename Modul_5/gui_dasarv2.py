import tkinter as tk
from tkinter import messagebox

class AplikasiEntry:
    def __init__(self, root):
        self.root = root
        self.root.title("Latihan GUI Dasar")
        self.root.geometry("340x210")

        # 3.a. Buat aplikasi GUI dengan 3 komponen: Label, Entry, dan Button.
        self.label = tk.Label(root, text="Masukkan teks di bawah ini:", font=("Arial", 12))
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, width=32, font=("Arial", 11))
        self.entry.pack(pady=5)

        self.tombol_tampil = tk.Button(root, text="Tampilkan", width=12,
                                       command=self.tampilkan_isi)
        self.tombol_tampil.pack(pady=8)

        # 3.c. Tambahkan button untuk menghapus isi Entry.
        self.tombol_hapus = tk.Button(root, text="Hapus", width=12,
                                      command=self.hapus_isi)
        self.tombol_hapus.pack(pady=2)

    # 3.b. Menampilkan isi Entry di messagebox ketika button diklik.
    def tampilkan_isi(self):
        isi = self.entry.get().strip()
        if isi:
            messagebox.showinfo("Isi Entry", f"Anda mengetik: {isi}")
        else:
            messagebox.showwarning("Peringatan", "Entry masih kosong!")

    def hapus_isi(self):
        self.entry.delete(0, tk.END)
        self.entry.focus()

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiEntry(root)
    root.mainloop()
