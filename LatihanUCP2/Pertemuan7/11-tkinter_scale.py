import tkinter as tk

def sel():
    selection = "Value = " + str(var.get())
    label.config(text=selection)

root = tk.Tk()
var = tk.DoubleVar()
scale = tk.Scale(root, variable=var)
scale.pack(anchor=tk.CENTER)

button = tk.Button(root, text="Get Scale Value", command=sel)
button.pack(anchor=tk.CENTER)

label = tk.Label(root)
label.pack()
root.mainloop()
'''
import tkinter
from tkinter import messagebox

def show_pesan():
    messagebox.showinfo( "Yupp", f"Besar suara: {var.get()} ")
    label.config(text=messagebox)

root = tkinter.Tk()
var = tkinter.DoubleVar()
scalenya = tkinter.Scale(root, variable=var)
scalenya.pack(anchor=tkinter.CENTER)

buttomnya = tkinter.Button(root, text="Lihat besar suara", command=show_pesan)
buttomnya.pack(anchor=tkinter.CENTER)

label = tkinter.Label(root)
label.pack()

root.mainloop()
'''
