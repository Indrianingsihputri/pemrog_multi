import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ===========================
# 1. Koneksi & Buat Tabel
# ===========================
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

# ===========================
# Fungsi Prediksi Fakultas
# ===========================
def prediksi_fakultas(bio, fis, ing):
    highest = max(bio, fis, ing)
    if highest == bio:
        return "Kedokteran"
    elif highest == fis:
        return "Teknik"
    else:
        return "Bahasa"

# ===========================
# Load Data ke Treeview
# ===========================
def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cur.execute("SELECT * FROM nilai_siswa")
    for row in cur.fetchall():
        tree.insert("", tk.END, values=row)

    update_statistik()

# ===========================
# Submit Data
# ===========================
def submit_data():
    nama = entry_nama.get()
    bio = entry_bio.get()
    fis = entry_fis.get()
    ing = entry_ing.get()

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

    hasil = prediksi_fakultas(bio, fis, ing)

    cur.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, hasil))
    conn.commit()

    messagebox.showinfo("Sukses", f"Data berhasil disimpan!\nPrediksi: {hasil}")

    load_data()
    clear_input()

# ===========================
# Pilih Data dari Tabel
# ===========================
def pilih_data(event):
    selected = tree.focus()
    if selected == "":
        return

    data = tree.item(selected, "values")

    clear_input()

    entry_id.insert(0, data[0])
    entry_nama.insert(0, data[1])
    entry_bio.insert(0, data[2])
    entry_fis.insert(0, data[3])
    entry_ing.insert(0, data[4])

# ===========================
# Update Data
# ===========================
def update_data():
    id_val = entry_id.get()
    if id_val == "":
        messagebox.showwarning("Peringatan", "Pilih data dari tabel untuk di-update!")
        return

    nama = entry_nama.get()
    bio = int(entry_bio.get())
    fis = int(entry_fis.get())
    ing = int(entry_ing.get())
    hasil = prediksi_fakultas(bio, fis, ing)

    cur.execute("""
        UPDATE nilai_siswa
        SET nama_siswa=?, biologi=?, fisika=?, inggris=?, prediksi_fakultas=?
        WHERE id=?
    """, (nama, bio, fis, ing, hasil, id_val))
    conn.commit()

    messagebox.showinfo("Sukses", "Data berhasil di-update!")
    load_data()
    clear_input()

# ===========================
# Delete Data
# ===========================
def delete_data():
    id_val = entry_id.get()
    if id_val == "":
        messagebox.showwarning("Peringatan", "Pilih data dari tabel untuk dihapus!")
        return

    cur.execute("DELETE FROM nilai_siswa WHERE id=?", (id_val,))
    conn.commit()

    messagebox.showinfo("Sukses", "Data berhasil dihapus!")
    load_data()
    clear_input()

# ===========================
# Statistik Fakultas
# ===========================
def update_statistik():
    cur.execute("SELECT prediksi_fakultas, COUNT(*) FROM nilai_siswa GROUP BY prediksi_fakultas")
    hasil = cur.fetchall()

    stat_text = "Statistik Pilihan Fakultas:\n"
    for row in hasil:
        stat_text += f"• {row[0]} : {row[1]} siswa\n"

    label_statistik.config(text=stat_text)

# Clear input
def clear_input():
    entry_id.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

# ===========================
# GUI BABY BLUE (Rapi & Modern)
# ===========================
root = tk.Tk()
root.title("Aplikasi Prediksi Fakultas - Baby Blue")
root.geometry("900x650")
root.configure(bg="#A7C7E7")

# HEADER
tk.Label(
    root, 
    text="Aplikasi Prediksi Fakultas Siswa", 
    bg="#A7C7E7", 
    fg="#0A2A43",
    font=("Arial", 22, "bold")
).pack(pady=20)

# FRAME INPUT (Card)
frame_input = tk.Frame(root, bg="#D4E7F7", bd=2, relief=tk.GROOVE)
frame_input.pack(pady=10, padx=20, fill=tk.X)

# Grid Input
labels = ["ID (Auto)", "Nama Siswa", "Nilai Biologi", "Nilai Fisika", "Nilai Inggris"]
entries = []

entry_id = tk.Entry(frame_input, width=30, bg="#F0F7FF")
entry_nama = tk.Entry(frame_input, width=30, bg="#F0F7FF")
entry_bio = tk.Entry(frame_input, width=30, bg="#F0F7FF")
entry_fis = tk.Entry(frame_input, width=30, bg="#F0F7FF")
entry_ing = tk.Entry(frame_input, width=30, bg="#F0F7FF")

entry_widgets = [entry_id, entry_nama, entry_bio, entry_fis, entry_ing]

for i, label in enumerate(labels):
    tk.Label(frame_input, text=label, bg="#D4E7F7", fg="#0A2A43", font=("Arial", 12, "bold")).grid(row=i, column=0, padx=10, pady=8, sticky="w")
    entry_widgets[i].grid(row=i, column=1, padx=10, pady=8)

# Tombol (lebih rapi & sejajar)
frame_btn = tk.Frame(frame_input, bg="#D4E7F7")
frame_btn.grid(row=5, column=0, columnspan=2, pady=15)

btn_submit = tk.Button(frame_btn, text="Submit", width=12, bg="#86B6F6", fg="black", font=("Arial", 11, "bold"), command=submit_data)
btn_update = tk.Button(frame_btn, text="Update", width=12, bg="#6CA6D9", fg="white", font=("Arial", 11, "bold"), command=update_data)
btn_delete = tk.Button(frame_btn, text="Delete", width=12, bg="#4F83CC", fg="white", font=("Arial", 11, "bold"), command=delete_data)

btn_submit.grid(row=0, column=0, padx=10)
btn_update.grid(row=0, column=1, padx=10)
btn_delete.grid(row=0, column=2, padx=10)

# ===========================
# TABLE (Tampil lebih rapi)
# ===========================
style = ttk.Style()
style.configure("Treeview.Heading", font=("Arial", 11, "bold"), background="#A7C7E7")
style.configure("Treeview", rowheight=28, font=("Arial", 10))

columns = ("ID", "Nama", "Biologi", "Fisika", "Inggris", "Prediksi")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
tree.pack(pady=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=130)

tree.bind("<ButtonRelease-1>", pilih_data)

# Statistik
label_statistik = tk.Label(root, text="Statistik Pilihan Fakultas:", bg="#A7C7E7", fg="#0A2A43", font=("Arial", 14), justify="left")
label_statistik.pack(pady=10)

# Load Data Awal
load_data()

root.mainloop()
