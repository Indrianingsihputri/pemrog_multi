# 1. Create a function that converts temperature from Celsius to Fahrenheit and vice versa. 
# The function accepts two parameters, namely the temperature value and the temperature unit ('C' for Celsius, 'F' for Fahrenheit).

def convert_temperature(value, unit): # value(nilai suhu yang mau dikonfersikan)
    if unit.upper() == 'C' :          # unit(satuan suhu C/F)
        return (value * 9/5) + 32     #Jika input C maka dikonversikan ke F
    elif unit.upper() == 'F':         # unit.upper() --> mengubah input agar huruf besar semua
        return (value - 32) * 5/9     #Jika input F dikonversi ke C
    else:
        raise ValueError("Unit harus 'C' atau 'F'") #Kalau unit tidak valid maka muncul error
    #CATATAN : ada return-nya kerena fungsi, dan return nya ada di setiap if, elif

print("==========KONVERSI SUHU===========")
try:
    input_suhu = float(input("Masukkan nilai suhu: "))
    unit = input("Masukkan satuan suhu('C' untuk Celcius atau 'F' untuk Fahrenheit): ")
    konversi = convert_temperature(input_suhu, unit) #manggil fungsi yang sebelumnya dengan parameter baru : input_suhu, unit
    if unit.upper() == 'C':
        print(f"{input_suhu}C = {konversi:.2f}F") # :.2f membulatkan hasil ke 2 angka decimal
    elif unit.upper() == 'F':
        print(f"{input_suhu}F = {konversi:.2f}C")
    else:
        print("Satuan tidak dikenal.")
except ValueError as e:
    print("Terjadi kesalahan:", e)


# 2. Use the lambda function to create a function that calculates the area of a circle!
#  Input is the length from the center of the circle to the border (jari-jari lingkaran).

luas_lingkaran = lambda jejari: 3.14150 * jejari ** 2 # ** --> pangkat 2

print("\n======== HITUNG LUAS LINGKARAN ========")
try:
    jejari = float(input("Masukkan jari-jari lingkaran: "))
    result = luas_lingkaran(jejari) #manggil konversi lambda (rumusnya)
    print({f"Luas lingkaran dengan jari-jari {jejari} adalah {result:.2f}"})
except ValueError:
    print("Input harus berupa angka!")