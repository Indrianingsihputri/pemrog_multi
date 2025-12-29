#sebuah perpustakaan umy ingin menanta ulang katalog bukunya. 
#saat ini, percatatan masih menggunakan kartu manual sehingga sulit mengetahui buku apa yang sering dipinjam
#atau buku yang mana hilang. perputakaan ingin aplikasi untuk mencatat judul buku, pengarang, tahun terbit, 
#dan katagori. mereka ingin mencari buku berdasarkan katagori, pengarang, atau tahun terbit tertentu.
#selain itu, mereka ingin fitur untuk menandai buku yang sedang dipinjam oleh anggota. 
#sebagai pengembang, kamu bertugas membuat aplikasi yang membantu pustakawan mengelola koleksi buku agar lebih rapih dan mudah dilacak.
#data: 
# mencatat: judul buku, pengarang, tahun terbit, dan katagori.
# mencari buku berdasarkan katagori, pengarang, atau tahun terbit tertentu.
#fitur: menandai buku yang sedang dipinjam oleh anggota.


import tkinter as tk
from tkinter import messagebox

#Class Perpustakaan
class Perpustakaan:
    def __init__(self, judul, pengarang, tahun):
        self._judul = judul
        self._pengarang = pengarang
        self._tahun = tahun

    def getData(self):
        return f"Judul: {self._judul}\nPengarang: {self._nama}\nTahun: {self._tahun}"
    
class Anggota(Perpustakaan):
    def __init__(self, judul, pengarang, tahun, peminjaman):
        super().__init__(judul, pengarang, tahun)
        self.peminjaman = peminjaman

    def getStatus(self):
        return f"Anggota  {self.peminjaman}"
    
def tambah_data():
    # Ambil data dari input form
    judul = entry_judul.get()
    pengarang = entry_pengarang.get()
    tahun = entry_tahun.get()
    peminjaman = entry_peminjaman.get()
    
    # Validasi input tidak boleh kosong
    if not nama or not bulan or not tahun or not peminjaman:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return
    
def simpan(): 
    ang = Anggota(
        entry_judul.get(),
        entry_pengarang.get(),
        float(entry_tahun.get()),
    )
    output.set(ang.getData() + "\nStatus: " + ang.getStatus())

root = tk.Tk()
root.title("Mengelola koleksi buku")
tk.Label(root, text="judul").grid(row=0, column=0)
tk.Label(root, text="pengarang").grid(row=1, column=0)
tk.Label(root, text="tahun").grid(row=2, column=0)
tk.Label(root, text="peminjaman").grid(row=3, column=0)

entry_judul = tk.Entry(root)
entry_pengarang = tk.Entry(root)
entry_tahun = tk.Entry(root)
entry_peminjaman = tk.Entry(root)

entry_judul.grid(row=0, column=1)
entry_pengarang.grid(row=1, column=1)
entry_tahun.grid(row=2, column=1)
entry_peminjaman.grid(row=3, column=1)

tk.Button(root, text="Simpan", command=simpan).grid(row=4, column=1)

output = tk.StringVar()
tk.Label(root, textvariable=output, justify="left").grid(row=5, column=0, columnspan=2)

root.mainloop()