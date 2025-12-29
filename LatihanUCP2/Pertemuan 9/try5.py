import tkinter as tk
from tkinter import messagebox
import sqlite3

def create_db():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            telepon TEXT NOT NULL,
            email TEXT,
            alamat TEXT     
        )
    """)
    conn.commit()
    conn.close()

create_db()

def add_contact():
    nama = entry_nama.get().strip()
    telepon = entry_telepon.get().strip()
    # Validasi dan simpan ke database