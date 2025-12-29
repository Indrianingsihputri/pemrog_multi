#cek font tersedia
from tkinter import Tk, font

root = Tk()
available_fonts = font.families()  # Mendapatkan daftar font
print(available_fonts)  # Cetak semua font yang tersedia
root.destroy()  # Tutup window