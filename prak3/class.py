class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def Keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def Luas(self):
        return self.panjang * self.lebar
    
    def __str__(self):
        return f"Persegi Panjang, Panjang {self.panjang} cm, dan lebar {self.lebar} cm"

try:
        panjang_input = int(input("Masukkan panjang (cm):"))
        lebar_input = int(input("Masukkan lebar (cm):"))

        pp = PersegiPanjang(panjang_input, lebar_input)
        print("keliling:", pp.keliling(), "cm")
        print("luas:", pp.luas(), "cm^2")

except ValueError:
    print("input harus berupa angka.")
