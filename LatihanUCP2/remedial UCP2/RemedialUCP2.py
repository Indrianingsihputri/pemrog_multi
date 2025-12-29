# Nama   : Indrianingsih Putri
# NIM    : 20240140125

#Buatlah Aplikasi GUI Python untuk management data menggunakan SQLite
#sesuai data yang diberikan waktu UCP !

#sebuah laboratorium komputer umy ingin menata ulang inventoris perangkat 
#kerasnya. saat ini pencatatan masih menggunakan kartu manual sehingga 
#sulit mengetahui perangkat aapa saja yang sering dipinjam atau perangkat 
#mana yang rusak. laboratorium ingin aplikasi untuk mencatat nama perangkat,
#merk, tahun pembelian, dan katagori. merekaa ingin mencari perangkat berdasarkan
#katagori, merk, atau tahun pembelian tertentu. selain itu, meraka ingin
# fitur untuk menandai perangkaat yang sedang dipinjam oleh mahasiswa/staff. sebagai 
#pengembang kamu bertugas membuat aplikasi yang membantu pengelola laboratorium 
#mengelola inventari perangkat agar lebih rapih dan mudah dilacak.

# mencatat nama perangkat, merk, tahun pembelian, dan katagori.
# mencari merk, tahun pembelian, dan katagori.
# fitur untuk menandai perangkaat yang sedang dipinjam oleh mahasiswa/staff.

import tkinter as tk
from tkinter import messagebox
import sqlite3

def buat_koneksi():
    return sqlite3.connect("LaboratoriumKomputer.db")

def buat_tabel():
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS buku (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            perangkat TEXT NOT NULL,
            merk TEXT NOT NULL,
            tahun INTEGER NOT NULL,
            kategori TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

buat_tabel()

def tambah_perangkat():
    perangkat = entry_perangkat.get()
    merk = entry_merk.get()
    tahun = entry_tahun.get()
    kategori = entry_kategori.get()
    status = status_var.get()

    if not perangkat or not merk or not tahun or not kategori:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO perangkat (perangkat, merk, tahun, kategori, status)
        VALUES (?, ?, ?, ?, ?)
    """, (perangkat, merk, tahun, kategori, status))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data Perangkat berhasil ditambahkan!")
    bersihkan_form()
    tampilkan_perangkat()

def tampilkan_perangkat() -> None:
    listbox.delete(0, tk.END)

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM buku")
    data = cursor.fetchall()
    conn.close()

    for item in data:

        listbox.insert(tk.END, f"{item[0]} - {item[1]} - {item[2]} - {item[3]} - {item[4]} - {item[5]}")

def delete_perangkat():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Pilih data yang akan dihapus!")
        return

    data = listbox.get(selected[0])
    id_perangkat = data.split(" - ")[0]

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Perangkat WHERE id = ?", (id_perangkat,))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data Perangkat berhasil dihapus!")
    tampilkan_perangkat()

def update_perangkat():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Pilih data yang akan diupdate!")
        return

    data = listbox.get(selected[0])
    id_perangkat = data.split(" - ")[0]

    perangkat = entry_perangkat.get()
    merk = entry_merk.get()
    tahun = entry_tahun.get()
    kategori = entry_kategori.get()
    status = status_var.get()

    if not perangkat or not merk or not tahun or not kategori:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE perangkat
        SET perangkat=?, merk=?, tahun=?, kategori=?, status=?
        WHERE id=?
    """, (perangkat, merk, tahun, kategori, status, id_perangkat))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data perangkat berhasil diperbarui!")
    tampilkan_perangkat()

def pilih_perangkat(event):
    selected = listbox.curselection()
    if not selected:
        return

    data = listbox.get(selected[0]).split(" - ")

    entry_perangkat.delete(0, tk.END)
    entry_perangkat.insert(0, data[1])

    entry_merk.delete(0, tk.END)
    entry_merk.insert(0, data[2])

    entry_tahun.delete(0, tk.END)
    entry_tahun.insert(0, data[3])

    entry_kategori.delete(0, tk.END)
    entry_kategori.insert(0, data[4])

    status_var.set(data[5])

def cari_perangkat():
    keyword = entry_cari.get()
    pilihan = cari_var.get()

    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT * FROM perangkat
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
    entry_perangkat.delete(0, tk.END)
    entry_merk.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_kategori.delete(0, tk.END)
    status_var.set("Tersedia")


root = tk.Tk()
root.title("Manajemen Inventaris Laboratorium Komputer UMY")
root.geometry("750x600")

frame_form = tk.Frame(root)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Nama Perangkat").grid(row=0, column=0)
entry_perangkat = tk.Entry(frame_form, width=30)
entry_perangkat.grid(row=0, column=1)

tk.Label(frame_form, text="Merk").grid(row=1, column=0)
entry_merk = tk.Entry(frame_form, width=30)
entry_merk.grid(row=1, column=1)

tk.Label(frame_form, text="Tahun Pembelian").grid(row=2, column=0)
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

tk.Button(frame_btn, text="Tambah", command=tambah_perangkat).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Update", command=update_perangkat).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="delete", command=delete_perangkat).grid(row=0, column=2, padx=5)

frame_cari = tk.Frame(root)
frame_cari.pack(pady=10)
 
cari_var = tk.StringVar(value="kategori")
tk.OptionMenu(frame_cari, cari_var, "kategori", "merk", "tahun").grid(row=0, column=0)
entry_cari = tk.Entry(frame_cari, width=25)
entry_cari.grid(row=0, column=1)
tk.Button(frame_cari, text="Cari", command=cari_perangkat).grid(row=0, column=2)

listbox = tk.Listbox(root, height=12)
listbox.pack(fill="both", expand=True, padx=10, pady=10)
listbox.bind("<<ListboxSelect>>", pilih_perangkat)

tampilkan_perangkat()
root.mainloop()
