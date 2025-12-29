import tkinter as tk
from tkinter import messagebox
import sqlite3

# -----------------------
# 1. Koneksi & Buat Tabel
# -----------------------
conn = sqlite3.connect("nilai_siswa.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS nilai_siswa(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_siswa TEXT,
    biologi INTEGER,
    fisika INTEGER,
    inggris INTEGER,
    prediksi_fakultas TEXT
)
""")
conn.commit()

# -----------------------
# 2. Fungsi Prediksi
# -----------------------
def prediksi_fakultas(bio, fis, eng):
    nilai = {"Kedokteran": bio, "Teknik": fis, "Bahasa": eng}
    return max(nilai, key=nilai.get)

# -----------------------
# 3. Fungsi Simpan Data
# -----------------------
def submit_data():
    nama = entry_nama.get()
    bio = entry_bio.get()
    fis = entry_fis.get()
    ing = entry_ing.get()

    # Validasi input
    if not nama or not bio or not fis or not ing:
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return

    try:
        bio = int(bio)
        fis = int(fis)
        ing = int(ing)
    except:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return

    # Hitung prediksi
    hasil = prediksi_fakultas(bio, fis, ing)

    # Simpan ke database
    cur.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, hasil))
    conn.commit()

    messagebox.showinfo("Berhasil", f"Data berhasil disimpan!\nPrediksi Fakultas: {hasil}")

    # Kosongkan input
    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

# -----------------------
# 4. TKinter UI
# -----------------------
root = tk.Tk()
root.title("Prediksi Fakultas Berdasarkan Nilai")
root.geometry("350x300")

# Label & Entry
tk.Label(root, text="Nama Siswa").pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

tk.Label(root, text="Nilai Biologi").pack()
entry_bio = tk.Entry(root)
entry_bio.pack()

tk.Label(root, text="Nilai Fisika").pack()
entry_fis = tk.Entry(root)
entry_fis.pack()

tk.Label(root, text="Nilai Inggris").pack()
entry_ing = tk.Entry(root)
entry_ing.pack()

# Tombol Submit
btn_submit = tk.Button(root, text="Submit Nilai", command=submit_data)
btn_submit.pack(pady=10)

root.mainloop()

# Tutup koneksi database saat aplikasi ditutup
conn.close()
