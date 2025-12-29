import tkinter as tk
from tkinter import messagebox

top = tk.Tk()
mb = tk.Menubutton(top, text="condiments", relief=tk.RAISED)
mb.grid()
mb.menu = tk.Menu(mb, tearoff=0) #tk.Menu(): Membuat menu dropdown
                                 #tearoff=0: Menonaktifkan fitur "tear-off" (menu tidak bisa dipisahkan dari window)
mb["menu"] = mb.menu    #Mengatur properti menu dari Menubutton ke Menu yang dibuat
                        #Ini yang membuat menu muncul ketika Menubutton diklik
mayoVar = tk.IntVar()   #tk.IntVar(): Variable khusus Tkinter untuk menyimpan nilai integer
ketchVar = tk.IntVar()
mb.menu.add_checkbutton(label="mayo", variable=mayoVar) #add_checkbutton(): Menambah item checkbox ke menu
mb.menu.add_checkbutton(label="ketchup", variable=ketchVar)

mb.pack()
top.mainloop()


