luas_lingkaran = lambda jejari: 3.14159 * jejari ** 2

print("\n======== Hitung Luas Lingkaran =========")
try:
    jejari = float(input("Masukkan jari-jari Lingkaran: "))
    result = luas_lingkaran(jejari)
    print(f"Luas Lingkaran dengan jari jari {jejari} adalah {result:.2f}")
except ValueError:
    print("Input harus berupa angka")