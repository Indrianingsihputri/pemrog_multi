#erlin = input("Apakah anda suka python? (ya/tidak) : ")

#Input string
name = input("Masukkan nama lengkap Anda: ")

#Input Integer
age = int(input("Masukkan umur Anda: "))

#Input float
height = float(input("Masukkan tinggi Anda dalam cm: "))

#Input boolean
bool_python_input = input("Apakah Anda suka Python? (iya/tidak): ")
bool_python = bool_python_input.lower() == "iya"

# .lower() mengubah jawaban pengguna menjadi huruf kecil (lowercase) untuk memudahkan perbandingan.
# Contoh:
# -"Iya" → "iya"
# -"TIDAK" → "tidak"

#Simpan jawaban dan label ke dalam list
answers = [name, age, height, bool_python] #--> 0, 1, 2, 3
labels = ["Nama", "Umur", "Tinggi", "Suka Python"] #keterangannya untuk jelasin jawaban yg diinputin

##LIST : kayak list nama --> urutannya dari 0, pake kurung kotak []
#KALO MAU GABUNGIN 2 hal yang beda tipe pake f string

#Tampilkan hasil tanpa menggunakan perulangan
print("\n===== Output Data =====-")
print(f"{labels[0]} : {answers[0]}")
print(f"{labels[1]} : {answers[1]}")
print(f"{labels[2]} : {answers[2]}")
print(f"{labels[3]} : {answers[3]}")

#Tampilkan tipe data dari setiap jawaban
print("\nTipe data dari setiap jawaban:")
print(f"{labels[0]} : {type(answers[0])}")
print(f"{labels[1]} : {type(answers[1])}")
print(f"{labels[2]} : {type(answers[2])}")
print(f"{labels[3]} : {type(answers[3])}")


#labels[0] = Mengambil label pertama dari list labels ("Nama")
#answers[0] = Mengambil data pertama dari list answers (misal: "Budi")
#f"..." = Cara modern menulis teks yang bisa menyisipkan variabel ({...})/ f"..." adalah cara modern dan praktis untuk menggabungkan teks dengan nilai variabel dalam Python. Singkatan dari "formatted string" (string yang diformat).
#    -Awali string dengan f sebelum tanda kutip.
#    Letakkan variabel/ekspresi dalam { } di dalam teks.
#    Python akan otomatis mengganti {variabel} dengan nilainya.
#: = Pemisah antara label dan data (misal: "Nama : Budi")

# == perbandingan. Dalam case ini yang dibandingkan iya/tidak, = nilai
#keyword f agara terformat jadi string