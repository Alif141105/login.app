import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from services.student_manager import StudentManager
from models.student import Student
from datetime import datetime

# ===================== GUI APPLICATION =====================
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("DATA MAHASISWA")
        self.geometry("900x600")

        self.manager = StudentManager()
        self.selected = None
        self.tooltip = None
        self.data_path = "students.json"

        # ===== STYLE =====
        style = ttk.Style(self)
        style.theme_use("clam")

        bg = "#C5D1EE"
        card = "#ffffff"
        accent = "#88d5f1"
        fg = "black"

        self.configure(bg=bg)

        style.configure("TFrame", background=bg)
        style.configure("TLabel", background=bg, foreground=fg)
        style.configure("TEntry", fieldbackground=card, foreground=fg)
        style.configure("TButton", background=card, foreground=fg, padding=6)
        style.configure("Primary.TButton", background="#FEFEFE", foreground="black")
        style.configure("Danger.TButton", background="#dc2626", foreground="white")

        style.configure(
            "Treeview",
            background=card,
            fieldbackground=card,
            foreground=fg,
            rowheight=28
        )
        style.map("Treeview", background=[("selected", accent)])
        style.configure("Treeview.Heading", background="#E3DFDF", foreground="black")

        self.build_ui()
        try:
            self.manager.load(self.data_path)
            self.refresh()
        except FileNotFoundError:
            pass
        self.table.bind("<MouseWheel>", self.on_mousewheel)
        
    def on_mousewheel(self, event):
        self.table.yview_scroll(int(-1 * (event.delta / 120)), "units")


    def build_ui(self):
            # ===== TITLE =====
        title = ttk.Label(
            self,
            text="Manajemen Data Mahasiswa",
            font=("Segoe UI", 18, "bold"),
            anchor="center"
        )
        title.pack(pady=(10, 15))

        # ===== FORM =====
        form = ttk.Frame(self, padding=15)
        form.pack(fill=tk.X)

        labels = ["Nama", "NIM", "Jurusan", "Email"]
        self.entries = []

        for i, lbl in enumerate(labels):
            ttk.Label(form, text=lbl).grid(row=i, column=0, pady=4, sticky=tk.W)
            e = ttk.Entry(form, width=35)
            e.grid(row=i, column=1, pady=4)
            self.entries.append(e)

        # ===== CRUD BUTTON =====
        btns = ttk.Frame(self)
        btns.pack(pady=8)

        ttk.Button(btns, text="Tambah", style="Primary.TButton", command=self.add)\
            .pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Update", style="Primary.TButton", command=self.update)\
            .pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Hapus", style="Danger.TButton", command=self.delete)\
            .pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Simpan", style="Primary.TButton", command=self.save)\
            .pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Load", style="Primary.TButton", command=self.load)\
            .pack(side=tk.LEFT, padx=4)

        # ===== SEARCH & SORT =====
        util = ttk.Frame(self)
        util.pack(pady=6)

        ttk.Label(util, text="Pencarian").grid(row=0, column=0, padx=4)
        self.search_entry = ttk.Entry(util, width=18)
        self.search_entry.grid(row=0, column=1, padx=4)

        self.search_var = tk.StringVar()
        ttk.Combobox(
            util,
            textvariable=self.search_var,
            values=["Linear Search", "Sequential Search", "Binary Search"],
            state="readonly",
            width=18
        ).grid(row=0, column=2, padx=4)

        self.search_field = tk.StringVar()
        ttk.Combobox(
            util,
            textvariable=self.search_field,
            values=["NIM", "Nama"],
            state="readonly",
            width=12
        ).grid(row=0, column=3, padx=4)



        ttk.Button(util, text="Cari", style="Primary.TButton",
                   command=self.search_data).grid(row=5, column=1, padx=6)

        ttk.Label(util, text="Pengurutan").grid(row=0, column=4, padx=12)
        self.sort_var = tk.StringVar()
        ttk.Combobox(
            util,
            textvariable=self.sort_var,
            values=["Insertion Sort", "Merge Sort"],
            state="readonly",
            width=18
        ).grid(row=0, column=5)

        self.sort_field = tk.StringVar()
        ttk.Combobox(
            util,
            textvariable=self.sort_field,
            values=["NIM", "Nama"],
            state="readonly",
            width=12
        ).grid(row=0, column=6, padx=4)

        self.sort_order = tk.StringVar()
        ttk.Combobox(
            util,
            textvariable=self.sort_order,
            values=["Ascending", "Descending"],
            state="readonly",
            width=12
        ).grid(row=0, column=7, padx=4)

        ttk.Button(
            util,
            text="Urutkan",
            style="Primary.TButton",
            command=self.sort_data
        ).grid(row=5, column=5, padx=6)
      
        self.sort_var = tk.StringVar()
        ttk.Combobox(
            util,
            textvariable=self.sort_var,
            values=["Insertion Sort", "Merge Sort"],
            state="readonly",
            width=18
        ).grid(row=0, column=5)
        
        # ===== TABLE =====
        # ===== TABLE WITH SCROLLBAR =====
        table_frame = ttk.Frame(self)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        cols = ("no", "nim", "name", "email", "jurusan")
        self.table = ttk.Treeview(
            table_frame,
            columns=cols,
            show="headings"
        )

        # Scrollbar vertikal
        scroll_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )
        self.table.configure(yscrollcommand=scroll_y.set)

        # Heading & kolom
        self.table.heading("no", text="NO")
        self.table.column("no", width=50, anchor="center")

        self.table.heading("nim", text="NIM")
        self.table.heading("name", text="NAMA")
        self.table.heading("email", text="EMAIL")
        self.table.heading("jurusan", text="JURUSAN")

        # Layout
        self.table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        # Event
        self.table.bind("<<TreeviewSelect>>", self.select_row)

        self.table.bind("<<TreeviewSelect>>", self.select_row)
        self.bind("<Button-1>", lambda e: self.hide_tooltip())


    # ===== CORE FUNCTIONS =====
    def refresh(self):
        self.table.delete(*self.table.get_children())
        for i, s in enumerate(self.manager.students, start=1):
            self.table.insert(
                "",
                "end",
                iid=i-1,
                values=(i, s.nim, s.name, s.email, s.jurusan)
            )


    def time_ago(self, past_time):
        diff = datetime.now() - past_time
        seconds = int(diff.total_seconds())

        if seconds < 60:
            return f"{seconds} detik lalu"
        elif seconds < 3600:
            return f"{seconds // 60} menit lalu"
        else:
            return f"{seconds // 3600} jam lalu"
        
    def show_tooltip(self, text, x, y):
        self.hide_tooltip()

        self.tooltip = tk.Toplevel(self)
        self.tooltip.overrideredirect(True)
        self.tooltip.geometry(f"+{x+10}+{y+10}")

        label = tk.Label(
            self.tooltip,
            text=text,
            bg="#ffffe0",
            fg="black",
            font=("Segoe UI", 9, "italic"),
            relief="solid",
            borderwidth=1,
            padx=6,
            pady=3
        )
        label.pack()

    def hide_tooltip(self):
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None

        
    def clear_entries(self):
        for e in self.entries:
            e.delete(0, tk.END)

    def add(self):
        try:
            nama, nim, jurusan, email = [e.get() for e in self.entries]
            s = Student(nim, nama, email, jurusan)
            self.manager.add(s)
            self.manager.save(self.data_path)
            self.refresh()
            self.clear_entries()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        if self.selected is not None:
            try:
                nama, nim, jurusan, email = [e.get() for e in self.entries]
                s = Student(nim, nama, email, jurusan)
                self.manager.update(self.selected, s)
                self.manager.save(self.data_path)

                self.refresh()
                self.clear_entries()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def delete(self):
        if self.selected is not None:
            self.manager.delete(self.selected)
            self.manager.save(self.data_path)
            self.refresh()

    def save(self):
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if path:
            self.manager.save(path)

    def load(self):
        path = filedialog.askopenfilename()
        if path:
            self.manager.load(path)
            self.refresh()

    def select_row(self, e):
        self.hide_tooltip()

        item = self.table.selection()
        if not item:
            return

        self.selected = int(item[0])
        s = self.manager.students[self.selected]

    # isi form
        for entry, val in zip(
            self.entries,
            [s.name, s.nim, s.jurusan, s.email]
        ):
            entry.delete(0, tk.END)
            entry.insert(0, val)

        # posisi kursor
        x = self.winfo_pointerx()
        y = self.winfo_pointery()

    # tampilkan waktu dekat kursor
        self.show_tooltip(
            f"Ditambahkan {self.time_ago(s.created_at)}",
            x,
            y
        )

    def search_data(self):
        try:

            key = self.search_entry.get()
            algo = self.search_var.get()
            field = self.search_field.get()

            if not key or not algo or not field:
                messagebox.showwarning("Peringatan", "Lengkapi opsi pencarian")
                return

    # Validasi kombinasi algoritma & field
            if algo == "Sequential Search" and field != "Nama":
                messagebox.showwarning(
                "Peringatan",
                    "Sequential Search hanya untuk Nama"
                )
                return

            if algo in ("Linear Search", "Binary Search") and field != "NIM":
                messagebox.showwarning(
                    "Peringatan",
                    "Linear/Binary Search hanya untuk NIM"
                )
                return

    # Jalankan algoritma
            if algo == "Linear Search":
                result = self.manager.linear_search(key)

            elif algo == "Sequential Search":
                result = self.manager.sequential_search(key)

            else:  # Binary Search
                idx = self.manager.binary_search(key)
                result = [idx] if idx is not None else []

    # Tampilkan hasil
            if result:
                no = result[0] + 1   # nomor tampil di tabel
                self.table.selection_set(result[0])
                self.table.see(result[0])
                messagebox.showinfo(
                    "Hasil",
                    f"Data ditemukan di nomor: {no}"
                )
            else:
                messagebox.showinfo("Hasil", "Data tidak ditemukan")
        finally:
            self.search_entry.delete(0, tk.END)

            self.search_entry.focus()

    def sort_data(self):
        algo = self.sort_var.get()
        field = self.sort_field.get()
        order = self.sort_order.get()

        if not algo or not field or not order:
            messagebox(
                "Peringatan",
                "Pilih algoritma, field, dan urutan"
            )
            return

        reverse = order == "Descending"

        if algo == "Insertion Sort":
            self.manager.insertion_sort(key=field, reverse=reverse)
        elif algo == "Merge Sort":
            self.manager.merge_sort(key=field, reverse=reverse)
        self.refresh()
