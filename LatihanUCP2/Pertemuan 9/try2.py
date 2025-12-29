import tkinter as tk
from tkinter import font

# Variabel global
current_input = "0"
result = ""

def main():
    root = tk.Tk()
    root.title("Kalkulator")
    root.geometry("300x400")
    root.resizable(False, False)
    
    # Font yang akan digunakan
    display_font = font.Font(size=20)
    button_font = font.Font(size=12)
    
    # Frame untuk display
    display_frame = tk.Frame(root)
    display_frame.pack(pady=20)
    
    # Display untuk input dan hasil
    display = tk.Entry(display_frame, font=display_font, 
                      justify='right', bd=10, relief=tk.SUNKEN)
    display.pack(padx=10, pady=10, fill='x')
    display.insert(0, "0")
    
    # Frame untuk tombol
    button_frame = tk.Frame(root)
    button_frame.pack(padx=10, pady=10)
    
    # Tombol-tombol kalkulator
    buttons = [
        ['7', '8', '9', '/', 'C'],
        ['4', '5', '6', '*', '⌫'],
        ['1', '2', '3', '-', '√'],
        ['0', '.', '=', '+', 'x²']
    ]
    
    # Fungsi untuk menangani klik tombol
    def on_button_click(text):
        global current_input, result
        
        if text == '=':
            calculate_result(display)
        elif text == 'C':
            clear_display(display)
        elif text == '⌫':
            backspace(display)
        elif text == '√':
            square_root(display)
        elif text == 'x²':
            square(display)
        else:
            add_to_display(text, display)
    
    # Buat tombol-tombol
    for i, row in enumerate(buttons):
        for j, button_text in enumerate(row):
            button = tk.Button(button_frame, text=button_text, font=button_font,
                              height=2, width=5, 
                              command=lambda text=button_text: on_button_click(text))
            button.grid(row=i, column=j, padx=2, pady=2)
    
    # Fungsi-fungsi kalkulator
    def add_to_display(text, display_widget):
        global current_input
        if current_input == "0" and text not in ['/', '*', '-', '+']:
            current_input = text
        else:
            current_input += text
        update_display(display_widget)
    
    def update_display(display_widget):
        display_widget.delete(0, tk.END)
        display_widget.insert(0, current_input)
    
    def clear_display(display_widget):
        global current_input, result
        current_input = "0"
        result = ""
        update_display(display_widget)
    
    def backspace(display_widget):
        global current_input
        if len(current_input) > 1:
            current_input = current_input[:-1]
        else:
            current_input = "0"
        update_display(display_widget)
    
    def calculate_result(display_widget):
        global current_input, result
        try:
            # Mengganti simbol untuk evaluasi
            expression = current_input.replace('×', '*').replace('÷', '/')
            result = str(eval(expression))
            current_input = result
            update_display(display_widget)
        except:
            current_input = "Error"
            update_display(display_widget)
            root.after(1000, lambda: clear_display(display_widget))
    
    def square_root(display_widget):
        global current_input, result
        try:
            value = float(current_input)
            if value >= 0:
                result = str(value ** 0.5)
                current_input = result
                update_display(display_widget)
            else:
                current_input = "Error"
                update_display(display_widget)
                root.after(1000, lambda: clear_display(display_widget))
        except:
            current_input = "Error"
            update_display(display_widget)
            root.after(1000, lambda: clear_display(display_widget))
    
    def square(display_widget):
        global current_input, result
        try:
            value = float(current_input)
            result = str(value ** 2)
            current_input = result
            update_display(display_widget)
        except:
            current_input = "Error"
            update_display(display_widget)
            root.after(1000, lambda: clear_display(display_widget))
    
    root.mainloop()

if __name__ == "__main__":
    main()