# 1 label judul apk prediksi prodi pilihan
# 10 input nilai mata pelanjaran 
# 1 button bertuliskan hasil prediksi
# 1 label luaran hasil produksi
#Atur posisi GUI sebaik mungkin 
#Fungsi hasil prediksi menuliskan prodi teknologi informasi
#  apapun input yang diberikan ()

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")
root.resizable(True, True)

judul = tk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", font=("Indri", 16, "bold"))
judul.pack(pady=20)

frame_input = tk.Frame(root)
frame_input.pack(pady=10)

entries = []
for i in range(10):
    label = tk.Label(frame_input, text=f"Nilai Mata Pelajaran {i+1}:", font=("Indri", 10))
    label.grid(row=i, column=0, sticky="w", padx=10, pady=5)
    
    entry = ttk.Entry(frame_input, width=10)
    entry.grid(row=i, column=1, pady=5)
    entries.append(entry)

hasil_label = tk.Label(root, text="Hasil Prediksi Akan Muncul", font=("Indri", 12), fg="gray")
hasil_label.pack(pady=20)

def tampilkan_hasil():
    hasil_label.config(
        text="Prodi Teknologi Informasi", 
        fg="red", 
        font=("Indri", 12, "bold"))

tombol = ttk.Button(root, text="Hasil Prediksi", command=tampilkan_hasil)
tombol.pack(pady=10)

# menampilkan
root.mainloop()