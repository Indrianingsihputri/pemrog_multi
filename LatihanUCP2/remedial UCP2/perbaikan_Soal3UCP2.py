#Buatlah Aplikasi GUI Python untuk management data menggunakan SQLite
#sesuai data yang diberikan waktu UCP !

#sebuah perpustakaan umy ingin menanta ulang katalog bukunya. 
#saat ini, percatatan masih menggunakan kartu manual sehingga sulit mengetahui buku apa yang sering dipinjam
#atau buku yang mana hilang. perputakaan ingin aplikasi untuk mencatat judul buku, pengarang, tahun terbit, 
#dan katagori. mereka ingin mencari buku berdasarkan katagori, pengarang, atau tahun terbit tertentu.
#selain itu, mereka ingin fitur untuk menandai buku yang sedang dipinjam oleh anggota. 
#sebagai pengembang, kamu bertugas membuat aplikasi yang membantu pustakawan mengelola 
#koleksi buku agar lebih rapih dan mudah dilacak.

#data: 
# mencatat: judul buku, pengarang, tahun terbit, dan katagori.
# mencari buku berdasarkan katagori, pengarang, atau tahun terbit tertentu.
#fitur: menandai buku yang sedang dipinjam oleh anggota.

import tkinter as tk
from tkinter import messagebox
import sqlite3

# ================== DATABASE ==================
def buat_koneksi():
    return sqlite3.connect("perpustakaan.db")

def buat_tabel():
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS buku (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            pengarang TEXT NOT NULL,
            tahun INTEGER NOT NULL,
            kategori TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

buat_tabel()

# ================== CRUD FUNCTION ==================
def tambah_buku():
    judul = entry_judul.get()
    pengarang = entry_pengarang.get()
    tahun = entry_tahun.get()
    kategori = entry_kategori.get()
    status = status_var.get()

    if not judul or not pengarang or not tahun or not kategori:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO buku (judul, pengarang, tahun, kategori, status)
        VALUES (?, ?, ?, ?, ?)
    """, (judul, pengarang, tahun, kategori, status))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data buku berhasil ditambahkan!")
    bersihkan_form()
    tampilkan_buku()

def tampilkan_buku():
    listbox.delete(0, tk.END)
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM buku")
    data = cursor.fetchall()
    conn.close()

    for item in data:
        listbox.insert(
            tk.END,
            f"{item[0]} - {item[1]} - {item[2]} - {item[3]} - {item[4]} - {item[5]}"
        )

def delete_buku():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Pilih data yang akan dihapus!")
        return

    data = listbox.get(selected[0])
    id_buku = data.split(" - ")[0]

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM buku WHERE id = ?", (id_buku,))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data buku berhasil dihapus!")
    tampilkan_buku()

def update_buku():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Pilih data yang akan diupdate!")
        return

    data = listbox.get(selected[0])
    id_buku = data.split(" - ")[0]

    judul = entry_judul.get()
    pengarang = entry_pengarang.get()
    tahun = entry_tahun.get()
    kategori = entry_kategori.get()
    status = status_var.get()

    if not judul or not pengarang or not tahun or not kategori:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE buku
        SET judul=?, pengarang=?, tahun=?, kategori=?, status=?
        WHERE id=?
    """, (judul, pengarang, tahun, kategori, status, id_buku))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data buku berhasil diperbarui!")
    tampilkan_buku()

def pilih_buku(event):
    selected = listbox.curselection()
    if not selected:
        return

    data = listbox.get(selected[0]).split(" - ")

    entry_judul.delete(0, tk.END)
    entry_judul.insert(0, data[1])

    entry_pengarang.delete(0, tk.END)
    entry_pengarang.insert(0, data[2])

    entry_tahun.delete(0, tk.END)
    entry_tahun.insert(0, data[3])

    entry_kategori.delete(0, tk.END)
    entry_kategori.insert(0, data[4])

    status_var.set(data[5])

def cari_buku():
    keyword = entry_cari.get()
    pilihan = cari_var.get()

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT * FROM buku
        WHERE {pilihan} LIKE ?
    """, (f"%{keyword}%",))
    hasil = cursor.fetchall()
    conn.close()

    listbox.delete(0, tk.END)
    for item in hasil:
        listbox.insert(
            tk.END,
            f"{item[0]} - {item[1]} - {item[2]} - {item[3]} - {item[4]} - {item[5]}"
        )

def bersihkan_form():
    entry_judul.delete(0, tk.END)
    entry_pengarang.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_kategori.delete(0, tk.END)
    status_var.set("Tersedia")

# ================== GUI ==================
root = tk.Tk()
root.title("Manajemen Katalog Perpustakaan UMY")
root.geometry("750x600")

frame_form = tk.Frame(root)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Judul Buku").grid(row=0, column=0)
entry_judul = tk.Entry(frame_form, width=30)
entry_judul.grid(row=0, column=1)

tk.Label(frame_form, text="Pengarang").grid(row=1, column=0)
entry_pengarang = tk.Entry(frame_form, width=30)
entry_pengarang.grid(row=1, column=1)

tk.Label(frame_form, text="Tahun Terbit").grid(row=2, column=0)
entry_tahun = tk.Entry(frame_form, width=30)
entry_tahun.grid(row=2, column=1)

tk.Label(frame_form, text="Kategori").grid(row=3, column=0)
entry_kategori = tk.Entry(frame_form, width=30)
entry_kategori.grid(row=3, column=1)

tk.Label(frame_form, text="Status").grid(row=4, column=0)
status_var = tk.StringVar(value="Tersedia")
tk.OptionMenu(frame_form, status_var, "Tersedia", "Dipinjam").grid(row=4, column=1, sticky="w")

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Tambah", command=tambah_buku).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Update", command=update_buku).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="delete", command=delete_buku).grid(row=0, column=2, padx=5)

frame_cari = tk.Frame(root)
frame_cari.pack(pady=10)

cari_var = tk.StringVar(value="kategori")
tk.OptionMenu(frame_cari, cari_var, "kategori", "pengarang", "tahun").grid(row=0, column=0)
entry_cari = tk.Entry(frame_cari, width=25)
entry_cari.grid(row=0, column=1)
tk.Button(frame_cari, text="Cari", command=cari_buku).grid(row=0, column=2)

listbox = tk.Listbox(root, height=12)
listbox.pack(fill="both", expand=True, padx=10, pady=10)
listbox.bind("<<ListboxSelect>>", pilih_buku)

tampilkan_buku()
root.mainloop()
