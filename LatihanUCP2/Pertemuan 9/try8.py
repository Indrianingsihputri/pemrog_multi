import tkinter as tk
from tkinter import messagebox
import sqlite3

def create_db():
    conn = sqlite3.connect("quiz_results.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            score INTEGER NOT NULL,
            total_questions INTEGER NOT NULL,
            tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP      
        )
    """)
    conn.commit()
    conn.close()

create_db()

questions = [
    {"question": "Ibukota Indonesia?", "options": ["Jakarta", "Bandung", "Surabaya"], "answer": "Jakarta"},
    {"question": "2 + 2 = ?", "options": ["3", "4", "5"], "answer": "4"}
]

def start_quiz():
    # Implementasi logic quiz
    pass