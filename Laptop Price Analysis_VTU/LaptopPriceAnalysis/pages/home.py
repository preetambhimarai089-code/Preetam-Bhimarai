# ─────────────────────────────────────────────
#  pages/home.py  –  Home / landing page
# ─────────────────────────────────────────────
import tkinter as tk
from config import (CLR_BG, CLR_SURFACE, CLR_ACCENT, CLR_ACCENT2,
                    CLR_ACCENT3, CLR_TEXT, CLR_MUTED, CLR_CARD, CLR_BORDER)


class HomePage(tk.Frame):
    def __init__(self, parent, navigate_cb, get_user_cb, **kwargs):
        super().__init__(parent, bg=CLR_BG, **kwargs)
        self.navigate_cb = navigate_cb
        self.get_user_cb = get_user_cb
        self._build()

    def _build(self):
        # Hero section
        hero = tk.Frame(self, bg=CLR_BG)
        hero.pack(fill=tk.X, padx=60, pady=(60, 20))

        tk.Label(hero, text="Laptop Price", bg=CLR_BG, fg=CLR_TEXT,
                 font=("Segoe UI", 48, "bold")).pack(anchor="w")
        tk.Label(hero, text="Analysis Platform", bg=CLR_BG, fg=CLR_ACCENT,
                 font=("Segoe UI", 48, "bold")).pack(anchor="w")
        tk.Label(hero,
                 text="Explore, filter and visualise laptop market data.\n"
                      "Sign in to contribute new records to the database.",
                 bg=CLR_BG, fg=CLR_MUTED, font=("Segoe UI", 14),
                 justify=tk.LEFT).pack(anchor="w", pady=(12, 0))

        # CTA buttons
        btn_row = tk.Frame(hero, bg=CLR_BG)
        btn_row.pack(anchor="w", pady=24)

        tk.Button(btn_row, text="  📊  Go to Analyse  ",
                  bg=CLR_ACCENT, fg="white", font=("Segoe UI", 12, "bold"),
                  relief=tk.FLAT, cursor="hand2", padx=6, pady=10,
                  command=lambda: self.navigate_cb("analyse")
                  ).pack(side=tk.LEFT, padx=(0, 12))

        tk.Button(btn_row, text="  ➕  Add Data  ",
                  bg=CLR_SURFACE, fg=CLR_ACCENT, font=("Segoe UI", 12, "bold"),
                  relief=tk.FLAT, cursor="hand2", padx=6, pady=10,
                  highlightbackground=CLR_ACCENT, highlightthickness=1,
                  command=lambda: self.navigate_cb("data_entry")
                  ).pack(side=tk.LEFT)

        # Feature cards
        cards_label = tk.Label(self, text="What you can do",
                               bg=CLR_BG, fg=CLR_MUTED,
                               font=("Segoe UI", 11, "bold"))
        cards_label.pack(anchor="w", padx=60)

        cards_row = tk.Frame(self, bg=CLR_BG)
        cards_row.pack(fill=tk.X, padx=60, pady=16)

        features = [
            ("📊", "Rich Visualisations",
             "7+ interactive charts: pie, bar, scatter,\nbox plot, heatmap and more.",
             CLR_ACCENT),
            ("🔍", "Smart Filters",
             "Filter laptops by company, CPU, GPU,\nOS, RAM, price range and more.",
             CLR_ACCENT3),
            ("🗄️", "Live SQL Server Data",
             "All records are stored in and fetched from\nyour SQL Server in real-time.",
             CLR_ACCENT2),
            ("🔐", "Secure Auth",
             "Bcrypt-hashed passwords. Only signed-in\nusers can add or modify data.",
             "#C96EF7"),
        ]
        for icon, title, desc, color in features:
            card = tk.Frame(cards_row, bg=CLR_CARD, padx=20, pady=18,
                            highlightbackground=CLR_BORDER, highlightthickness=1)
            card.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=(0, 14))
            tk.Label(card, text=icon, bg=CLR_CARD, fg=color,
                     font=("Segoe UI", 26)).pack(anchor="w")
            tk.Label(card, text=title, bg=CLR_CARD, fg=CLR_TEXT,
                     font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(4, 2))
            tk.Label(card, text=desc, bg=CLR_CARD, fg=CLR_MUTED,
                     font=("Segoe UI", 10), justify=tk.LEFT).pack(anchor="w")

        # Stats row (static / decorative)
        stats_frame = tk.Frame(self, bg=CLR_SURFACE, pady=20)
        stats_frame.pack(fill=tk.X, padx=60, pady=(10, 0))

        stats = [("1300+", "Laptop Records"), ("15+", "Brands Covered"),
                 ("7", "Chart Types"), ("Real-Time", "SQL Server Sync")]
        for val, lbl in stats:
            col = tk.Frame(stats_frame, bg=CLR_SURFACE)
            col.pack(side=tk.LEFT, expand=True)
            tk.Label(col, text=val, bg=CLR_SURFACE, fg=CLR_ACCENT,
                     font=("Segoe UI", 26, "bold")).pack()
            tk.Label(col, text=lbl, bg=CLR_SURFACE, fg=CLR_MUTED,
                     font=("Segoe UI", 10)).pack()

    def on_show(self):
        """Called every time this page is navigated to."""
        pass
