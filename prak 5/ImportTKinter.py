import tkinter as tk
from tkinter import ttk

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")
root.resizable(True, True)

# Judul Aplikasi
# menggunakan 
judul = tk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", font=("Arial", 16, "bold"))
judul.pack(pady=20)

# Frame untuk input nilai
#
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

# Membuat 10 input nilai mata pelajaran
# Menggunakan for pada entry
entries = []
for i in range(10):
    label = tk.Label(frame_input, text=f"Nilai Mata Pelajaran {i+1}:", font=("Arial", 10))
    label.grid(row=i, column=0, sticky="w", padx=10, pady=5)
    
    entry = ttk.Entry(frame_input, width=10)
    entry.grid(row=i, column=1, pady=5)
    entries.append(entry)

# Label hasil prediksi
hasil_label = tk.Label(root, text="Hasil Prediksi Akan Muncul", font=("Arial", 12), fg="gray")
hasil_label.pack(pady=20)

# Fungsi untuk menampilkan hasil prediksi
def tampilkan_hasil():
    hasil_label.config(text="Prodi Teknologi Informasi", fg="red", font=("Arial", 12, "bold"))

# Tombol hasil prediksi
tombol = ttk.Button(root, text="Hasil Prediksi", command=tampilkan_hasil)
tombol.pack(pady=10)

# Menjalankan GUI
root.mainloop()
