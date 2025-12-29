import tkinter as tk

def sel():
    selection = "You selected the option " + str(var.get()) #var.get(): Mendapatkan nilai dari variable var (1, 2, atau 3)
    label.config(text=selection) #label.config(text=selection): Mengupdate teks label dengan pilihan user
root = tk.Tk()
var = tk.IntVar()
R1 = tk.Radiobutton(root, text="Option 1", variable=var, value=1, command=sel) #value=1: Nilai yang disimpan di var ketika option ini dipilih
R1.pack(anchor=tk.W)
R2 = tk.Radiobutton(root, text="Option 2", variable=var, value=2, command=sel) #anchor=tk.W: Posisi widget ke West (kiri)
R2.pack(anchor=tk.W)
R3 = tk.Radiobutton(root, text="Option 3", variable=var, value=3, command=sel)
R3.pack(anchor=tk.W)
label = tk.Label(root) #Membuat Label kosong untuk menampilkan hasil seleksi. Awalnya kosong, akan diisi oleh fungsi sel()
label.pack()
root.mainloop()

