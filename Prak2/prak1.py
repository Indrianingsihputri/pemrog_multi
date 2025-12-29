def convert_temparature(value, unit):
    if unit.upper() == 'C':
        return (value * 9/5) + 32
    elif unit.upper() == 'F':
        return (value - 32) * 5/9
    else:
        raise ValueError("Unit harus 'C' atau 'F'")
    
print("=========KONVERSI SUHU=========")
try: 
    input_suhu = float(input("Masukkan nilai suhu; "))
    unit = input("Masukkan satuan suhu ( 'C' untuk celcius atau 'F' untuk fahrenheit): ")
    konversi = convert_temparature(input_suhu, unit)
    if unit.upper() == 'C':
        print(f"{input_suhu}°C = {konversi:.2f}°F")
    elif unit.upper() == 'F':
        print(F"{input_suhu}°F = {konversi:.2f}°C")
    else:
        print("satuan tidak kenal.")
except ValueError as e:
    print("Terjadi kesalaha:", e)