import tkinter as tk
from tkinter import messagebox
import sqlite3

def create_db():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP      
        )
    """)
    conn.commit()
    conn.close()

create_db()

def add_task():
    task = entry_task.get().strip()
    if not task:
        messagebox.showerror("Error", "Task tidak boleh kosong!")
        return
    
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    conn.close()
    
    entry_task.delete(0, tk.END)
    load_tasks()

def load_tasks():
    # Fungsi untuk menampilkan tasks dari database
    pass

def complete_task(task_id):
    # Fungsi untuk menandai task sebagai selesai
    pass

# GUI setup similar to your style