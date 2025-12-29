"""
Melanjutkan Praktikum pertemuan selanjutnya:
-Menambahkan kondisi nilai yang berbeda untuk setiap pilihan prodi yang diinginkan
-Menambahkan penyimpanan data keSQLLite
-Buat table nilai_siswa
-Buat atribut yang berisi nama_siswa, biologi, fisika, inggris, prediksi_fakultas
-Buat entry menggunakan tkinter untuk nama siswa, biologi, fisika, dan inggris
-Jika nilai Biologi paling tinggi, maka hasil prediksi = Kedokteran
-Jika nilai Fisika paling tinggi, maka hasil prediksi = Teknik
-Jika nilai Inggris paling tinggi, maka hasil prediksi = Bahasa
-Terdapat button tkinter untuk submit nilai
"""
import tkinter as tk
from tkinter import messagebox
import sqlite3

def database():
    conn = sqlite3.connect("mahasiswa.db")
    cursor = conn.cursor()
    conn.execute("""
        CREATE TABLE mahasiswa(
            NIM INTEGER NOT NULL,
            NAMA TEXT NOT NULL,
            KELAS TEXT NOT NULL,
            Matematika INTEGER NOT NULL,
            IPA INTEGER NOT NULL,
            Bahasa_Indonesia INTEGER NOT NULL,
            jumlah_Nilai INTEGER NOT NULL          
        )
    """)
    conn.commit()
    conn.close()

database()

def jumlah_Nilai(Matematika, IPA, Bahasa_Indonesia):
    jumlah = Matematika + IPA + Bahasa_Indonesia
    if jumlah > 250:
        messagebox.showinfo("Hasil Nilai Indeks Mahasiswa", f"Kamu luar biasa!\n{jumlah}")
    elif jumlah < 250 and jumlah > 200:
        messagebox.showinfo("Hasil Nilai Indeks Mahasiswa", f"Selamat berjuang!\n{jumlah}")
    else:
        messagebox.showinfo("Hasil Nilai Indeks Mahasiswa", f"Jangan menyerah!\n{jumlah}")

def masukkan_nilai():
    nim = nim_entry.get().strip
    nama = nama_entry.get().strip()
    kelas = kelas_entry.get()
    nilai_matematika = mtk_entry.get()
    nilai_IPA = IPA_entry.get()
    nilai_BIndo = Bind_entry.get()

    total_skor = jumlah_Nilai(nilai_matematika, nilai_IPA, nilai_BIndo)

    conn = sqlite3.connect("mahasiswa.db")
    cursor = conn.cursor()
    conn.execute("""
        INSERT INTO mahasiswa(NIM, NAMA, KELAS, Matematika, IPA, Bahasa_Indonesia, jumlah_Nilai)
        VALUES(?, ?, ?, ?, ?, ?)""", (nim, nama, kelas, nilai_matematika, nilai_IPA, nilai_BIndo, total_skor)
        )
    conn.commit()
    conn.close()

def format_bingkai():
    fr_Frame = tk.Frame()
    fr_Frame.pack(pady=10)

def build(label_text):
    entry = tk.Label(format_bingkai, text=label_text, font=("Helvetica", 10, "bold"))
    entry.pack(pady=4)

    entryy = tk.Entry(format_bingkai, font=("Helvetica", 8, "italic"))
    entryy.pack(pady=4)

nim_entry = build("Masukkan NIM:")
nama_entry = build("Masukkan NAMA:")
kelas_entry = build("KELAS:")
mtk_entry = build("Nilai Matematika:")
IPA_entry = build("Nilai IPA:")
Bind_entry = build("Nilai Bahasa Indonesia:")

root = tk.Tk()

root.mainloop()