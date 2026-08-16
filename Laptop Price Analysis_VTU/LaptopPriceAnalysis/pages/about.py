# ─────────────────────────────────────────────
#  pages/about.py  –  About page
# ─────────────────────────────────────────────
import tkinter as tk
from config import (CLR_BG, CLR_SURFACE, CLR_CARD, CLR_ACCENT, CLR_ACCENT2,
                    CLR_ACCENT3, CLR_TEXT, CLR_MUTED, CLR_BORDER)


class AboutPage(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=CLR_BG, **kwargs)
        self._build()

    def _build(self):
        # Header
        hdr = tk.Frame(self, bg=CLR_SURFACE, pady=30)
        hdr.pack(fill=tk.X)
        tk.Label(hdr, text="About This Project", bg=CLR_SURFACE,
                 fg=CLR_ACCENT, font=("Segoe UI", 32, "bold")).pack()
        tk.Label(hdr, text="Laptop Price Analysis — Desktop Application",
                 bg=CLR_SURFACE, fg=CLR_MUTED, font=("Segoe UI", 13)).pack()

        # Main content
        content = tk.Frame(self, bg=CLR_BG)
        content.pack(fill=tk.BOTH, expand=True, padx=60, pady=30)

        left = tk.Frame(content, bg=CLR_BG)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 20))

        right = tk.Frame(content, bg=CLR_BG)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Project overview
        self._section(left, "📋 Project Overview",
                      "This application is a full-stack desktop tool built with Python Tkinter.\n"
                      "It connects to a Microsoft SQL Server Express database to store,\n"
                      "retrieve, and analyse laptop pricing data across multiple brands,\n"
                      "specifications, and operating systems.\n\n"
                      "Users must register and sign in before they can add new laptop records.\n"
                      "The Analyse page provides interactive charts and KPI metrics derived\n"
                      "from the live database with advanced filtering capabilities.")

        self._section(left, "🛠️ Technology Stack",
                      "• Python 3.10+\n"
                      "• Tkinter  – GUI framework\n"
                      "• pyodbc   – SQL Server connectivity\n"
                      "• pandas   – Data manipulation\n"
                      "• matplotlib – Chart rendering\n"
                      "• bcrypt   – Password hashing")

        # Dataset columns
        self._section(right, "📦 Dataset Columns",
                      "Company · Product · TypeName · Inches\n"
                      "ScreenResolution · CPU_Company · CPU_Type\n"
                      "CPU_Frequency (GHz) · RAM (GB)\n"
                      "Memory · GPU_Company · GPU_Type\n"
                      "OpSys · Weight (kg) · Price (Euro)")

        self._section(right, "🔐 Authentication",
                      "Passwords are hashed with bcrypt before being\n"
                      "stored in the SQL Server Users table.\n"
                      "Only authenticated users can insert new records.\n"
                      "Session is maintained for the lifetime of the app window.")

        self._section(right, "📊 Charts Available",
                      "1. Price by Company (Bar Chart)\n"
                      "2. GPU Company Distribution (Pie Chart)\n"
                      "3. CPU Company Distribution (Pie Chart)\n"
                      "4. RAM Distribution (Bar Chart)\n"
                      "5. Price vs Weight (Scatter Plot)\n"
                      "6. OS Distribution (Donut Chart)\n"
                      "7. Laptop Type Breakdown (Horizontal Bar)")

    def _section(self, parent, title, body):
        card = tk.Frame(parent, bg=CLR_CARD, padx=22, pady=18,
                        highlightbackground=CLR_BORDER, highlightthickness=1)
        card.pack(fill=tk.X, pady=(0, 16))
        tk.Label(card, text=title, bg=CLR_CARD, fg=CLR_ACCENT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w")
        tk.Frame(card, bg=CLR_BORDER, height=1).pack(fill=tk.X, pady=6)
        tk.Label(card, text=body, bg=CLR_CARD, fg=CLR_TEXT,
                 font=("Segoe UI", 10), justify=tk.LEFT).pack(anchor="w")

    def on_show(self):
        pass
