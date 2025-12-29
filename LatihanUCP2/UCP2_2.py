#sebuah perpustakaan umy ingin menanta ulang katalog bukunya. 
#saat ini, percatatan masih menggunakan kartu manual sehingga sulit mengetahui buku apa yang sering dipinjam
#atau buku yang mana hilang. perputakaan ingin aplikasi untuk mencatat judul buku, pengarang, tahun terbit, 
#dan katagori. mereka ingin mencari buku berdasarkan katagori, pengarang, atau tahun terbit tertentu.
#selain itu, mereka ingin fitur untuk menandai buku yang sedang dipinjam oleh anggota. 
#sebagai pengembang, kamu bertugas membuat aplikasi yang membantu pustakawan mengelola koleksi buku agar lebih rapih dan mudah dilacak.
#data: 
# mencatat: judul buku, pengarang, tahun terbit, dan katagori.
# mencari buku berdasarkan katagori, pengarang, atau tahun terbit tertentu.
#fitur: menandai buku yang sedang dipinjam oleh anggota.

import tkinter as tk
from tkinter import messagebox
import sqlite3

# Buat koneksi ke database
def buat_koneksi():
    conn = sqlite3.connect('katalog.db')
    return conn

# Buat tabel jika belum ada
def buat_tabel():
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS katalog (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            tahun TEXT NOT NULL,
            perngarang INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Panggil fungsi buat tabel
buat_tabel()

# Fungsi untuk menambah data
def tambah_data():
    # Ambil data dari input form
     judul = entry_judul.get()
     tahun= entry_tahun.get()
     pengarang = entry_tahun.get()
    
    # Validasi input tidak boleh kosong
    if not judul or not tahun or not pengarang:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return
    
    # Simpan ke database
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO katalog (judul, tahun, pengarang, )
        VALUES (?, ?, ?, ?)
    ''', (nama, bulan, tahun, nominal))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")
    bersihkan_form()
    tampilkan_data()

# Fungsi untuk menampilkan data
def tampilkan_data():
    # Hapus data lama di listbox
    listbox.delete(0, tk.END)
    
    # Ambil data dari database
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM iuran')
    data = cursor.fetchall()
    conn.close()
    
    # Tampilkan data di listbox
    for item in data:
        # Format: ID | Nama | Bulan | Tahun | Nominal
        listbox.insert(tk.END, f"{item[0]} - {item[1]} - {item[2]} {item[3]} - Rp {item[4]:,}")

# Fungsi untuk menghapus data
def hapus_data():
    # Dapatkan item yang dipilih dari listbox
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Pilih data yang akan dihapus!")
        return
    
    # Dapatkan ID dari data yang dipilih
    data_terpilih = listbox.get(selected[0])
    id_data = data_terpilih.split(' - ')[0]  # Ambil bagian ID
    
    # Hapus dari database
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM iuran WHERE id = ?', (id_data,))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Sukses", "Data berhasil dihapus!")
    tampilkan_data()

# Fungsi untuk mengisi form dengan data yang dipilih
def pilih_data(event):
    # Dapatkan item yang dipilih dari listbox
    selected = listbox.curselection()
    if not selected:
        return
    
    # Dapatkan data yang dipilih
    data_terpilih = listbox.get(selected[0])
    bagian = data_terpilih.split(' - ')
    
    # Isi form dengan data yang dipilih
    entry_nama.delete(0, tk.END)
    entry_nama.insert(0, bagian[1])
    
    # Untuk bulan dan tahun, kita perlu split lagi
    bulan_tahun = bagian[2].split(' ')
    entry_bulan.delete(0, tk.END)
    entry_bulan.insert(0, bulan_tahun[0])
    
    entry_tahun.delete(0, tk.END)
    entry_tahun.insert(0, bulan_tahun[1])
    
    # Untuk nominal, hapus "Rp" dan koma
    nominal = bagian[3].replace('Rp ', '').replace(',', '')
    entry_nominal.delete(0, tk.END)
    entry_nominal.insert(0, nominal)

# Fungsi untuk update data
def update_data():
    # Dapatkan item yang dipilih dari listbox
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Pilih data yang akan diupdate!")
        return
    
    # Dapatkan ID dari data yang dipilih
    data_terpilih = listbox.get(selected[0])
    id_data = data_terpilih.split(' - ')[0]  # Ambil bagian ID
    
    # Ambil data baru dari form
    nama = entry_nama.get()
    bulan = entry_bulan.get()
    tahun = entry_tahun.get()
    nominal = entry_nominal.get()
    
    # Validasi input
    if not nama or not bulan or not tahun or not nominal:
        messagebox.showerror("Error", "Semua field harus diisi!")
        return
    
    # Update data di database
    conn = buat_koneksi()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE iuran 
        SET nama = ?, bulan = ?, tahun = ?, nominal = ?
        WHERE id = ?
    ''', (nama, bulan, tahun, nominal, id_data))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Sukses", "Data berhasil diupdate!")
    bersihkan_form()
    tampilkan_data()

# Fungsi untuk membersihkan form
def bersihkan_form():
    entry_nama.delete(0, tk.END)
    entry_bulan.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_nominal.delete(0, tk.END)

# Buat window utama
root = tk.Tk()
root.title("Aplikasi Management Iuran")
root.geometry("600x500")

# Frame untuk form input
frame_form = tk.Frame(root)
frame_form.pack(pady=10)

# Label dan Input untuk Nama
tk.Label(frame_form, text="Nama:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_nama = tk.Entry(frame_form, width=30)
entry_nama.grid(row=0, column=1, padx=5, pady=5)

# Label dan Input untuk Bulan
tk.Label(frame_form, text="Bulan:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_bulan = tk.Entry(frame_form, width=30)
entry_bulan.grid(row=1, column=1, padx=5, pady=5)

# Label dan Input untuk Tahun
tk.Label(frame_form, text="Tahun:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_tahun = tk.Entry(frame_form, width=30)
entry_tahun.grid(row=2, column=1, padx=5, pady=5)

# Label dan Input untuk Nominal
tk.Label(frame_form, text="Nominal:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
entry_nominal = tk.Entry(frame_form, width=30)
entry_nominal.grid(row=3, column=1, padx=5, pady=5)

# Frame untuk tombol
frame_tombol = tk.Frame(root)
frame_tombol.pack(pady=10)

# Tombol-tombol
btn_tambah = tk.Button(frame_tombol, text="Tambah Data", command=tambah_data, bg="lightgreen")
btn_tambah.grid(row=0, column=0, padx=5)

btn_update = tk.Button(frame_tombol, text="Update Data", command=update_data, bg="lightblue")
btn_update.grid(row=0, column=1, padx=5)

btn_hapus = tk.Button(frame_tombol, text="Hapus Data", command=hapus_data, bg="lightcoral")
btn_hapus.grid(row=0, column=2, padx=5)

btn_bersihkan = tk.Button(frame_tombol, text="Bersihkan Form", command=bersihkan_form, bg="lightyellow")
btn_bersihkan.grid(row=0, column=3, padx=5)

# Listbox untuk menampilkan data
frame_list = tk.Frame(root)
frame_list.pack(pady=10, padx=10, fill="both", expand=True)

tk.Label(frame_list, text="Daftar Iuran:", font=("Arial", 12, "bold")).pack(anchor="w")

listbox = tk.Listbox(frame_list, height=10)
listbox.pack(fill="both", expand=True, pady=5)

# Tambahkan scrollbar untuk listbox
scrollbar = tk.Scrollbar(listbox)
scrollbar.pack(side="right", fill="y")
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

# Bind event ketika item listbox dipilih
listbox.bind('<<ListboxSelect>>', pilih_data)

# Tampilkan data saat aplikasi pertama kali dibuka
tampilkan_data()

# Jalankan aplikasi
root.mainloop()