import re
import tkinter as tk
import random
import string

# ---------- Logic ----------

def password_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    if strength <= 2:
        return "Weak"
    elif strength <= 4:
        return "Medium"
    else:
        return "Strong"

def generate_strong_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(12))

def check_password():
    pwd = entry.get()

    if not pwd:
        result.config(text="⚠️ Enter a password", fg="#ff4d4d")
        return

    status = password_strength(pwd)

    if status == "Weak":
        suggestion = generate_strong_password()
        result.config(
            text=f"❌ Weak Password\nTry this:\n{suggestion}",
            fg="#ff4d4d"
        )
    elif status == "Medium":
        suggestion = generate_strong_password()
        result.config(
            text=f"⚠️ Medium Strength\nBetter:\n{suggestion}",
            fg="#ffa500"
        )
    else:
        result.config(
            text="✅ Strong Password!",
            fg="#00ff99"
        )

# ---------- UI ----------

root = tk.Tk()
root.title("Password Security Tool")
root.geometry("450x350")
root.config(bg="#1e1e2f")

# Card Frame
frame = tk.Frame(root, bg="#2c2c3e", padx=20, pady=20)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
title = tk.Label(
    frame,
    text="🔐 Password Checker",
    font=("Segoe UI", 18, "bold"),
    bg="#2c2c3e",
    fg="#ffffff"
)
title.pack(pady=10)

# Entry
entry = tk.Entry(
    frame,
    width=30,
    font=("Segoe UI", 12),
    show="*",
    bd=0,
    bg="#3a3a4f",
    fg="white",
    insertbackground="white"
)
entry.pack(pady=10, ipady=6)

# Button
btn = tk.Button(
    frame,
    text="Check Security",
    command=check_password,
    font=("Segoe UI", 11, "bold"),
    bg="#6c63ff",
    fg="white",
    activebackground="#5a52d4",
    bd=0,
    padx=10,
    pady=5
)
btn.pack(pady=10)

# Result
result = tk.Label(
    frame,
    text="",
    font=("Segoe UI", 11),
    bg="#2c2c3e",
    fg="white",
    wraplength=300,
    justify="center"
)
result.pack(pady=10)

root.mainloop()