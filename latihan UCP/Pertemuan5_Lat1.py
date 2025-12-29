class PersegiPanjang:
    def _init_(self, panjang, lebar): #constructor
        self.panjang = panjang
        self.lebar = lebar
    
    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar
    
    def _str_(self): #ubah jadi string
        return f"Persegi panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"
    
try:
    panjang_input = int(input("Masukkan panjang (cm): "))
    lebar_input = int(input("Masukkan lebar (cm): "))

    pp = PersegiPanjang(panjang_input, lebar_input) #buat pp untk manggil fungsinya dengan parameter yg sama tp versi yg di sini
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm")

except ValueError:
    print("Input harus berupa angka.")

#Buatlah kelas dengan persegi panjang yang mempunyai properti panjang dan lebar!
#Buatlah konstruktor nya!
#Buatlah fungsi untuk menghitung keliling nya!
#Buatlah fungsi untuk menghitung luas nya!
#Buatlah fungsi _str_ nya sehingga bisa menampilkan string objectnya! contoh: persegi panjang, panjang 3 cm, dan lebar 2 cm