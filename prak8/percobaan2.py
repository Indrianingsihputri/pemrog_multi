import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# ----------------------------------------------------
# DATABASE SETUP
# ----------------------------------------------------
conn = sqlite3.connect("nilai_siswa.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT,
    biologi INTEGER,
    fisika INTEGER,
    inggris INTEGER,
    prediksi TEXT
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

def insert_data():
    nama = entry_nama.get()
    bio = int(entry_biologi.get())
    fis = int(entry_fisika.get())
    ing = int(entry_inggris.get())

    prediksi = prediksi_fakultas(bio, fis, ing)

    cursor.execute("INSERT INTO siswa (nama, biologi, fisika, inggris, prediksi) VALUES (?,?,?,?,?)",
                   (nama, bio, fis, ing, prediksi))
    conn.commit()

    messagebox.showinfo("Sukses", "Data berhasil disimpan!")
    read_data()
    update_statistik()

# READ / TAMPILKAN DATA
def read_data():
    # Hapus isi tabel
    for row in table.get_children():
        table.delete(row)

    cursor.execute("SELECT * FROM siswa")
    rows = cursor.fetchall()

    for r in rows:
        table.insert("", tk.END, values=r)

# DELETE DATA
def delete_data():
    selected = table.focus()
    if not selected:
        return

    values = table.item(selected, "values")
    siswa_id = values[0]

    cursor.execute("DELETE FROM siswa WHERE id=?", (siswa_id,))
    conn.commit()

    read_data()
    update_statistik()

# ----------------------------------------------------
# UPDATE DATA
# ----------------------------------------------------
def update_data():
    selected = table.focus()
    if not selected:
        return

    values = table.item(selected, "values")
    siswa_id = values[0]

    nama = entry_nama.get()
    bio = int(entry_biologi.get())
    fis = int(entry_fisika.get())
    ing = int(entry_inggris.get())

    prediksi = prediksi_fakultas(bio, fis, ing)

    cursor.execute("""
        UPDATE siswa 
        SET nama=?, biologi=?, fisika=?, inggris=?, prediksi=? 
        WHERE id=?
    """, (nama, bio, fis, ing, prediksi, siswa_id))
    conn.commit()

    messagebox.showinfo("Sukses", "Data berhasil diupdate!")
    read_data()
    update_statistik()

# ----------------------------------------------------
# STATISTIK FAKULTAS
# ----------------------------------------------------
def update_statistik():
    cursor.execute("SELECT prediksi, COUNT(*) FROM siswa GROUP BY prediksi")
    rows = cursor.fetchall()

    label_stats.config(text="")

    text = "Hasil Prediksi:\n\n"
    for fakultas, total in rows:
        text += f"{fakultas}: {total} siswa\n"

    label_stats.config(text=text)

# ----------------------------------------------------
# GUI SETUP
# ----------------------------------------------------
root = tk.Tk()
root.title("Sistem Prediksi Fakultas")
root.geometry("900x650")
root.configure(bg="#ADD8E6")  # BABY BLUE

title = tk.Label(root, text="Sistem Prediksi Fakultas",
                 font=("Arial", 18, "bold"), bg="#ADD8E6")
title.pack(pady=10)

# FRAME INPUT
frame_input = tk.Frame(root, bg="#ADD8E6")
frame_input.pack(pady=10)

tk.Label(frame_input, text="Nama:", bg="#ADD8E6").grid(row=0, column=0, sticky="w")
tk.Label(frame_input, text="Biologi:", bg="#ADD8E6").grid(row=1, column=0, sticky="w")
tk.Label(frame_input, text="Fisika:", bg="#ADD8E6").grid(row=2, column=0, sticky="w")
tk.Label(frame_input, text="Inggris:", bg="#ADD8E6").grid(row=3, column=0, sticky="w")

entry_nama = tk.Entry(frame_input, width=30)
entry_biologi = tk.Entry(frame_input, width=30)
entry_fisika = tk.Entry(frame_input, width=30)
entry_inggris = tk.Entry(frame_input, width=30)

entry_nama.grid(row=0, column=1, padx=10, pady=5)
entry_biologi.grid(row=1, column=1, padx=10, pady=5)
entry_fisika.grid(row=2, column=1, padx=10, pady=5)
entry_inggris.grid(row=3, column=1, padx=10, pady=5)

# BUTTON FRAME
frame_buttons = tk.Frame(root, bg="#ADD8E6")
frame_buttons.pack(pady=10)

btn_insert = tk.Button(frame_buttons, text="Insert", bg="#87CEFA", width=12, command=insert_data)
btn_read = tk.Button(frame_buttons, text="Read", bg="#87CEFA", width=12, command=read_data)
btn_update = tk.Button(frame_buttons, text="Update", bg="#87CEFA", width=12, command=update_data)
btn_delete = tk.Button(frame_buttons, text="Delete", bg="#87CEFA", width=12, command=delete_data)

btn_insert.grid(row=0, column=0, padx=10)
btn_read.grid(row=0, column=1, padx=10)
btn_update.grid(row=0, column=2, padx=10)
btn_delete.grid(row=0, column=3, padx=10)

# TABLE
columns = ("id", "nama", "biologi", "fisika", "inggris", "prediksi")
table = ttk.Treeview(root, columns=columns, show="headings", height=15)

for col in columns:
    table.heading(col, text=col.capitalize())
    table.column(col, width=120)

table.pack(pady=10)

# STATISTIK LABEL
label_stats = tk.Label(root, text="", font=("Arial", 12), bg="#ADD8E6", justify="left")
label_stats.pack(pady=10)

read_data()
update_statistik()

root.mainloop()
