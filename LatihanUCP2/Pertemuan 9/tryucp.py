import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Variabel untuk menyimpan input
        self.current_input = ""
        self.result = ""
        
        # Font yang akan digunakan
        self.display_font = font.Font(size=20)
        self.button_font = font.Font(size=12)
        
        self.create_widgets()
    
    def create_widgets(self):
        # Frame untuk display
        display_frame = tk.Frame(self.root)
        display_frame.pack(pady=20)
        
        # Display untuk input dan hasil
        self.display = tk.Entry(display_frame, font=self.display_font, 
                               justify='right', bd=10, relief=tk.SUNKEN)
        self.display.pack(padx=10, pady=10, fill='x')
        self.display.insert(0, "0")
        
        # Frame untuk tombol
        button_frame = tk.Frame(self.root)
        button_frame.pack(padx=10, pady=10)
        
        # Tombol-tombol kalkulator
        buttons = [
            ['7', '8', '9', '/', 'C'],
            ['4', '5', '6', '*', '⌫'],
            ['1', '2', '3', '-', '√'],
            ['0', '.', '=', '+', 'x²']
        ]
        
        for i, row in enumerate(buttons):
            for j, button_text in enumerate(row):
                button = tk.Button(button_frame, text=button_text, font=self.button_font,
                                  height=2, width=5, command=lambda text=button_text: self.on_button_click(text))
                button.grid(row=i, column=j, padx=2, pady=2)
    
    def on_button_click(self, text):
        if text == '=':
            self.calculate_result()
        elif text == 'C':
            self.clear_display()
        elif text == '⌫':
            self.backspace()
        elif text == '√':
            self.square_root()
        elif text == 'x²':
            self.square()
        else:
            self.add_to_display(text)
    
    def add_to_display(self, text):
        if self.current_input == "0" and text not in ['/', '*', '-', '+']:
            self.current_input = text
        else:
            self.current_input += text
        self.update_display()
    
    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_input)
    
    def clear_display(self):
        self.current_input = "0"
        self.result = ""
        self.update_display()
    
    def backspace(self):
        if len(self.current_input) > 1:
            self.current_input = self.current_input[:-1]
        else:
            self.current_input = "0"
        self.update_display()
    
    def calculate_result(self):
        try:
            # Mengganti simbol untuk evaluasi
            expression = self.current_input.replace('×', '*').replace('÷', '/')
            self.result = str(eval(expression))
            self.current_input = self.result
            self.update_display()
        except:
            self.current_input = "Error"
            self.update_display()
            self.root.after(1000, self.clear_display)  # Clear error setelah 1 detik
    
    def square_root(self):
        try:
            value = float(self.current_input)
            if value >= 0:
                self.result = str(value ** 0.5)
                self.current_input = self.result
                self.update_display()
            else:
                self.current_input = "Error"
                self.update_display()
                self.root.after(1000, self.clear_display)
        except:
            self.current_input = "Error"
            self.update_display()
            self.root.after(1000, self.clear_display)
    
    def square(self):
        try:
            value = float(self.current_input)
            self.result = str(value ** 2)
            self.current_input = self.result
            self.update_display()
        except:
            self.current_input = "Error"
            self.update_display()
            self.root.after(1000, self.clear_display)

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()