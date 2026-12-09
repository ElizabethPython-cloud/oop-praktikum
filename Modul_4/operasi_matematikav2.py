def operasi():
    # a. Praktikkan contoh kode dasar operasi aritmatika
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()
    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        # b. Pesan khusus jika user memasukkan string kosong / menekan Enter
        if x == "" and y == "":
            raise ValueError("Kedua input kosong (kamu menekan Enter). Silakan masukkan angka.")
        if x == "":
            raise ValueError("Angka pertama kosong (kamu menekan Enter). Tidak boleh kosong.")
        if y == "":
            raise ValueError("Angka kedua kosong (kamu menekan Enter). Tidak boleh kosong.")

        a = float(x)
        b = float(y)

        # c. Validasi angka positif; jika negatif tampilkan pesan error yang sesuai
        if a < 0 and b < 0:
            raise ValueError("Kedua angka negatif! Hanya angka positif (>= 0) yang diperbolehkan.")
        if a < 0:
            raise ValueError("Angka pertama negatif! Hanya angka positif (>= 0) yang diperbolehkan.")
        if b < 0:
            raise ValueError("Angka kedua negatif! Hanya angka positif (>= 0) yang diperbolehkan.")

        if pilihan == "1":
            # a. PEMBAGIAN
            hasil = a / b  # dapat memunculkan ZeroDivisionError
        elif pilihan == "2":
            # a. PERKALIAN
            hasil = a * b
        else:
            raise ValueError("Pilihan operasi tidak valid. Gunakan 1 atau 2.")

    except ValueError as ve:
        print("Input salah:", ve)
    except ZeroDivisionError:
        print("Error pembagian: Penyebut tidak boleh nol pada operasi pembagian!")
    except Exception as e:
        print("Terjadi kesalahan tak terduga:", e)

    # d. Blok else hanya berjalan jika tidak ada exception
    else:
        print(f"Hasil operasi: {hasil}")

    # e. Blok finally selalu berjalan untuk menampilkan pesan akhir
    finally:
        print("Selesai memproses input.")


if __name__ == "__main__":
    operasi()