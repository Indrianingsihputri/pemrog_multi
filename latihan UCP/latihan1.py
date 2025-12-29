#Buat fungsi keliling_persegi_panjang(panjang, lebar) yang menghitung keliling persegi panjang.
#Keliling = 2 × (panjang + lebar)

# Fungsi untuk menghitung keliling persegi panjang
def keliling_persegi_panjang(panjang, lebar):
    return 2 * (panjang + lebar)

# Program utama
p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))

print("Keliling persegi panjang =", keliling_persegi_panjang(p, l))
