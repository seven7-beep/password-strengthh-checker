import tkinter as tk

def check_password_strength(password):
    if len(password) < 8:
        return "Weak"
    if not any(char.islower() for char in password):
        return "Weak"
    if not any(char.isupper() for char in password):
        return "Weak"
    if not any(char.isdigit() for char in password):
        return "Weak"
    if not any(char in "@!#$%^&*()_+-=" for char in password):
        return "Weak"
    return "Strong"

def check():
    password = entry.get()
    strength = check_password_strength(password)
    result_label.config(text=f"Password Strength: {strength}")

# GUI setup
root = tk.Tk()
root.title("Password Checker")
root.geometry("800x600")

tk.Label(root, text="Create a Password:").pack(pady=8)
entry = tk.Entry(root, show="*")
entry.pack(pady=5)

tk.Button(root, text="ENTER ", command=check).pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()