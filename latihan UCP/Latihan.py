#Buatlah program Python untuk mendata informasi kendaraan dengan ketentuan berikut:
#Input:
#Nama Pemilik
#Merek Kendaraan
#Tahun Pembuatan (integer)
#Harga Kendaraan (float)
#Apakah kendaraan masih aktif digunakan? (iya/tidak → boolean)
#Simpan semua data ke dalam list.

# Input data kendaraan
nama = input("Masukkan nama pemilik: ")
merek = input("Masukkan merek kendaraan: ")
tahun = int(input("Masukkan tahun pembuatan: "))
harga = float(input("Masukkan harga kendaraan: "))
aktif_input = input("Apakah kendaraan masih digunakan? (iya/tidak): ")

# Ubah ke boolean
aktif = aktif_input.lower() == "iya"

# Simpan ke list
data = [nama, merek, tahun, harga, aktif]
label = ["Nama Pemilik", "Merek", "Tahun", "Harga", "Masih digunakan"]

# Tampilkan hasil input
print("\n===== Data Kendaraan =====")
print(f"{label[0]} : {data[0]}")
print(f"{label[1]} : {data[1]}")
print(f"{label[2]} : {data[2]}")
print(f"{label[3]} : {data[3]}")
print(f"{label[4]} : {data[4]}")

# Tampilkan tipe data
print("\nTipe Data:")
print(f"{label[0]} : {type(data[0])}")
print(f"{label[1]} : {type(data[1])}")
print(f"{label[2]} : {type(data[2])}")
print(f"{label[3]} : {type(data[3])}")
print(f"{label[4]} : {type(data[4])}")

#soal 2
#Buat program Python untuk mendata buku di perpustakaan:
#Input judul buku, pengarang, tahun terbit, harga, dan apakah buku masih tersedia (iya/tidak).
#Simpan ke dalam list.
#Tampilkan data dan tipe datanya.

judul = input("Masukkan judul buku: ")
pengarang = input("Masukkan nama pengarang: ")
tahun = int(input("Masukkan tahun terbit: "))
harga = float(input("Masukkan harga buku: "))
tersedia_input = input("Apakah buku masih tersedia? (iya/tidak): ")

tersedia = tersedia_input.lower() == "iya"

data = [judul, pengarang, tahun, harga, tersedia]   
label = ["Judul", "Pengarang", "Tahun", "Harga", "Tersedia"]

print("\n===== Data Buku =====")
for i in range(len(data)):
    print(f"{label[i]} : {data[i]}")

print("\nTipe Data:")
for i in range(len(data)):
    print(f"{label[i]} : {type(data[i])}")
