import tkinter as tk
from tkinter import messagebox

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('مدیریت پروژه‌های نرم‌افزاری')
        self.geometry('400x300')
        self.create_menu()

    def create_menu(self):
        menubar = tk.Menu(self)
        # منوی اصلی
        main_menu = tk.Menu(menubar, tearoff=0)
        main_menu.add_command(label='ورود به سیستم', command=self.login)
        main_menu.add_command(label='ثبت‌نام', command=self.register)
        main_menu.add_separator()
        main_menu.add_command(label='خروج', command=self.quit)
        menubar.add_cascade(label='صفحه اصلی', menu=main_menu)
        # منوی مدیریت پروژه
        project_menu = tk.Menu(menubar, tearoff=0)
        project_menu.add_command(label='ثبت پروژه جدید')
        project_menu.add_command(label='ثبت اطلاعات شرکت/کارفرما')
        project_menu.add_command(label='ویرایش اطلاعات پروژه')
        project_menu.add_command(label='حذف پروژه')
        menubar.add_cascade(label='مدیریت پروژه', menu=project_menu)
        # منوی گزارش‌گیری
        report_menu = tk.Menu(menubar, tearoff=0)
        report_menu.add_command(label='گزارش بر اساس نام شرکت/کارفرما')
        report_menu.add_command(label='گزارش پروژه‌های یک ماه خاص')
        report_menu.add_command(label='گزارش بر اساس تاریخ شروع')
        report_menu.add_command(label='گزارش بر اساس تاریخ پایان')
        report_menu.add_command(label='گزارش بر اساس نام پروژه')
        report_menu.add_command(label='گزارش مالی')
        menubar.add_cascade(label='گزارشگیری', menu=report_menu)
        self.config(menu=menubar)

    def login(self):
        messagebox.showinfo('ورود', 'فرم ورود به سیستم (در حال توسعه)')

    def register(self):
        messagebox.showinfo('ثبت‌نام', 'فرم ثبت‌نام (در حال توسعه)')

if __name__ == '__main__':
    app = MainApp()
    app.mainloop()