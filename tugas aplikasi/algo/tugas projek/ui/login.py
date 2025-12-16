import tkinter as tk
from tkinter import ttk, messagebox
from ui.app import App
from PIL import Image, ImageTk, ImageEnhance
import os
import json

def draw_gradient(canvas, color1, color2, width, height):
    r1, g1, b1 = canvas.winfo_rgb(color1)
    r2, g2, b2 = canvas.winfo_rgb(color2)

    for i in range(height):
        r = int(r1 + (r2 - r1) * i / height)
        g = int(g1 + (g2 - g1) * i / height)
        b = int(b1 + (b2 - b1) * i / height)
        canvas.create_line(
            0, i, width, i,
            fill=f"#{r//256:02x}{g//256:02x}{b//256:02x}"
        )

class Login(tk.Tk):
    def __init__(self):
        super().__init__()

        # ===== WINDOW =====
        self.title("Login Sistem")
        self.minsize(900, 600)
        # ===== CANVAS BACKGROUND =====
        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.canvas.grid(row=0, column=0, sticky="nsew")

        self.update_idletasks()

        w = self.winfo_width()
        h = self.winfo_height()
        # ===== BACKGROUND IMAGE (SAMAR) =====

        BASE_DIR = os.path.dirname(__file__)
        img_path = os.path.join(BASE_DIR, "campus.jpeg")

        img = Image.open(img_path)

        img = img.resize((w, h), Image.LANCZOS)

        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(0.80)   # semakin kecil = semakin samar

        self.bg_image = ImageTk.PhotoImage(img)
        self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")
        # ===== LOGO KAMPUS (KANAN ATAS) =====
        logo_path = os.path.join(os.path.dirname(__file__), "logo.png")

        logo_img = Image.open(logo_path)
        logo_img = logo_img.resize((90, 90), Image.LANCZOS)  # ubah ukuran sesuai kebutuhan

        self.logo_image = ImageTk.PhotoImage(logo_img)

        self.canvas.create_image(
            self.winfo_width() - 20,
            20,
            image=self.logo_image,
            anchor="ne"
        )

        self.canvas.create_rectangle(
        0, 0, w, h,
        fill="black",
        stipple="gray50"
    )

        self.bind("<Return>", lambda e: self.auth("login"))

        # ===== STYLE =====
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("Card.TFrame", background="#405DA0")
        style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), background="#405DA0")
        style.configure("TLabel", font=("Segoe UI", 11), background="#405DA0")
        style.configure("TEntry", padding=8, font=("Segoe UI", 11))
        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 11, "bold"),
            padding=10
        )

        # ===== GRID KONFIG (RESPONSIVE) =====
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # ===== CARD =====
        card = ttk.Frame(self.canvas, style="Card.TFrame", padding=40)
        self.canvas.create_window(
            w // 2,
            h // 2,
            window=card
        )
        style.configure("Card.TFrame", background="#1F2A38")
        style.configure("Title.TLabel", background="#1F2A38", foreground="white")
        style.configure("TLabel", background="#1F2A38", foreground="#EAEAEA")

        card.grid_columnconfigure(0, weight=1)
        card.grid_columnconfigure(1, weight=2)

        # ===== TITLE =====
        ttk.Label(card, text="LOGIN APLIKASI", style="Title.TLabel") \
            .grid(row=0, column=0, columnspan=2, pady=(0, 30))

        # ===== FORM =====
        ttk.Label(card, text="Username").grid(row=1, column=0, sticky="w", pady=12)
        self.username = ttk.Entry(card)
        self.username.grid(row=1, column=1, sticky="ew", pady=12)

        ttk.Label(card, text="Password").grid(row=2, column=0, sticky="w", pady=12)
        self.password = ttk.Entry(card, show="*")
        self.password.grid(row=2, column=1, sticky="ew", pady=12)

        # ===== BUTTON =====

        ttk.Button(
            card,
            text="LOGIN",
            style="Primary.TButton",
            command=lambda: self.auth("login")
        ).grid(row=3, column=0, pady=35, sticky="ew")

        ttk.Button(
            card,
            text="REGISTER",
            style="Primary.TButton",
            command=self.open_register
        ).grid(row=3, column=1, pady=35, sticky="ew")

        # autofocus
        self.username.focus()

    def auth(self, mode):
        user = self.username.get().strip()
        pw = self.password.get().strip()

        if not user or not pw:
            messagebox.showwarning("Info", "Username dan password wajib diisi")
            return

    # baca data user
        try:
            with open("users.json", "r") as f:
                users = json.load(f)
            if not isinstance(users, list):
                users = []
        except (FileNotFoundError, json.JSONDecodeError):
            users = []


    # ===== REGISTER =====
        if mode == "register":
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

            messagebox.showinfo("Register", "Registrasi berhasil, silakan login")
            self.username.delete(0, tk.END)
            self.password.delete(0, tk.END)
            self.username.focus()
            return

    # ===== LOGIN =====
        for u in users:
            if u["username"] == user and u["password"] == pw:
                messagebox.showinfo("Login", "Login berhasil")
                self.destroy()
                App().mainloop()
                return

        messagebox.showerror("Login", "Username atau password salah")

    def open_register(self):
        from ui.register import Register
        Register(self)

