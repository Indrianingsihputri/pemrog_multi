import tkinter as tk
from tkinter import font

# Variabel global
current_input = "0"

def on_button_click(text):
    global current_input
    
    if text == '=':
        calculate_result()
    elif text == 'C':
        clear_display()
    elif text == '⌫':
        backspace()
    elif text == '√':
        square_root()
    elif text == 'x²':
        square()
    else:
        add_to_display(text)

def add_to_display(text):
    global current_input
    if current_input == "0" and text not in ['/', '*', '-', '+']:
        current_input = text
    else:
        current_input += text
    update_display()

def update_display():
    display.delete(0, tk.END)
    display.insert(0, current_input)

def clear_display():
    global current_input
    current_input = "0"
    update_display()

def backspace():
    global current_input
    if len(current_input) > 1:
        current_input = current_input[:-1]
    else:
        current_input = "0"
    update_display()

def calculate_result():
    global current_input
    try:
        expression = current_input.replace('×', '*').replace('÷', '/')
        result = str(eval(expression))
        current_input = result
        update_display()
    except:
        current_input = "Error"
        update_display()
        root.after(1000, clear_display)

def square_root():
    global current_input
    try:
        value = float(current_input)
        if value >= 0:
            result = str(value ** 0.5)
            current_input = result
            update_display()
        else:
            current_input = "Error"
            update_display()
            root.after(1000, clear_display)
    except:
        current_input = "Error"
        update_display()
        root.after(1000, clear_display)

def square():
    global current_input
    try:
        value = float(current_input)
        result = str(value ** 2)
        current_input = result
        update_display()
    except:
        current_input = "Error"
        update_display()
        root.after(1000, clear_display)

def on_enter(e, button):
    button["bg"] = "#50fa7b"
    button["fg"] = "black"

def on_leave(e, button):
    button["bg"] = "#44475a"
    button["fg"] = "white"

root = tk.Tk()
root.title("Kalkulator")
root.geometry("300x450")
root.configure(bg="#282a36")

# Font yang akan digunakan
display_font = font.Font(size=20)
button_font = font.Font(size=12)

# Title label
title_label = tk.Label(root, text="🧮 Kalkulator", 
                      font=("Helvetica", 18, "bold"), fg="#ff79c6", bg="#282a36")
title_label.pack(pady=15)

# Frame untuk display
display_frame = tk.Frame(root, bg="#282a36")
display_frame.pack(pady=10)

# Display untuk input dan hasil
display = tk.Entry(display_frame, font=display_font, 
                  justify='right', bd=10, relief=tk.SUNKEN,
                  bg="#44475a", fg="white", insertbackground="white")
display.pack(padx=10, pady=10, fill='x')
display.insert(0, "0")

# Frame untuk tombol
button_frame = tk.Frame(root, bg="#282a36")
button_frame.pack(padx=10, pady=10)

# Tombol-tombol kalkulator
buttons = [
    ['7', '8', '9', '/', 'C'],
    ['4', '5', '6', '*', '⌫'],
    ['1', '2', '3', '-', '√'],
    ['0', '.', '=', '+', 'x²']
]

# Buat tombol-tombol dengan style yang konsisten
for i, row in enumerate(buttons):
    for j, button_text in enumerate(row):
        button = tk.Button(button_frame, text=button_text, font=button_font,
                          height=2, width=5, 
                          bg="#44475a", fg="white", relief="flat",
                          cursor="hand2",
                          command=lambda text=button_text: on_button_click(text))
        button.grid(row=i, column=j, padx=2, pady=2)
        
        # Tambahkan efek hover
        button.bind("<Enter>", lambda e, btn=button: on_enter(e, btn))
        button.bind("<Leave>", lambda e, btn=button: on_leave(e, btn))

# Footer label
footer_label = tk.Label(root, text="© 2025 Kalkulator Sederhana",
                       fg="#6272a4", bg="#282a36", font=("Helvetica", 9))
footer_label.pack(side="bottom", pady=5)

root.mainloop()