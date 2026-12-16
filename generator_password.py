from tkinter import *
from tkinter import ttk
import tkinter as tk
import random
import pyperclip
import time
from tkinter import messagebox
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(base_dir, "icon.ico")

password = ""

root = Tk()
root.title("Генератор паролей")
root.geometry("500x300")
root.resizable(False, False)
root.iconbitmap(icon_path)

CHAR_SETS = {
    "letters": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "numbers": "0123456789",
    "symbols": "!@#$%^&*()_+-="
}

password_length = tk.IntVar()

check_vars = {
    "letters": tk.BooleanVar(value=True),
    "numbers": tk.BooleanVar(),
    "symbols": tk.BooleanVar()
}

def update_value(val):
    global password_length
    password_length.set(int(val))

try:
    pyperclip.copy(password)
    time.sleep(0.5)
    clipboard_content = pyperclip.paste()

except pyperclip.PyperclipWindowsException as e:
    print(f"Clipboard is currently busy: {e}")

def generate_password(length=None):
    global password
    if length is None:
        length = password_length.get()
    allowed_chars = ""
    if check_vars["symbols"].get():
        allowed_chars += CHAR_SETS["symbols"]
    if check_vars["numbers"].get():
        allowed_chars += CHAR_SETS["numbers"]
    if check_vars["letters"].get():
        allowed_chars += CHAR_SETS["letters"]
    if not allowed_chars:
        messagebox.showwarning("Ошибка", "Выберите хотя бы один тип символов!")
    password = ''.join(random.choice(allowed_chars) for _ in range(int(length)))
    text.delete("1.0" , tk.END)
    text.insert(tk.END, password)

text=tk.Text(root, width=250, height=2)
text.place(x=95, y=25, width=315, height=36)

Scale = tk.Scale(root, orient="horizontal", length=300, from_=12, to=64, resolution=1, command=update_value)
Scale.set(16)
Scale.place(x=100, y=100)

enabled_checkbutton1 = ttk.Checkbutton(text="0-9", variable=check_vars["numbers"])
enabled_checkbutton1.place(x=360, y=200)

enabled_checkbutton2 = ttk.Checkbutton(text="!@#$%^&*", variable=check_vars["symbols"])
enabled_checkbutton2.place(x=210, y=200)

enabled_checkbutton3 = ttk.Checkbutton(text="a-Z", variable=check_vars["letters"])
enabled_checkbutton3.place(x=100, y=200)

photo1=tk.PhotoImage(file="copy_small.png").subsample(2)
button = tk.Button(root, image=photo1,  command=lambda: pyperclip.copy(text.get("1.0", tk.END).strip()))
button.place(x=410, y=25, width=35, height=35)

photo2 = tk.PhotoImage(file="generate_small.png").subsample(2)
button_generate = tk.Button(root, image=photo2, command=generate_password)
button_generate.place(x=60, y=25, width=35, height=35)

root.mainloop()