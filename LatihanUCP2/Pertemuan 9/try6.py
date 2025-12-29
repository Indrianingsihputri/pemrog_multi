import tkinter as tk
from tkinter import messagebox
import sqlite3

def create_db():
    conn = sqlite3.connect("bmi_history.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            berat_badan REAL NOT NULL,
            tinggi_badan REAL NOT NULL,
            bmi REAL NOT NULL,
            kategori TEXT NOT NULL,
            tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP      
        )
    """)
    conn.commit()
    conn.close()

create_db()

def calculate_bmi():
    try:
        berat = float(entry_berat.get())
        tinggi = float(entry_tinggi.get()) / 100  # Convert cm to m
        
        bmi = berat / (tinggi ** 2)
        
        if bmi < 18.5:
            kategori = "Kurus"
        elif 18.5 <= bmi < 24.9:
            kategori = "Normal"
        elif 25 <= bmi < 29.9:
            kategori = "Gemuk"
        else:
            kategori = "Obesitas"
            
        # Simpan ke database dan tampilkan hasil
    except ValueError:
        messagebox.showerror("Error", "Input harus angka!")