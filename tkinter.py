import tkinter as tk
from tkinter import messagebox

def show_dialog():
    messagebox.showinfo("hello","this is infor")

window=tk.Tk()
window.title("title")

button=tk.Button(window, text="show_dialog", command=show_dialog)
button.pack()
window.mainloop()