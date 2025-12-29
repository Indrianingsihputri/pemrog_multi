import tkinter as tk

root = tk.Tk()

var = tk.StringVar()
#Membuat variable Tkinter khusus:
    #tk.StringVar(): Variable khusus yang bisa di-link ke widget Tkinter
    #Menyimpan nilai string yang bisa di-update secara dinamis
    #Perubahan nilai otomatis ter-reflect di widget yang terhubung

label = tk.Message(root, textvariable=var, relief=tk.RAISED)
#tk.Message(): Widget untuk menampilkan teks multi-line
#root: Parent widget (window utama)
#textvariable=var: Menghubungkan widget dengan StringVar var
#relief=tk.RAISED: Memberikan efek 3D terangkat pada border

var.set("Hey!? How are you doing?")
#set(): Method untuk mengubah nilai variable
#Karena Message widget terhubung dengan textvariable=var, teks akan otomatis ter-update

label.pack()
root.mainloop()


