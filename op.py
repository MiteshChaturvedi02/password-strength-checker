import re
import tkinter as tk
from tkinter import ttk
import random
import string
import pyperclip   # install using: pip install pyperclip

# ---------- Strength Check ----------
def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    return score

# ---------- Strong Password Generator ----------
def generate_strong_password():
    length = 12

    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    symbol = random.choice(string.punctuation)

    remaining = ''.join(random.choice(
        string.ascii_letters + string.digits + string.punctuation
    ) for _ in range(length - 4))

    password = list(upper + lower + digit + symbol + remaining)
    random.shuffle(password)

    return ''.join(password)

# ---------- Show/Hide ----------
def toggle_password():
    if entry.cget('show') == '*':
        entry.config(show='')
    else:
        entry.config(show='*')

# ---------- Copy ----------
def copy_password():
    pyperclip.copy(suggested_password.get())
    result.config(text="📋 Password Copied!", fg="cyan")

# ---------- Main Check ----------
def check_password():
    pwd = entry.get()

    if not pwd:
        result.config(text="⚠️ Enter password", fg="red")
        return

    score = password_strength(pwd)

    # Progress bar
    progress['value'] = score * 20

    if score <= 2:
        suggestion = generate_strong_password()
        suggested_password.set(suggestion)
        result.config(text="❌ Weak Password", fg="red")

    elif score <= 4:
        suggestion = generate_strong_password()
        suggested_password.set(suggestion)
        result.config(text="⚠️ Medium Password", fg="orange")

    else:
        suggested_password.set("")
        result.config(text="✅ Strong Password", fg="green")

# ---------- GUI ----------
root = tk.Tk()
root.title("Advanced Password Security Tool")
root.geometry("450x420")
root.config(bg="#1e1e2f")

frame = tk.Frame(root, bg="#2c2c3e", padx=20, pady=20)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
tk.Label(frame, text="🔐 Password Checker",
         font=("Segoe UI", 16, "bold"),
         bg="#2c2c3e", fg="white").pack(pady=10)

# Entry
entry = tk.Entry(frame, width=30, show="*", bg="#3a3a4f", fg="white", bd=0)
entry.pack(pady=5, ipady=5)

# Show/Hide
tk.Button(frame, text="👁️ Show/Hide",
          command=toggle_password,
          bg="#444", fg="white").pack(pady=5)

# Button
tk.Button(frame, text="Check Password",
          command=check_password,
          bg="#6c63ff", fg="white").pack(pady=10)

# Progress bar
progress = ttk.Progressbar(frame, length=250, maximum=100)
progress.pack(pady=10)

# Result
result = tk.Label(frame, text="", bg="#2c2c3e", fg="white")
result.pack(pady=5)

# Suggested password
suggested_password = tk.StringVar()
suggest_label = tk.Label(frame, textvariable=suggested_password,
                         bg="#2c2c3e", fg="cyan", wraplength=300)
suggest_label.pack(pady=5)

# Copy button
tk.Button(frame, text="📋 Copy Password",
          command=copy_password,
          bg="#00b894", fg="white").pack(pady=5)

root.mainloop()