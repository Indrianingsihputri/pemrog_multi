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
# 2. Fungsi Prediksi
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
# 3. Load Data ke Tabel
# ===========================
def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cur.execute("SELECT * FROM nilai_siswa")
    for row in cur.fetchall():
        tree.insert("", tk.END, values=row)

    update_statistik()

# ===========================
# 4. Submit Data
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

    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

# ===========================
# 5. Pilih Data dari Table
# ===========================
def pilih_data(event):
    selected = tree.focus()
    if selected == "":
        return

    data = tree.item(selected, "values")
    
    entry_id.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

    entry_id.insert(0, data[0])
    entry_nama.insert(0, data[1])
    entry_bio.insert(0, data[2])
    entry_fis.insert(0, data[3])
    entry_ing.insert(0, data[4])

# ===========================
# 6. Update Data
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

# ===========================
# 7. Delete Data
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

# ===========================
# 8. Statistik Fakultas
# ===========================
def update_statistik():
    cur.execute("SELECT prediksi_fakultas, COUNT(*) FROM nilai_siswa GROUP BY prediksi_fakultas")
    hasil = cur.fetchall()

    stat_text = "Statistik Pilihan Fakultas:\n"
    for row in hasil:
        stat_text += f"{row[0]}: {row[1]} siswa\n"

    label_statistik.config(text=stat_text)

# ===========================
# GUI TKINTER
# ===========================
root = tk.Tk()
root.title("Aplikasi Prediksi Fakultas")
root.geometry("850x550")

# Frame Input
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="ID (Auto)").grid(row=0, column=0)
entry_id = tk.Entry(frame_input)
entry_id.grid(row=0, column=1)

tk.Label(frame_input, text="Nama Siswa").grid(row=1, column=0)
entry_nama = tk.Entry(frame_input)
entry_nama.grid(row=1, column=1)

tk.Label(frame_input, text="Nilai Biologi").grid(row=2, column=0)
entry_bio = tk.Entry(frame_input)
entry_bio.grid(row=2, column=1)

tk.Label(frame_input, text="Nilai Fisika").grid(row=3, column=0)
entry_fis = tk.Entry(frame_input)
entry_fis.grid(row=3, column=1)

tk.Label(frame_input, text="Nilai Inggris").grid(row=4, column=0)
entry_ing = tk.Entry(frame_input)
entry_ing.grid(row=4, column=1)

# Tombol
tk.Button(frame_input, text="Submit", bg="lightgreen", command=submit_data).grid(row=5, column=0, pady=10)
tk.Button(frame_input, text="Update", bg="lightblue", command=update_data).grid(row=5, column=1)
tk.Button(frame_input, text="Delete", bg="salmon", command=delete_data).grid(row=5, column=2)

# Tabel Treeview
columns = ("ID", "Nama", "Biologi", "Fisika", "Inggris", "Prediksi")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=120)

tree.pack(pady=10)

tree.bind("<ButtonRelease-1>", pilih_data)

# Label Statistik
label_statistik = tk.Label(root, text="Statistik Pilihan Fakultas:", font=("Arial", 12), justify="left")
label_statistik.pack(pady=10)

# Load data awal
load_data()

root.mainloop()
