#soal: sebuah studio foto disalah satu daerah yogyakarta memiliki 
# layanan penyewaan kamera dan lensa. banyak pelanggan,
# tetapi pencatatan sewa masih menggunakan whatsapp dan catatan kertas. 
# akibatnya, sering terjadi tumpang tindih jadwal, 
# kamera dianggap tersedia padahal sedang dipinjam orang lain. 
# studio ingin aplikasi untuk mencatat nama penyewa, 
# jenis kamera/lensa yang disewa,tanggal sewa, dan tanggal kembali. 
# mereka juga ingin melihat siapa penyewa yang terlambat mengembalikan 
# barang dan daftar barang yang sedang disewa. kamu diminta mebuat aplikasi 
# agar studio bisa mengelola data sewa dengan baik. 

# Mencatat nama penyewa
# Mencatat jenis kamera / lensa
#Mencatat tanggal sewa & tanggal kembali
#Menampilkan barang yang sedang disewa
#Menampilkan penyewa yang terlambat mengembalikan
#CRUD lengkap (Tambah, Update, Hapus)
#Cocok untuk tugas GUI Programming + Database

import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime

# ================= DATABASE =================
def koneksi():
    return sqlite3.connect("sewa_studio.db")

def buat_tabel():
    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sewa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            barang TEXT NOT NULL,
            tgl_sewa TEXT NOT NULL,
            tgl_kembali TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

buat_tabel()

# ================= FUNGSI =================
def tambah_data():
    nama = entry_nama.get()
    barang = entry_barang.get()
    tgl_sewa = entry_sewa.get()
    tgl_kembali = entry_kembali.get()
    status = "Disewa"

    if not nama or not barang or not tgl_sewa or not tgl_kembali:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO sewa (nama, barang, tgl_sewa, tgl_kembali, status)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, barang, tgl_sewa, tgl_kembali, status))
    conn.commit()
    conn.close()

    messagebox.showinfo("Sukses", "Data sewa berhasil ditambahkan!")
    bersihkan()
    tampilkan_data()

def tampilkan_data():
    listbox.delete(0, tk.END)
    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sewa")
    data = cursor.fetchall()
    conn.close()

    for d in data:
        listbox.insert(
            tk.END,
            f"{d[0]} - {d[1]} - {d[2]} - {d[3]} s/d {d[4]} - {d[5]}"
        )

def hapus_data():
    pilih = listbox.curselection()
    if not pilih:
        messagebox.showerror("Error", "Pilih data!")
        return

    data = listbox.get(pilih[0])
    id_data = data.split(" - ")[0]

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sewa WHERE id=?", (id_data,))
    conn.commit()
    conn.close()

    tampilkan_data()

def update_status():
    pilih = listbox.curselection()
    if not pilih:
        messagebox.showerror("Error", "Pilih data!")
        return

    data = listbox.get(pilih[0])
    id_data = data.split(" - ")[0]

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE sewa SET status='Dikembalikan'
        WHERE id=?
    """, (id_data,))
    conn.commit()
    conn.close()

    tampilkan_data()

def tampilkan_terlambat():
    listbox.delete(0, tk.END)
    hari_ini = datetime.now().strftime("%Y-%m-%d")

    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM sewa
        WHERE tgl_kembali < ? AND status='Disewa'
    """, (hari_ini,))
    data = cursor.fetchall()
    conn.close()

    for d in data:
        listbox.insert(
            tk.END,
            f"{d[0]} - {d[1]} - {d[2]} - TERLAMBAT"
        )

def tampilkan_disewa():
    listbox.delete(0, tk.END)
    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM sewa WHERE status='Disewa'
    """)
    data = cursor.fetchall()
    conn.close()

    for d in data:
        listbox.insert(
            tk.END,
            f"{d[0]} - {d[1]} - {d[2]} - s/d {d[4]}"
        )

def bersihkan():
    entry_nama.delete(0, tk.END)
    entry_barang.delete(0, tk.END)
    entry_sewa.delete(0, tk.END)
    entry_kembali.delete(0, tk.END)

# ================= GUI =================
root = tk.Tk()
root.title("Manajemen Penyewaan Kamera & Lensa")
root.geometry("750x550")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Nama Penyewa").grid(row=0, column=0)
entry_nama = tk.Entry(frame, width=30)
entry_nama.grid(row=0, column=1)

tk.Label(frame, text="Jenis Kamera / Lensa").grid(row=1, column=0)
entry_barang = tk.Entry(frame, width=30)
entry_barang.grid(row=1, column=1)

tk.Label(frame, text="Tanggal Sewa (YYYY-MM-DD)").grid(row=2, column=0)
entry_sewa = tk.Entry(frame, width=30)
entry_sewa.grid(row=2, column=1)

tk.Label(frame, text="Tanggal Kembali (YYYY-MM-DD)").grid(row=3, column=0)
entry_kembali = tk.Entry(frame, width=30)
entry_kembali.grid(row=3, column=1)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Tambah Sewa", command=tambah_data).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Barang Dikembalikan", command=update_status).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="Hapus Data", command=hapus_data).grid(row=0, column=2, padx=5)

frame_filter = tk.Frame(root)
frame_filter.pack(pady=10)

tk.Button(frame_filter, text="Tampilkan Semua", command=tampilkan_data).grid(row=0, column=0, padx=5)
tk.Button(frame_filter, text="Sedang Disewa", command=tampilkan_disewa).grid(row=0, column=1, padx=5)
tk.Button(frame_filter, text="Terlambat", command=tampilkan_terlambat).grid(row=0, column=2, padx=5)

listbox = tk.Listbox(root, height=15)
listbox.pack(fill="both", expand=True, padx=10, pady=10)

tampilkan_data()
root.mainloop()
