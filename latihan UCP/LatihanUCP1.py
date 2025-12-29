#Buatlah fungsi nama kota dengan 1 parameter kota bertipe string (40)
#Tambahkan kondisi jika panjang string kota kurang dari 4 karakter, raise exception ValueError("nama kota terlalu pendek.")
#   dan keluar dari fungsi(20)
#Jika panjang string kota cukup panjang(4 karakter atau lebih), cetak pesan: 
#   "Selamat datang di [kota]!" di mana [kota] adalah nilai dari parameter kota(20)
#Sesuaikan fungsi agar jika dipanggil tanpa parameter, menggunakan nilai default "Yogyakarta"(20)

def nama_kota (kota= "Yogyakarta"):
    if len(kota) >= 4:
        print(f"Selamat datang di {kota}!")
    else:
        raise ValueError("nama kota terlalu pendek.")

nama_kota()
try:
    input_namaKota = str(input("Masukkan nama kota : "))
    nk = nama_kota(input_namaKota)
except ValueError:
    print ("nama kota terlalu pendek.")