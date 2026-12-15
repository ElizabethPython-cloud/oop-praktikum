import tkinter as tk
from tkinter import messagebox

# 4.a. Buat aplikasi GUI untuk konversi suhu (Celsius ke Fahrenheit).
# 4.b. Gunakan class untuk mengorganisir komponen GUI.
class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("340x230")
        self.root.resizable(False, False)

        tk.Label(root, text="Konversi Celsius ke Fahrenheit",
                 font=("Arial", 13, "bold")).pack(pady=10)

        frame_input = tk.Frame(root)
        frame_input.pack(pady=5)
        tk.Label(frame_input, text="Suhu (°C):", font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.entry_celsius = tk.Entry(frame_input, width=15, font=("Arial", 11), justify=tk.RIGHT)
        self.entry_celsius.grid(row=0, column=1, padx=5)

        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=10)
        tk.Button(frame_tombol, text="Konversi", width=10,
                  command=self.konversi).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_tombol, text="Reset", width=10,
                  command=self.reset).pack(side=tk.LEFT, padx=5)

        self.label_hasil = tk.Label(root, text="Hasil: -", font=("Arial", 12), fg="blue")
        self.label_hasil.pack(pady=10)

    def celsius_ke_fahrenheit(self, celsius):
        return (celsius * 9 / 5) + 32

    # 4.c. Tambahkan validasi input.
    def konversi(self):
        teks = self.entry_celsius.get().strip()
        if teks == "":
            messagebox.showwarning("Peringatan", "Input suhu tidak boleh kosong!")
            return
        try:
            celsius = float(teks.replace(",", "."))
        except ValueError:
            messagebox.showerror("Input Tidak Valid", f"'{teks}' bukan angka. Masukkan angka yang benar!")
            return
        if celsius < -273.15:
            messagebox.showerror("Input Tidak Valid", "Suhu tidak boleh di bawah -273.15 °C (nol mutlak)!")
            return
        fahrenheit = self.celsius_ke_fahrenheit(celsius)
        self.label_hasil.config(text=f"Hasil: {celsius:.2f} °C = {fahrenheit:.2f} °F")

    def reset(self):
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")

if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()
