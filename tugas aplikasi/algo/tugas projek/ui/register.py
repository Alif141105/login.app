import tkinter as tk
from tkinter import ttk, messagebox
import json

class Register(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Register Akun")
        self.geometry("400x350")
        self.configure(bg="#1F2A38")

        # ===== STYLE =====
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("Reg.TFrame", background="#1F2A38")
        style.configure("Reg.TLabel", background="#1F2A38", foreground="white")
        style.configure("Reg.TEntry", padding=8)
        style.configure("Reg.TButton", padding=10)

        # ===== CARD =====
        card = ttk.Frame(self, style="Reg.TFrame", padding=30)
        card.pack(expand=True)

        ttk.Label(card, text="REGISTER", style="Reg.TLabel",
                  font=("Segoe UI", 16, "bold")).pack(pady=15)

        ttk.Label(card, text="Username", style="Reg.TLabel").pack(anchor="w")
        self.username = ttk.Entry(card, style="Reg.TEntry")
        self.username.pack(fill="x", pady=5)

        ttk.Label(card, text="Password", style="Reg.TLabel").pack(anchor="w")
        self.password = ttk.Entry(card, show="*", style="Reg.TEntry")
        self.password.pack(fill="x", pady=5)

        ttk.Button(card, text="Daftar", style="Reg.TButton",
                   command=self.register).pack(pady=20)

    def register(self):
        user = self.username.get().strip()
        pw = self.password.get().strip()

        if not user or not pw:
            messagebox.showwarning("Register", "Username dan password wajib diisi")
            return

        try:
            with open("users.json", "r") as f:
                users = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            users = []

        for u in users:
            if u["username"] == user:
                messagebox.showerror("Register", "Username sudah terdaftar")
                return

        users.append({
            "username": user,
            "password": pw
        })

        with open("users.json", "w") as f:
            json.dump(users, f, indent=2)

        messagebox.showinfo("Register", "Akun berhasil dibuat")
        self.destroy()

