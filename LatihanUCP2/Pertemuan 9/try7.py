import tkinter as tk
from tkinter import messagebox
import sqlite3
import requests

def create_db():
    conn = sqlite3.connect("currency_conversions.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dari_mata_uang TEXT NOT NULL,
            ke_mata_uang TEXT NOT NULL,
            jumlah REAL NOT NULL,
            hasil REAL NOT NULL,
            tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP      
        )
    """)
    conn.commit()
    conn.close()

create_db()

def convert_currency():
    # Menggunakan API untuk mendapatkan nilai tukar terkini
    # Simpan history konversi ke database
    pass