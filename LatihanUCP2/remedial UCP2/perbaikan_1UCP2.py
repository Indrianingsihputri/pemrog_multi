#soal: toko "17 merdeka" memiliki ratusan jenis barang seperti pensil, 
# pulpen, kertas, map file, tinta printer, dan lainnya. selama ini pemilik 
# toko mencatat stok barang dibuku dan sering lupa memperbarui jumlahnya. 
# akibatnya, beberapa barang habis tanpa disadari dan pelanggan kecewa. 
# pemilik meminta dibuatkan aplikasi untuk mencatat nama barang, katagori, 
# jumlah stok, dan harga satuan. ia ingin aplikasi dapat mencari barang 
# berdasarkan katagori tertentu dan memperingatkan jika stok mulai menipis. 
# tugas kamu adalah membuat aplikasi yang membantu pemilik toko mengelola 
# inventaris dengan lebih akurat dan cepat.

#Buatlah Aplikasi GUI Python untuk management data menggunakan SQLite
#sesuai data yang diberikan waktu UCP !

#Mencatat nama barang
#Mencatat kategori
#Mencatat jumlah stok
#Mencatat harga satuan
#Pencarian berdasarkan kategori
#Peringatan stok menipis
import tkinter as tk
from tkinter import messagebox
import sqlite3

# ================= DATABASE =================
def koneksi():
    return sqlite3.connect("inventaris.db")

def buat_tabel():
    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            kategori TEXT NOT NULL,
            stok INTEGER NOT NULL,
            harga INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

buat_tabel()

# ================= FUNGSI =================
def tambah_barang():
    nama = entry_nama.get()
    kategori = entry_kategori.get()
    stok = entry_stok.get()
    harga = entry_harga.get()

    if not nama or not kategori or not stok or not harga:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO barang (nama, kategori, stok, harga)
        VALUES (?, ?, ?, ?)
    """, (nama, kategori, stok, harga))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Barang berhasil ditambahkan!")
    bersihkan_form()
    tampilkan_data()

def tampilkan_data():
    listbox.delete(0, tk.END)
    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM barang")
    data = cursor.fetchall()
    conn.close()

    for d in data:
        status = "⚠ STOK MENIPIS" if d[3] <= 5 else "OK"
        listbox.insert(
            tk.END,
            f"{d[0]} - {d[1]} - {d[2]} - Stok: {d[3]} - Rp {d[4]} ({status})"
        )

def hapus_barang():
    pilih = listbox.curselection()
    if not pilih:
        messagebox.showerror("Error", "Pilih data barang!")
        return

    data = listbox.get(pilih[0])
    id_barang = data.split(" - ")[0]

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM barang WHERE id=?", (id_barang,))
    conn.commit()
    conn.close()

    tampilkan_data()

def update_barang():
    pilih = listbox.curselection()
    if not pilih:
        messagebox.showerror("Error", "Pilih data barang!")
        return

    data = listbox.get(pilih[0])
    id_barang = data.split(" - ")[0]

    nama = entry_nama.get()
    kategori = entry_kategori.get()
    stok = entry_stok.get()
    harga = entry_harga.get()

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE barang
        SET nama=?, kategori=?, stok=?, harga=?
        WHERE id=?
    """, (nama, kategori, stok, harga, id_barang))
    conn.commit()
    conn.close()

    tampilkan_data()

def pilih_data(event):
    pilih = listbox.curselection()
    if not pilih:
        return

    data = listbox.get(pilih[0]).split(" - ")

    entry_nama.delete(0, tk.END)
    entry_nama.insert(0, data[1])

    entry_kategori.delete(0, tk.END)
    entry_kategori.insert(0, data[2])

    entry_stok.delete(0, tk.END)
    entry_stok.insert(0, data[3].replace("Stok: ", ""))

    entry_harga.delete(0, tk.END)
    entry_harga.insert(0, data[4].replace("Rp ", ""))

def cari_kategori():
    kategori = entry_cari.get()

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM barang WHERE kategori LIKE ?
    """, (f"%{kategori}%",))
    data = cursor.fetchall()
    conn.close()

    listbox.delete(0, tk.END)
    for d in data:
        listbox.insert(
            tk.END,
            f"{d[0]} - {d[1]} - {d[2]} - Stok: {d[3]} - Rp {d[4]}"
        )

def bersihkan_form():
    entry_nama.delete(0, tk.END)
    entry_kategori.delete(0, tk.END)
    entry_stok.delete(0, tk.END)
    entry_harga.delete(0, tk.END)

# ================= GUI =================
root = tk.Tk()
root.title("Inventaris Toko 17 Merdeka")
root.geometry("800x600")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Nama Barang").grid(row=0, column=0)
entry_nama = tk.Entry(frame, width=30)
entry_nama.grid(row=0, column=1)

tk.Label(frame, text="Kategori").grid(row=1, column=0)
entry_kategori = tk.Entry(frame, width=30)
entry_kategori.grid(row=1, column=1)

tk.Label(frame, text="Jumlah Stok").grid(row=2, column=0)
entry_stok = tk.Entry(frame, width=30)
entry_stok.grid(row=2, column=1)

tk.Label(frame, text="Harga Satuan").grid(row=3, column=0)
entry_harga = tk.Entry(frame, width=30)
entry_harga.grid(row=3, column=1)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Tambah", command=tambah_barang).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Update", command=update_barang).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="Hapus", command=hapus_barang).grid(row=0, column=2, padx=5)
tk.Button(frame_btn, text="Tampilkan Semua", command=tampilkan_data).grid(row=0, column=3, padx=5)

frame_cari = tk.Frame(root)
frame_cari.pack(pady=10)

tk.Label(frame_cari, text="Cari Kategori").grid(row=0, column=0)
entry_cari = tk.Entry(frame_cari, width=25)
entry_cari.grid(row=0, column=1)
tk.Button(frame_cari, text="Cari", command=cari_kategori).grid(row=0, column=2)

listbox = tk.Listbox(root, height=15)
listbox.pack(fill="both", expand=True, padx=10, pady=10)
listbox.bind("<<ListboxSelect>>", pilih_data)

tampilkan_data()
root.mainloop()
