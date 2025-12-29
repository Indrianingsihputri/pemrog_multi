import tkinter as tk
from tkinter import messagebox

top = tk.Tk()
C = tk.Canvas(top, bg="blue", height=250, width=300)
coord = 10, 50, 240, 210
arc = C.create_arc(coord, start=0, extent=150, fill="red")
C.pack()
top.mainloop()

'''
# Garis lurus
create_line(x1, y1, x2, y2, options)
create_line(x1, y1, x2, y2, x3, y3, ..., options)  # Polyline

# Poligon tertutup
create_polygon(x1, y1, x2, y2, x3, y3, ..., options)
'''

'''
# Persegi panjang
create_rectangle(x1, y1, x2, y2, options)

# Oval/Elips
create_oval(x1, y1, x2, y2, options)

# Busur/Arc
create_arc(x1, y1, x2, y2, start=angle, extent=angle, options)
'''

'''
# Teks
create_text(x, y, text="string", options)

# Gambar
create_image(x, y, image=photo_image, options)

# Widget (embed widget lain di canvas)
create_window(x, y, window=widget, options)
'''

'''
import tkinter as tk

root = tk.Tk()
canvas = tk.Canvas(root, width=400, height=300)
canvas.pack()

# Membuat berbagai shape
line = canvas.create_line(10, 10, 200, 50, fill="blue", width=3)
rect = canvas.create_rectangle(50, 70, 150, 150, fill="red", outline="black")
oval = canvas.create_oval(200, 70, 300, 150, fill="green")
arc = canvas.create_arc(250, 180, 350, 250, start=30, extent=120, fill="yellow")
text = canvas.create_text(100, 200, text="Hello Canvas!", font=("Arial", 14))

# Memanipulasi objek
canvas.move(rect, 20, 30)          # Pindahkan rectangle
canvas.itemconfig(oval, fill="orange")  # Ubah warna oval

root.mainloop()
'''

