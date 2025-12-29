import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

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

def prediksi_fakultas(bio, fis, ing):
    highest = max(bio, fis, ing)
    if highest == bio:
        return "Kedokteran"
    elif highest == fis:
        return "Teknik"
    else:
        return "Bahasa"

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cur.execute("SELECT * FROM nilai_siswa")
    for row in cur.fetchall():
        tree.insert("", tk.END, values=row)

    update_statistik()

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

def delete_data():
    id_val = entry_id.get()
    if id_val == "":
        messagebox.showwarning("Peringatan", "Pilih data dari tabel untuk dihapus!")
        return

    cur.execute("DELETE FROM nilai_siswa WHERE id=?", (id_val,))
    conn.commit()

    messagebox.showinfo("Sukses", "Data berhasil dihapus!")
    load_data()

def update_statistik():
    cur.execute("SELECT prediksi_fakultas, COUNT(*) FROM nilai_siswa GROUP BY prediksi_fakultas")
    hasil = cur.fetchall()

    stat_text = "Prediksi:\n"
    for row in hasil:
        stat_text += f"{row[0]}: {row[1]} siswa\n"

    label_statistik.config(text=stat_text)

# GUI TKINTER BABY BLUE THEME
baby_blue = "#A7C7E7"
light_blue = "#D4E7F7"
white_blue = "#F0F7FF"
text_dark = "#0A2A43"

root = tk.Tk()
root.title("Aplikasi Prediksi Fakultas")
root.geometry("850x600")
root.configure(bg=baby_blue)

# Frame Input
frame_input = tk.Frame(root, bg=light_blue, bd=2, relief=tk.RIDGE)
frame_input.pack(pady=10)

# Label & Entry
tk.Label(frame_input, text="ID (Auto)", bg=light_blue, fg=text_dark).grid(row=0, column=0, padx=5, pady=3)
entry_id = tk.Entry(frame_input, bg=white_blue)
entry_id.grid(row=0, column=1, pady=3)

tk.Label(frame_input, text="Nama Siswa", bg=light_blue, fg=text_dark).grid(row=1, column=0, padx=5, pady=3)
entry_nama = tk.Entry(frame_input, bg=white_blue)
entry_nama.grid(row=1, column=1, pady=3)

tk.Label(frame_input, text="Nilai Biologi", bg=light_blue, fg=text_dark).grid(row=2, column=0, padx=5, pady=3)
entry_bio = tk.Entry(frame_input, bg=white_blue)
entry_bio.grid(row=2, column=1, pady=3)

tk.Label(frame_input, text="Nilai Fisika", bg=light_blue, fg=text_dark).grid(row=3, column=0, padx=5, pady=3)
entry_fis = tk.Entry(frame_input, bg=white_blue)
entry_fis.grid(row=3, column=1, pady=3)

tk.Label(frame_input, text="Nilai Inggris", bg=light_blue, fg=text_dark).grid(row=4, column=0, padx=5, pady=3)
entry_ing = tk.Entry(frame_input, bg=white_blue)
entry_ing.grid(row=4, column=1, pady=3)

# Tombol Submit, Update, Delete
btn_submit = tk.Button(frame_input, text="Submit", bg="#86B6F6", fg="black", command=submit_data)
btn_submit.grid(row=5, column=0, pady=10, padx=5)

btn_update = tk.Button(frame_input, text="Update", bg="#6CA6D9", fg="white", command=update_data)
btn_update.grid(row=5, column=1, pady=10, padx=5)

btn_delete = tk.Button(frame_input, text="Delete", bg="#4F83CC", fg="white", command=delete_data)
btn_delete.grid(row=5, column=2, pady=10, padx=5)

# Tabel Treeview
columns = ("ID", "Nama", "Biologi", "Fisika", "Inggris", "Prediksi")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
tree.pack(pady=10)

# Atur header & kolom
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=120)

tree.bind("<ButtonRelease-1>", pilih_data)

# Label Statistik
label_statistik = tk.Label(root, text="Prediksi:", font=("Arial", 12), bg=baby_blue, fg=text_dark, justify="left")
label_statistik.pack(pady=10)

# Load Data Awal
load_data()

root.mainloop()
