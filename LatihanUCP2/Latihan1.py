#Menyimpan data mahasiswa
#Menampilkan data ke GUI
#Menghitung IPK
#Menampilkan status kelulusan

#1️⃣ Class Mahasiswa
#Atribut:
#nim
#nama
#ipk
#Method:
#getData()
#getStatus()
#2️⃣ Class MahasiswaAktif (Inheritance)
#Turunan dari Mahasiswa
#Menambahkan:
#semester
#Override getStatus()

import tkinter as tk
from tkinter import messagebox

#Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama, ipk):
        self._nim = nim
        self._nama = nama
        self._ipk = ipk

    def getData(self):
        return f"NIM: {self._nim}\nNama: {self._nama}\nIPK: {self._ipk}"

    def getStatus(self):
        if self._ipk >= 3.0:
            return "Lulus"
        else:
            return "Tidak Lulus"

#Class MahasiswaAktif (Inheritance & Polymorphism)
class MahasiswaAktif(Mahasiswa):
    def __init__(self, nim, nama, ipk, semester):
        super().__init__(nim, nama, ipk)
        self.semester = semester

    def getStatus(self):
        return f"Mahasiswa Aktif Semester {self.semester}"


def simpan():
    mhs = MahasiswaAktif(
        entry_nim.get(),
        entry_nama.get(),
        float(entry_ipk.get()),
        entry_semester.get()
    )
    output.set(mhs.getData() + "\nStatus: " + mhs.getStatus())


