import tkinter as tk
from tkinter import ttk, messagebox

# Fungsi untuk menampilkan hasil prediksi
def hasil_prediksi():
    messagebox.showinfo("Hasil Prediksi", "Prediksi: Teknologi Informasi")

# Membuat window utama
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("420x520")
root.resizable(False, False)
root.configure(bg="#F9F5F0")  # warna soft cream

# Warna tema soft
warna_bg = "#F9F5F0"
warna_label = "#5E5E5E"
warna_aksen = "#A3C9A8"  # hijau pastel
warna_tombol = "#E8D4B0"  # beige pastel
warna_tombol_hover = "#D9BFA9"

# Style ttk
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background=warna_bg, foreground=warna_label, font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6, relief="flat")
style.map("TButton", background=[("active", warna_tombol_hover)])
style.configure("TEntry", fieldbackground="white", foreground="black", relief="flat", padding=2)

# Frame utama di tengah
main_frame = tk.Frame(root, bg=warna_bg)
main_frame.pack(expand=True)  # semua isi center

# Label Judul
judul = ttk.Label(main_frame,
                  text="Aplikasi Prediksi Prodi Pilihan",
                  font=("Segoe UI", 14, "bold"),
                  foreground=warna_aksen,
                  background=warna_bg)
judul.pack(pady=15)

# Daftar mata pelajaran
mapel = [f"Mata Pelajaran {i}" for i in range(1, 11)]
entry_nilai = []

# Input nilai
for nama in mapel:
    frame_row = tk.Frame(main_frame, bg=warna_bg)
    frame_row.pack(pady=4)

    lbl = ttk.Label(frame_row, text=f"Nilai {nama}:")
    lbl.pack(side="left", padx=10)

    ent = ttk.Entry(frame_row, width=12)
    ent.pack(side="left", padx=10)
    entry_nilai.append(ent)

# Fungsi hover tombol
def on_enter(e):
    e.widget.configure(bg=warna_tombol_hover)

def on_leave(e):
    e.widget.configure(bg=warna_tombol)

# Tombol Hasil Prediksi
btn_prediksi = tk.Button(main_frame,
                         text="Hasil Prediksi",
                         command=hasil_prediksi,
                         font=("Segoe UI", 10, "bold"),
                         bg=warna_tombol,
                         fg="black",
                         relief="flat",
                         activeforeground="black")
btn_prediksi.pack(pady=20)

btn_prediksi.bind("<Enter>", on_enter)
btn_prediksi.bind("<Leave>", on_leave)

root.mainloop()