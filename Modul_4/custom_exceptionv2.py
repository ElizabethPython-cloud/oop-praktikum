# a. Custom exception awal dari contoh kode
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass

# b. Custom exception baru jika umur < 5
class UmurTerlaluMudaError(Exception):
    """Kesalahan untuk umur di bawah batas minimum 5 tahun."""
    pass

# c. Custom exception baru jika umur > 100
class UmurTerlaluTuaError(Exception):
    """Kesalahan untuk umur melebihi batas maksimum 100 tahun."""
    pass

# e. Custom exception baru jika umur < 18 saat mendaftar akun
class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur kurang dari 18 tahun untuk pendaftaran akun."""
    pass

def set_umur(umur):
    # a. Validasi dasar dari contoh kode
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")

    # b. Validasi umur terlalu muda (< 5)
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda! Minimal umur adalah 5 tahun.")

    # c. Validasi umur terlalu tua (> 100)
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua! Maksimal umur adalah 100 tahun.")

    return umur

# e. Fungsi pendaftaran akun yang hanya menerima umur >= 18
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran akun gagal! Umur minimal harus 18 tahun.")
    return f"Akun berhasil dibuat untuk usia {umur} tahun."
if __name__ == "__main__":
    # d. Ulangi input sampai mendapatkan umur yang valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat! Silakan coba lagi.")
        except UmurTidakValidError as e:
            print("Error:", e)
        except UmurTerlaluMudaError as e:
            print("Error:", e)
        except UmurTerlaluTuaError as e:
            print("Error:", e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    # e. Uji fungsi daftar_akun(umur)
    try:
        hasil_akun = daftar_akun(umur)
    except AkunTidakDiizinkanError as e:
        print("Error:", e)
    else:
        print(hasil_akun)