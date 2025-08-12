import secrets
import string
import tkinter as tk
from tkinter import messagebox

# ------------------- Password Generator -------------------
def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    pools = []
    if use_lower: pools.append(string.ascii_lowercase)
    if use_upper: pools.append(string.ascii_uppercase)
    if use_digits: pools.append(string.digits)
    if use_symbols: pools.append("!@#$%^&*()-_=+[]{};:,.<>?/")
    
    if not pools:
        return None
    
    all_chars = ''.join(pools)
    return ''.join(secrets.choice(all_chars) for _ in range(length))

# ------------------- Strength Checker -------------------
def check_strength(password):
    length = len(password)
    score = 0
    if any(c.islower() for c in password): score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in "!@#$%^&*()-_=+[]{};:,.<>?/" for c in password): score += 1
    if length >= 12: score += 1

    if score <= 2:
        strength_label.config(text="Weak", fg="red")
    elif score == 3:
        strength_label.config(text="Medium", fg="orange")
    else:
        strength_label.config(text="Strong", fg="green")

# ------------------- Generate Button Click -------------------
def on_generate(*args):
    try:
        length = int(length_var.get())
        password = generate_password(
            length,
            upper_var.get(),
            lower_var.get(),
            digits_var.get(),
            symbols_var.get()
        )
        if password is None:
            messagebox.showerror("Error", "Select at least one option!")
            return
        
        password_var.set(password)
        check_strength(password)

        # Button glow effect
        gen_btn.config(bg="#66BB6A")
        root.after(200, lambda: gen_btn.config(bg="#4CAF50"))

    except ValueError:
        messagebox.showerror("Error", "Invalid length selected.")

# ------------------- Copy Password -------------------
def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# ------------------- Show / Hide Password -------------------
def toggle_password():
    if password_entry.cget("show") == "":
        password_entry.config(show="*")
        toggle_btn.config(text="Show")
    else:
        password_entry.config(show="")
        toggle_btn.config(text="Hide")

# ------------------- UI Setup -------------------
root = tk.Tk()
root.title("Password Generator")
root.geometry("500x500")

# Variables
length_var = tk.StringVar(value="12")
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)
password_var = tk.StringVar()

# Title
tk.Label(root, text="🔐 Password Generator ", font=("Arial", 18, "bold")).pack(pady=10)

# Length Option
tk.Label(root, text="Select Password Length :", font=("Arial", 12)).pack()
length_choices = ["6", "8", "12", "16", "20", "24", "32", "64"]
tk.OptionMenu(root, length_var, *length_choices).pack(pady=5)

# Character Options
char_frame = tk.LabelFrame(root, text="Character Types", font=("Arial", 12, "bold"), padx=10, pady=5)
char_frame.pack(pady=10)

tk.Checkbutton(char_frame, text="Capital Letters (A-Z)", variable=upper_var).pack(anchor="w")
tk.Checkbutton(char_frame, text="Small Letters (a-z)", variable=lower_var).pack(anchor="w")
tk.Checkbutton(char_frame, text="Numbers (0-9)", variable=digits_var).pack(anchor="w")
tk.Checkbutton(char_frame, text="Symbols", variable=symbols_var).pack(anchor="w")

# Generate Button
gen_btn = tk.Button(root, text="Generate Password", command=on_generate, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white")
gen_btn.pack(pady=10)

# Password Display Frame
frame = tk.Frame(root)
frame.pack()
password_entry = tk.Entry(frame, textvariable=password_var, font=("Arial", 14), width=25)
password_entry.pack(side="left")
toggle_btn = tk.Button(frame, text=" Show", command=toggle_password)
toggle_btn.pack(side="left", padx=5)

# Strength Label
strength_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
strength_label.pack(pady=5)

# Copy Button
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, font=("Arial", 12), bg="#2196F3", fg="white").pack(pady=5)

# Bind Enter key to Generate
root.bind("<Return>", on_generate)

tk.Label(root, text="(Uses cryptographically secure generator)", font=("Arial", 10, "italic")).pack(pady=2)

root.mainloop()
