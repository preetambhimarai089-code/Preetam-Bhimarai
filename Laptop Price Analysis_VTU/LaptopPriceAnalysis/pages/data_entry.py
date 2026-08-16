# ─────────────────────────────────────────────
#  pages/data_entry.py  –  Left: Form | Right: Records Table
# ─────────────────────────────────────────────
import tkinter as tk
from tkinter import ttk
from utils.db import insert_laptop, fetch_all_laptops
from config import (CLR_BG, CLR_SURFACE, CLR_CARD, CLR_ACCENT,
                    CLR_DANGER, CLR_SUCCESS, CLR_TEXT, CLR_MUTED, CLR_BORDER)

FIELDS = [
    ("Company",             "text",   None),
    ("Product",             "text",   None),
    ("TypeName",            "combo",  ["Notebook", "Ultrabook", "Gaming",
                                       "2 in 1 Convertible", "Workstation", "Netbook"]),
    ("Inches",              "text",   None),
    ("ScreenResolution",    "text",   None),
    ("CPU_Company",         "combo",  ["Intel", "AMD", "Samsung"]),
    ("CPU_Type",            "text",   None),
    ("CPU_Frequency (GHz)", "text",   None),
    ("RAM (GB)",            "combo",  ["2", "4", "6", "8", "12", "16", "32", "64"]),
    ("Memory",              "text",   None),
    ("GPU_Company",         "combo",  ["Intel", "Nvidia", "AMD"]),
    ("GPU_Type",            "text",   None),
    ("OpSys",               "combo",  ["Windows 10", "Windows 10 S", "macOS", "Mac OS X",
                                       "Linux", "Chrome OS", "No OS", "Android"]),
    ("Weight (kg)",         "text",   None),
    ("Price (Euro)",        "text",   None),
]

COLUMNS = ["Company", "Product", "TypeName", "Inches", "ScreenResolution",
           "CPU_Company", "CPU_Type", "CPU_Frequency (GHz)", "RAM (GB)",
           "Memory", "GPU_Company", "GPU_Type", "OpSys", "Weight (kg)", "Price (Euro)"]


class DataEntryPage(tk.Frame):
    def __init__(self, parent, navigate_cb, get_user_cb, **kwargs):
        super().__init__(parent, bg=CLR_BG, **kwargs)
        self.navigate_cb = navigate_cb
        self.get_user_cb = get_user_cb
        self._all_rows   = []
        self._sort_rev   = {}
        self.entries     = {}
        self._build()

    def _build(self):
        # ── Auth gate ──────────────────────────
        self.gate = tk.Frame(self, bg=CLR_BG)
        self.gate.place(relx=0, rely=0, relwidth=1, relheight=1)
        tk.Label(self.gate, text="🔒", bg=CLR_BG, fg=CLR_ACCENT,
                 font=("Segoe UI", 48)).place(relx=0.5, rely=0.38, anchor="center")
        tk.Label(self.gate, text="Sign in to add & view laptop records",
                 bg=CLR_BG, fg=CLR_TEXT,
                 font=("Segoe UI", 18, "bold")).place(relx=0.5, rely=0.47, anchor="center")
        tk.Button(self.gate, text="  Sign In  ", bg=CLR_ACCENT, fg="white",
                  font=("Segoe UI", 12, "bold"), relief=tk.FLAT, cursor="hand2",
                  pady=8, command=lambda: self.navigate_cb("signin")
                  ).place(relx=0.5, rely=0.55, anchor="center")

        # ── Main content ───────────────────────
        self.main = tk.Frame(self, bg=CLR_BG)

        # Page header
        hdr = tk.Frame(self.main, bg=CLR_SURFACE, pady=14)
        hdr.pack(fill=tk.X)
        tk.Label(hdr, text="💻  Laptop Data Management", bg=CLR_SURFACE,
                 fg=CLR_ACCENT, font=("Segoe UI", 18, "bold")).pack(side=tk.LEFT, padx=24)

        # ── Two-panel body ─────────────────────
        body = tk.Frame(self.main, bg=CLR_BG)
        body.pack(fill=tk.BOTH, expand=True)

        # LEFT panel – Add Record
        left = tk.Frame(body, bg=CLR_BG, width=420)
        left.pack(side=tk.LEFT, fill=tk.BOTH, padx=(16, 8), pady=12)
        left.pack_propagate(False)
        self._build_form(left)

        # Vertical divider
        tk.Frame(body, bg=CLR_BORDER, width=2).pack(side=tk.LEFT, fill=tk.Y, pady=12)

        # RIGHT panel – Records Table
        right = tk.Frame(body, bg=CLR_BG)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(8, 16), pady=12)
        self._build_table(right)

    # ── LEFT: Add Record Form ──────────────────
    def _build_form(self, parent):
        tk.Label(parent, text="➕  Add New Record", bg=CLR_BG,
                 fg=CLR_ACCENT, font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 8))

        # Scrollable fields
        canvas = tk.Canvas(parent, bg=CLR_BG, highlightthickness=0)
        vsb = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        inner = tk.Frame(canvas, bg=CLR_BG)
        win = canvas.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>",
            lambda e: canvas.itemconfig(win, width=e.width))
        canvas.bind("<MouseWheel>",
            lambda e: canvas.yview_scroll(-1*(e.delta//120), "units"))

        # Fields
        for col, kind, options in FIELDS:
            cell = tk.Frame(inner, bg=CLR_CARD, padx=12, pady=10,
                            highlightbackground=CLR_BORDER, highlightthickness=1)
            cell.pack(fill=tk.X, pady=4)

            tk.Label(cell, text=col, bg=CLR_CARD, fg=CLR_MUTED,
                     font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)

            if kind == "text":
                ent = tk.Entry(cell, bg=CLR_BG, fg=CLR_TEXT,
                               insertbackground=CLR_TEXT,
                               font=("Segoe UI", 11), relief=tk.FLAT,
                               highlightbackground=CLR_BORDER, highlightthickness=1)
                ent.pack(fill=tk.X, ipady=5, pady=(3, 0))
                self.entries[col] = ent
            else:
                var = tk.StringVar(value=options[0])
                combo = tk.OptionMenu(cell, var, *options)
                combo.config(bg=CLR_BG, fg=CLR_TEXT, font=("Segoe UI", 10),
                             relief=tk.FLAT, highlightthickness=1,
                             highlightbackground=CLR_BORDER,
                             activebackground=CLR_ACCENT, activeforeground="white", bd=0)
                combo["menu"].config(bg=CLR_CARD, fg=CLR_TEXT, font=("Segoe UI", 10))
                combo.pack(fill=tk.X, pady=(3, 0))
                self.entries[col] = var

        # Status + buttons at bottom of fields
        self.status_label = tk.Label(inner, text="", bg=CLR_BG,
                                     fg=CLR_SUCCESS, font=("Segoe UI", 10),
                                     wraplength=360, justify=tk.LEFT)
        self.status_label.pack(fill=tk.X, pady=(8, 2))

        btn_row = tk.Frame(inner, bg=CLR_BG)
        btn_row.pack(fill=tk.X, pady=(0, 8))
        tk.Button(btn_row, text="  💾 Save Record  ", bg=CLR_ACCENT, fg="white",
                  font=("Segoe UI", 11, "bold"), relief=tk.FLAT, cursor="hand2",
                  pady=8, command=self._submit).pack(side=tk.LEFT, padx=(0, 8))
        tk.Button(btn_row, text="Clear", bg=CLR_CARD, fg=CLR_MUTED,
                  font=("Segoe UI", 10), relief=tk.FLAT, cursor="hand2",
                  pady=8, padx=10, command=self._clear).pack(side=tk.LEFT)

    # ── RIGHT: Records Table ───────────────────
    def _build_table(self, parent):
        # Table header
        th = tk.Frame(parent, bg=CLR_BG)
        th.pack(fill=tk.X, pady=(0, 8))
        tk.Label(th, text="📋  All Records", bg=CLR_BG,
                 fg=CLR_ACCENT, font=("Segoe UI", 14, "bold")).pack(side=tk.LEFT)
        self.rec_count = tk.Label(th, text="", bg=CLR_BG,
                                  fg=CLR_MUTED, font=("Segoe UI", 10))
        self.rec_count.pack(side=tk.LEFT, padx=8)
        tk.Button(th, text="⟳ Refresh", bg=CLR_ACCENT, fg="white",
                  font=("Segoe UI", 9, "bold"), relief=tk.FLAT, cursor="hand2",
                  padx=8, pady=4, command=self._load_table).pack(side=tk.RIGHT)

        # Search
        sf = tk.Frame(parent, bg=CLR_BG)
        sf.pack(fill=tk.X, pady=(0, 6))
        tk.Label(sf, text="🔍", bg=CLR_BG, fg=CLR_MUTED,
                 font=("Segoe UI", 11)).pack(side=tk.LEFT, padx=(0, 4))
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self._filter_table())
        tk.Entry(sf, textvariable=self.search_var, bg=CLR_CARD, fg=CLR_TEXT,
                 insertbackground=CLR_TEXT, font=("Segoe UI", 10), relief=tk.FLAT,
                 highlightbackground=CLR_BORDER, highlightthickness=1
                 ).pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5)

        # Treeview
        tree_frame = tk.Frame(parent, bg=CLR_BG)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        style = ttk.Style()
        style.configure("R.Treeview",
                        background=CLR_CARD, foreground=CLR_TEXT,
                        fieldbackground=CLR_CARD, rowheight=25,
                        font=("Segoe UI", 9))
        style.configure("R.Treeview.Heading",
                        background=CLR_SURFACE, foreground=CLR_ACCENT,
                        font=("Segoe UI", 9, "bold"), relief="flat")
        style.map("R.Treeview",
                  background=[("selected", CLR_ACCENT)],
                  foreground=[("selected", "white")])

        vsb2 = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb2 = ttk.Scrollbar(tree_frame, orient="horizontal")

        self.tree = ttk.Treeview(tree_frame, columns=COLUMNS, show="headings",
                                 style="R.Treeview",
                                 yscrollcommand=vsb2.set,
                                 xscrollcommand=hsb2.set)
        vsb2.config(command=self.tree.yview)
        hsb2.config(command=self.tree.xview)

        for col in COLUMNS:
            self.tree.heading(col, text=col,
                              command=lambda c=col: self._sort_col(c))
            self.tree.column(col, width=110, minwidth=70, anchor="w")

        vsb2.pack(side=tk.RIGHT, fill=tk.Y)
        hsb2.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(fill=tk.BOTH, expand=True)

        self.tree.tag_configure("odd",  background=CLR_CARD)
        self.tree.tag_configure("even", background="#181B28")

    # ── Form logic ─────────────────────────────
    def _submit(self):
        data = {}
        for col, kind, _ in FIELDS:
            val = (self.entries[col].get().strip() if kind == "text"
                   else self.entries[col].get())
            if not val:
                self.status_label.config(text=f"⚠ '{col}' is required.", fg=CLR_DANGER)
                return
            try:
                if col in ("Inches", "CPU_Frequency (GHz)", "Weight (kg)", "Price (Euro)"):
                    val = float(val)
                elif col == "RAM (GB)":
                    val = int(val)
            except ValueError:
                self.status_label.config(text=f"⚠ '{col}' must be numeric.", fg=CLR_DANGER)
                return
            data[col] = val
        try:
            insert_laptop(data)
            self.status_label.config(text="✅ Record saved!", fg=CLR_SUCCESS)
            self._clear()
            self._load_table()
        except Exception as ex:
            self.status_label.config(text=f"Error: {str(ex)}", fg=CLR_DANGER)

    def _clear(self):
        for col, kind, options in FIELDS:
            if kind == "text":
                self.entries[col].delete(0, tk.END)
            else:
                self.entries[col].set(options[0])
        self.status_label.config(text="")

    # ── Table logic ────────────────────────────
    def _load_table(self):
        self.rec_count.config(text="Loading...")
        try:
            df = fetch_all_laptops()
            cols_present = [c for c in COLUMNS if c in df.columns]
            self._all_rows = df[cols_present].fillna("").values.tolist()
            self._render_rows(self._all_rows)
            self.rec_count.config(text=f"({len(self._all_rows):,} records)")
        except Exception as ex:
            self.rec_count.config(text=f"Error: {str(ex)}")

    def _render_rows(self, rows):
        self.tree.delete(*self.tree.get_children())
        for i, row in enumerate(rows):
            tag = "even" if i % 2 == 0 else "odd"
            self.tree.insert("", tk.END, values=[str(v) for v in row], tags=(tag,))

    def _filter_table(self):
        q = self.search_var.get().lower()
        filtered = [r for r in self._all_rows
                    if any(q in str(v).lower() for v in r)] if q else self._all_rows
        self._render_rows(filtered)

    def _sort_col(self, col):
        if col not in COLUMNS:
            return
        idx = COLUMNS.index(col)
        rev = self._sort_rev.get(col, False)
        self._all_rows.sort(key=lambda r: str(r[idx]).lower(), reverse=rev)
        self._sort_rev[col] = not rev
        self._render_rows(self._all_rows)

    # ── Auth show/hide ─────────────────────────
    def on_show(self):
        if self.get_user_cb():
            self.gate.place_forget()
            self.main.pack(fill=tk.BOTH, expand=True)
            if not self._all_rows:
                self._load_table()
        else:
            self.main.pack_forget()
            self.gate.place(relx=0, rely=0, relwidth=1, relheight=1)
