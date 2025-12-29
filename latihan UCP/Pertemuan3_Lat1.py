#1. Write a PYTHON program to evaluate the student performance

    # If % is >=90 then Excellent performance

    # If % is >=80 then  Very Good performance

    # If % is >=70 then Good performance

    # If % is >=60 then average performance 

percentage = float(input("Masukkan persentase nilai siswa: "))

if percentage >= 90:
    print("Excellent performance")
elif percentage >= 80:
    print("Very Good performance")
elif percentage >= 70:
    print(" Good performance")
elif percentage >= 60:
    print("Average performance")
else:
    print("Needs Improvement")

#2
#Write a PYTHON program to find largest of three numbers!
a = float(input("Masukkan angka pertama: "))
b = float(input("Masukkan angka kedua: "))
c = float(input("Masukkan angka ketiga: "))

if a >= b and a >= c:
    largest = a #a paling gedhe
if b >= a and b >= c:
    largest = b
else:
    largest = c

print("Angka terbesar adalah: ", largest)


#3
#Write a PYTHON program to print Fibonacci series up to n!

n = int(input("Masukkan nilai n untuk batas deret Fibonacci: "))

a, b = 0, 1 #angka pertamanya "a" itu nilainya 0, dan angka berikutnya yang "b" nilainya 1. (boleh juga dimulai dari angka lain selain 0 dan 1)

print("Deret Fibonacci hingga", n, ":") #n sesuai tadi yang kita masukkin diinputnya
while a <= n:
    print(a, end=" ") #Mencetak nilai a (angka Fibonacci saat ini) 
    a, b = b, a + b   #end=" " membuat angka dicetak dengan spasi bukan baris baru
                      #a, b = b, a + b 
                      #   a diisi dengan nilai b sebelumnya
                      #   b diisi dengan jumlah a dan b sebelumnya

#4
#Write a PYTHON program to print odd numbers up to n!

n = int(input("Masukkan nilai n untuk mencetak bilangan ganjil: "))
#Buat masukkin batas nilainya, semisal masukkin 20 berarti bilangan ganjil yang akan disebutin yaitu yang under 20

print("Bilangan ganjil hingga", n, ":") #n nya tergantung tadi yang diinputkan
for i in range(1, n+1, 2):#untuk indeks i dari range 1 dan increment(n+1)--di mana yang disebutin dilangkahin 2 karena mau munculin yang ganjil aja
    print(i, end=" ") #nampilin dari yang indeks pertama 1 dan diakhiri sesuai yang diinput tadi


#5
#Write a PYTHON program to produce following design

    #1

    #2 2

    #3 3 3

    #4 4 4 4 

    #5 5 5 5 5

    #If user enters n value as 5

n = int(input("Masukkan nilai n: "))

print("Desain pola:")
for i in range(1, n + 1): #membuat perulangan sampai angka n yang ditentukan
    print((str(i) + " ") * i) #str(i)--> mengubah angka i jadi string
                            # + " "  --> menambahkan spasi setelah angka
                            # * i    --> mengulang teks sebanyak i kali