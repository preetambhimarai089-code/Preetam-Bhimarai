import tkinter as tk
import threading
import pandas as pd
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from components.kpi_card import KPICard
from utils.db import fetch_all_laptops, get_distinct_values
from config import CLR_ACCENT, CLR_ACCENT2, CLR_ACCENT3, CLR_ACCENT4

APP_BG = "#0B1019"
CANVAS_BG = "#111723"
PANEL_BG = "#171D2B"
CARD_BG = "#151B29"
BORDER = "#30405E"
TEXT = "#E8EAF2"
MUTED = "#9BA3B8"
CHART_BG = "#151B29"
CHART_TEXT = "#E8EAF2"
PALETTE = ["#6FA8DC", "#F6B26B", "#6CC3A2", "#8E7CC3",
           "#4F8EF7", "#F7C94F", "#C96EF7", "#F76B4F"]
FILTER_COLS = ["Company", "TypeName", "CPU_Company", "GPU_Company", "OpSys", "RAM (GB)"]


def _style_fig(fig, axes):
    fig.patch.set_facecolor(CHART_BG)
    for ax in axes:
        ax.set_facecolor(CHART_BG)
        ax.tick_params(colors=CHART_TEXT, labelsize=8)
        ax.title.set_color(CHART_TEXT)
        ax.title.set_fontweight("bold")
        ax.xaxis.label.set_color(CHART_TEXT)
        ax.yaxis.label.set_color(CHART_TEXT)
        ax.grid(axis="x", color="#3B4560", alpha=0.45, linewidth=0.7)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_edgecolor("#3B4560")


class AnalysePage(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=APP_BG, **kwargs)
        self.df = pd.DataFrame()
        self._filtered_df = pd.DataFrame()
        self._filter_vars = {}
        self._filter_menus = {}
        self._kpi_cards = {}
        self._chart_canvases = []
        self._build()

    def _build(self):
        outer = tk.Frame(self, bg=APP_BG, padx=16, pady=12)
        outer.pack(fill=tk.BOTH, expand=True)

        self.canvas_scroll = tk.Canvas(outer, bg=APP_BG, highlightthickness=0)
        vsb = tk.Scrollbar(outer, orient="vertical", command=self.canvas_scroll.yview)
        self.canvas_scroll.configure(yscrollcommand=vsb.set)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas_scroll.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.shell = tk.Frame(self.canvas_scroll, bg=CANVAS_BG,
                              highlightbackground="#49668F", highlightthickness=1)
        self._win_id = self.canvas_scroll.create_window((0, 0), window=self.shell, anchor="nw")
        self.shell.bind("<Configure>", self._on_inner_configure)
        self.canvas_scroll.bind("<Configure>", self._on_canvas_configure)
        self.canvas_scroll.bind_all("<MouseWheel>", self._on_mousewheel)

        self._build_header()
        self._build_kpis()

        body = tk.Frame(self.shell, bg=CANVAS_BG)
        body.pack(fill=tk.BOTH, expand=True, padx=14, pady=(10, 14))

        self.left_panel = tk.Frame(body, bg=CANVAS_BG)
        self.left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.side_panel = tk.Frame(body, bg=CANVAS_BG, width=250)
        self.side_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        self.side_panel.pack_propagate(False)

        self._build_charts()
        self._build_filters()

        self.loading_label = tk.Label(self.shell, text="Loading data...",
                                      bg=CANVAS_BG, fg=MUTED,
                                      font=("Segoe UI", 13))

    def _build_header(self):
        header = tk.Frame(self.shell, bg=CANVAS_BG, pady=12)
        header.pack(fill=tk.X, padx=14, pady=(10, 4))

        tk.Label(header, text="Laptop Price Analysis", bg=CANVAS_BG, fg=TEXT,
                 font=("Segoe UI", 23, "bold")).pack(side=tk.LEFT, padx=(360, 0))
        tk.Label(header, text=" using Python", bg=CANVAS_BG, fg=TEXT,
                 font=("Segoe UI", 13)).pack(side=tk.LEFT, pady=(7, 0), padx=(8, 0))

        tk.Button(header, text="Refresh Data", bg="#24324A", fg=TEXT,
                  font=("Segoe UI", 9, "bold"), relief=tk.FLAT,
                  cursor="hand2", padx=12, pady=7,
                  command=self._load_data).pack(side=tk.RIGHT, padx=10)

    def _build_kpis(self):
        row = tk.Frame(self.shell, bg=CANVAS_BG)
        row.pack(fill=tk.X, padx=14, pady=(0, 8))
        specs = [
            ("total_records", "Total Laptops", "-", "DATA", CLR_ACCENT),
            ("avg_price", "Average Price", "-", "EUR", CLR_ACCENT3),
            ("max_price", "Max Price", "-", "MAX", "#8EA7FF"),
            ("budget_count", "Budget Count", "-", "LOW", "#E7B982"),
            ("expensive_count", "Expensive Count", "-", "TOP", CLR_ACCENT4),
        ]
        for key, title, value, icon, color in specs:
            card = KPICard(row, title=title, value=value, icon=icon, accent_color=color)
            card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
            self._kpi_cards[key] = card

    def _build_filters(self):
        tk.Label(self.side_panel, text="Slicers", bg=CANVAS_BG, fg=TEXT,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 8))
        for col in FILTER_COLS:
            card = self._panel(self.side_panel)
            card.pack(fill=tk.X, pady=(0, 10))
            tk.Label(card, text=col, bg=PANEL_BG, fg=TEXT,
                     font=("Segoe UI", 10, "bold")).pack(anchor="w")
            var = tk.StringVar(value="All")
            menu = tk.OptionMenu(card, var, "All", command=lambda _: self._apply_filters())
            menu.config(bg="#20283A", fg=TEXT, relief=tk.FLAT,
                        font=("Segoe UI", 9), highlightthickness=0,
                        activebackground="#263753", activeforeground=TEXT,
                        bd=0, width=20)
            menu["menu"].config(bg="#20283A", fg=TEXT, font=("Segoe UI", 9))
            menu.pack(fill=tk.X, pady=(8, 0))
            self._filter_vars[col] = var
            self._filter_menus[col] = (menu, var)

        tk.Button(self.side_panel, text="Reset Filters", bg=CLR_ACCENT, fg="white",
                  font=("Segoe UI", 10, "bold"), relief=tk.FLAT,
                  cursor="hand2", pady=8,
                  command=self._reset_filters).pack(fill=tk.X, pady=(0, 8))

    def _build_charts(self):
        row1 = tk.Frame(self.left_panel, bg=CANVAS_BG, height=275)
        row1.pack(fill=tk.X, pady=(0, 10))
        row1.pack_propagate(False)

        row2 = tk.Frame(self.left_panel, bg=CANVAS_BG, height=285)
        row2.pack(fill=tk.X, pady=(0, 10))
        row2.pack_propagate(False)

        row3 = tk.Frame(self.left_panel, bg=CANVAS_BG, height=215)
        row3.pack(fill=tk.X)
        row3.pack_propagate(False)

        self.chart_frames = {}
        layout = [
            ("price_by_company", row1, 2),
            ("type_donut", row1, 1),
            ("company_filter", row2, 1),
            ("price_weight", row2, 2),
            ("weight_line", row2, 1),
            ("brand_tiles", row3, 2),
            ("expensive_table", row3, 2),
        ]
        for key, parent, weight in layout:
            frame = self._panel(parent)
            frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
            self.chart_frames[key] = frame

    def _panel(self, parent):
        return tk.Frame(parent, bg=PANEL_BG, padx=12, pady=10,
                        highlightbackground=BORDER, highlightthickness=1)

    def _on_inner_configure(self, event):
        self.canvas_scroll.configure(scrollregion=self.canvas_scroll.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas_scroll.itemconfig(self._win_id, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas_scroll.yview_scroll(-1 * (event.delta // 120), "units")

    def _populate_filter_menus(self):
        for col in FILTER_COLS:
            try:
                values = get_distinct_values(col)
            except Exception:
                values = ["All"]
            values = ["All"] + [v for v in values if str(v) != "All"]
            menu_widget, var = self._filter_menus[col]
            menu = menu_widget["menu"]
            menu.delete(0, tk.END)
            for value in values:
                menu.add_command(label=str(value),
                                 command=lambda val=value, v=var: (v.set(val), self._apply_filters()))

    def _apply_filters(self):
        df = self.df.copy()
        for col, var in self._filter_vars.items():
            val = var.get()
            if val and val != "All" and col in df.columns:
                df = df[df[col].astype(str) == str(val)]
        self._filtered_df = df
        self._refresh_kpis(df)
        self._refresh_charts(df)

    def _reset_filters(self):
        for var in self._filter_vars.values():
            var.set("All")
        self._apply_filters()

    def _refresh_kpis(self, df):
        row_count = len(df)
        self._kpi_cards["total_records"].update_value(f"{row_count:,}")

        prices = pd.to_numeric(df.get("Price (Euro)", pd.Series(dtype=float)), errors="coerce").dropna()
        if len(prices):
            avg_price = prices.mean()
            self._kpi_cards["avg_price"].update_value(f"EUR {avg_price:,.0f}")
            self._kpi_cards["max_price"].update_value(f"EUR {prices.max():,.0f}")
            self._kpi_cards["budget_count"].update_value(f"{(prices <= avg_price).sum():,}")
            self._kpi_cards["expensive_count"].update_value(f"{(prices > avg_price).sum():,}")
        else:
            for key in ("avg_price", "max_price", "budget_count", "expensive_count"):
                self._kpi_cards[key].update_value("-")

    def _clear_chart(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def _embed_fig(self, fig, frame):
        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self._chart_canvases.append(canvas)

    def _refresh_charts(self, df):
        for canvas in self._chart_canvases:
            try:
                canvas.get_tk_widget().destroy()
            except Exception:
                pass
        self._chart_canvases.clear()
        for frame in self.chart_frames.values():
            self._clear_chart(frame)

        if df.empty:
            for frame in self.chart_frames.values():
                tk.Label(frame, text="No data", bg=PANEL_BG, fg=MUTED,
                         font=("Segoe UI", 11)).pack(expand=True)
            return

        self._chart_price_by_company(df)
        self._chart_type_donut(df)
        self._company_checklist(df)
        self._chart_price_weight(df)
        self._chart_weight_line(df)
        self._brand_tiles(df)
        self._expensive_table(df)

    def _chart_price_by_company(self, df):
        frame = self.chart_frames["price_by_company"]
        if "Company" not in df or "Price (Euro)" not in df:
            return
        grp = df.assign(_price=pd.to_numeric(df["Price (Euro)"], errors="coerce"))
        grp = grp.groupby("Company")["_price"].mean().dropna().sort_values().tail(10)
        fig = Figure(figsize=(6.5, 2.7), dpi=96)
        ax = fig.add_subplot(111)
        ax.barh(grp.index, grp.values, color="#6FA8DC", height=0.62)
        ax.set_title("Average Price by Company", fontsize=11, pad=8)
        ax.set_xlabel("Average Price (Euro)")
        _style_fig(fig, [ax])
        fig.tight_layout()
        self._embed_fig(fig, frame)

    def _chart_type_donut(self, df):
        frame = self.chart_frames["type_donut"]
        if "TypeName" not in df:
            return
        counts = df["TypeName"].value_counts().head(5)
        fig = Figure(figsize=(3.5, 2.7), dpi=96)
        ax = fig.add_subplot(111)
        wedges, _, _ = ax.pie(counts.values, labels=None, colors=PALETTE[:len(counts)],
                              autopct="%1.0f%%", pctdistance=0.75,
                              wedgeprops=dict(width=0.52, edgecolor=CHART_BG),
                              textprops={"color": CHART_TEXT, "fontsize": 8})
        ax.legend(wedges, counts.index, loc="center left", bbox_to_anchor=(1.0, 0.5),
                  fontsize=8, frameon=False, labelcolor=CHART_TEXT)
        ax.set_title("Laptop Type Distribution", fontsize=11, pad=8)
        _style_fig(fig, [ax])
        fig.tight_layout()
        self._embed_fig(fig, frame)

    def _company_checklist(self, df):
        frame = self.chart_frames["company_filter"]
        tk.Label(frame, text="Company", bg=PANEL_BG, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 8))
        companies = list(df.get("Company", pd.Series(dtype=str)).dropna().astype(str).unique())[:10]
        for name in companies:
            row = tk.Frame(frame, bg=PANEL_BG)
            row.pack(fill=tk.X, pady=2)
            tk.Label(row, text="[x]", bg=PANEL_BG, fg=MUTED,
                     font=("Segoe UI", 9)).pack(side=tk.LEFT)
            tk.Label(row, text=name, bg=PANEL_BG, fg=TEXT,
                     font=("Segoe UI", 10)).pack(side=tk.LEFT, padx=8)

    def _chart_price_weight(self, df):
        frame = self.chart_frames["price_weight"]
        if "Price (Euro)" not in df or "Weight (kg)" not in df:
            return
        prices = pd.to_numeric(df["Price (Euro)"], errors="coerce")
        weights = pd.to_numeric(df["Weight (kg)"], errors="coerce")
        mask = prices.notna() & weights.notna()
        fig = Figure(figsize=(5.2, 2.8), dpi=96)
        ax = fig.add_subplot(111)
        ax.scatter(weights[mask], prices[mask], alpha=0.55, s=38,
                   color="#6FA8DC", edgecolors="none")
        ax.set_title("Performance vs Price", fontsize=11, pad=8)
        ax.set_xlabel("Weight (kg)")
        ax.set_ylabel("Price (Euro)")
        _style_fig(fig, [ax])
        fig.tight_layout()
        self._embed_fig(fig, frame)

    def _chart_weight_line(self, df):
        frame = self.chart_frames["weight_line"]
        if "Weight (kg)" not in df or "Price (Euro)" not in df:
            return
        work = df.copy()
        work["_weight"] = pd.to_numeric(work["Weight (kg)"], errors="coerce").round(1)
        work["_price"] = pd.to_numeric(work["Price (Euro)"], errors="coerce")
        grp = work.dropna(subset=["_weight", "_price"]).groupby("_weight")["_price"].mean().head(8)
        fig = Figure(figsize=(3.5, 2.8), dpi=96)
        ax = fig.add_subplot(111)
        ax.plot(grp.index, grp.values, color="#6FA8DC", marker="o", linewidth=2)
        ax.set_title("Weight vs Average Price", fontsize=11, pad=8)
        ax.set_xlabel("Weight (kg)")
        _style_fig(fig, [ax])
        fig.tight_layout()
        self._embed_fig(fig, frame)

    def _brand_tiles(self, df):
        frame = self.chart_frames["brand_tiles"]
        companies = list(df.get("Company", pd.Series(dtype=str)).dropna().astype(str).unique())[:5]
        for name in companies:
            tile = tk.Frame(frame, bg="#1D2536", padx=12, pady=10,
                            highlightbackground="#445575", highlightthickness=1)
            tile.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
            tk.Label(tile, text=name, bg="#1D2536", fg=TEXT,
                     font=("Segoe UI", 10, "bold")).pack(expand=True)

    def _expensive_table(self, df):
        frame = self.chart_frames["expensive_table"]
        header = tk.Frame(frame, bg=PANEL_BG)
        header.pack(fill=tk.X, pady=(0, 8))
        tk.Label(header, text="Top 5 Expensive Laptops", bg=PANEL_BG, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).pack(side=tk.LEFT)
        tk.Label(header, text="Price (Euro)", bg=PANEL_BG, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(side=tk.RIGHT)

        if "Price (Euro)" not in df:
            return
        work = df.copy()
        work["_price"] = pd.to_numeric(work["Price (Euro)"], errors="coerce")
        work = work.dropna(subset=["_price"]).sort_values("_price", ascending=False).head(5)
        for index, (_, row) in enumerate(work.iterrows()):
            bg = "#1D2536" if index % 2 == 0 else PANEL_BG
            item = tk.Frame(frame, bg=bg, padx=6, pady=4)
            item.pack(fill=tk.X, pady=2)
            company = str(row.get("Company", "Laptop"))
            product = str(row.get("Product", row.get("TypeName", "")))[:28]
            tk.Label(item, text=company, bg=bg, fg=TEXT,
                     font=("Segoe UI", 9, "bold"), width=12, anchor="w").pack(side=tk.LEFT)
            tk.Label(item, text=product, bg=bg, fg=MUTED,
                     font=("Segoe UI", 9), anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)
            tk.Label(item, text=f"EUR {row['_price']:,.0f}", bg=bg, fg=TEXT,
                     font=("Segoe UI", 9, "bold")).pack(side=tk.RIGHT)

    def _load_data(self):
        self.loading_label.pack(pady=20)
        threading.Thread(target=self._fetch_thread, daemon=True).start()

    def _fetch_thread(self):
        try:
            df = fetch_all_laptops()
        except Exception as ex:
            err_msg = str(ex)
            self.after(0, lambda m=err_msg: self.loading_label.config(
                text=f"DB Error: {m}", fg=CLR_ACCENT2))
            return
        self.df = df
        self._filtered_df = df.copy()
        self.after(0, self._on_data_loaded)

    def _on_data_loaded(self):
        self.loading_label.pack_forget()
        self._populate_filter_menus()
        self._refresh_kpis(self.df)
        self._refresh_charts(self.df)

    def on_show(self):
        if self.df.empty:
            self._load_data()
