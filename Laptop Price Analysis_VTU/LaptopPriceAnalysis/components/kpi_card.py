import tkinter as tk

KPI_BG = "#171D2B"
KPI_BORDER = "#30405E"
CLR_TEXT = "#E8EAF2"
CLR_MUTED = "#9BA3B8"


class KPICard(tk.Frame):
    """Power BI-style KPI tile."""

    def __init__(self, parent, title: str, value: str,
                 subtitle: str = "", accent_color: str = "#4F8EF7",
                 icon: str = "", **kwargs):
        super().__init__(parent, bg=KPI_BG, padx=18, pady=12,
                         highlightbackground=KPI_BORDER,
                         highlightthickness=1, **kwargs)

        top = tk.Frame(self, bg=KPI_BG)
        top.pack(fill=tk.X)

        if icon:
            tk.Label(top, text=icon, bg=KPI_BG, fg=accent_color,
                     font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(0, 8))

        tk.Label(top, text=title, bg=KPI_BG, fg=CLR_TEXT,
                 font=("Segoe UI", 10)).pack(side=tk.LEFT)

        self.value_label = tk.Label(self, text=value, bg=KPI_BG,
                                    fg=CLR_TEXT,
                                    font=("Segoe UI", 25, "bold"))
        self.value_label.pack(anchor="w", pady=(8, 0))

        tk.Frame(self, bg=accent_color, height=2).pack(fill=tk.X, pady=(8, 0))

        if subtitle:
            tk.Label(self, text=subtitle, bg=KPI_BG, fg=CLR_MUTED,
                     font=("Segoe UI", 8)).pack(anchor="w", pady=(4, 0))

    def update_value(self, new_value: str):
        self.value_label.config(text=new_value)
