#buatlah fungsi tampa parameter hitung katagori berat badan berdasarkan BMI. 
#Input dan user : 
# - berat badan (kg). 
# - tinggi badan (cm). 
#Jika  berat atau tinggi <= 0, tampilkan pesan: "input tidak valid." dan keluar dari fungsi. 
#Rumus BMI = berat / (tinggi/100)pangkat2. 
#katagori: 
# -BMI < 18.5 -> "kurus". 
# - 18.5 <= BMI < 25 -> "NORMAL".
# -25 <= BMI < 30 -> "Gemuk". 
# -BMI > 30 ->"Obesitas". 
# tampilkan nilai BMI dan Katagori 

# Fungsi tanpa parameter untuk menghitung BMI dan menampilkan kategorinya
def hitung_bmi():
    # Meminta input dari pengguna
    berat = float(input("Masukkan berat badan (kg): "))
    tinggi = float(input("Masukkan tinggi badan (cm): "))

    # Validasi input: berat dan tinggi tidak boleh <= 0
    if berat <= 0 or tinggi <= 0:
        print("Input tidak valid.")
        return  # keluar dari fungsi

    # Menghitung nilai BMI
    bmi = berat / ((tinggi / 100) ** 2)

    # Menentukan kategori BMI
    if bmi < 18.5:
        kategori = "Kurus"
    elif bmi < 25:
        kategori = "Normal"
    elif bmi < 30:
        kategori = "Gemuk"
    else:
        kategori = "Obesitas"

    # Menampilkan hasil
    print(f"\nNilai BMI Anda: {bmi:.2f}")
    print(f"Kategori: {kategori}")

# Memanggil fungsi
hitung_bmi()