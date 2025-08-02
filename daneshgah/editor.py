import tkinter as tk
from tkinter import font, colorchooser

class SimpleEditor(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title('ویرایشگر شرح پروژه')
        self.geometry('500x400')
        self.text = tk.Text(self, wrap='word')
        self.text.pack(expand=1, fill='both')
        # TODO: افزودن امکانات کپی، پیست، تغییر رنگ و فونت