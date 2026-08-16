# ─────────────────────────────────────────────
#  components/navbar.py  –  Top navigation bar
# ─────────────────────────────────────────────
import tkinter as tk
from config import (CLR_NAV, CLR_ACCENT, CLR_TEXT, CLR_MUTED,
                    CLR_DANGER, FONT_NAV, FONT_BODY, APP_TITLE)


class Navbar(tk.Frame):
    """Top navigation bar with page buttons and auth controls."""

    def __init__(self, parent, navigate_cb, logout_cb, **kwargs):
        super().__init__(parent, bg=CLR_NAV, height=56, **kwargs)
        self.pack_propagate(False)
        self.navigate_cb = navigate_cb
        self.logout_cb   = logout_cb
        self.current_user_var = tk.StringVar(value="")
        self._build()

    def _build(self):
        # Logo / title
        tk.Label(self, text="💻  " + APP_TITLE, bg=CLR_NAV,
                 fg=CLR_ACCENT, font=("Segoe UI", 13, "bold"),
                 padx=18).pack(side=tk.LEFT)

        # Separator line at bottom
        sep = tk.Frame(self, bg=CLR_ACCENT, height=2)
        sep.place(relx=0, rely=1.0, relwidth=1.0, anchor="sw")

        # Right side: auth info
        self.auth_frame = tk.Frame(self, bg=CLR_NAV)
        self.auth_frame.pack(side=tk.RIGHT, padx=12)

        self.user_label = tk.Label(self.auth_frame, textvariable=self.current_user_var,
                                   bg=CLR_NAV, fg=CLR_MUTED, font=FONT_BODY)
        self.user_label.pack(side=tk.LEFT, padx=(0, 10))

        self.logout_btn = tk.Button(
            self.auth_frame, text="Sign Out", bg=CLR_DANGER, fg="white",
            font=("Segoe UI", 10, "bold"), relief=tk.FLAT, cursor="hand2",
            padx=12, pady=3, command=self.logout_cb
        )
        self.logout_btn.pack(side=tk.LEFT)
        self.logout_btn.pack_forget()   # hidden until logged in

        # Nav buttons
        self.nav_frame = tk.Frame(self, bg=CLR_NAV)
        self.nav_frame.pack(side=tk.LEFT, padx=8)

        self.nav_buttons = {}
        pages = [("Home", "home"), ("Analyse", "analyse"),
                 ("Add Data", "data_entry"), ("About", "about")]
        for label, key in pages:
            btn = tk.Button(
                self.nav_frame, text=label, bg=CLR_NAV, fg=CLR_MUTED,
                font=FONT_NAV, relief=tk.FLAT, cursor="hand2",
                padx=14, pady=16,
                command=lambda k=key: self.navigate_cb(k),
                activebackground=CLR_NAV, activeforeground=CLR_ACCENT,
                borderwidth=0
            )
            btn.pack(side=tk.LEFT)
            self.nav_buttons[key] = btn

        sign_pages = [("Sign In", "signin"), ("Register", "register")]
        self.auth_nav_frame = tk.Frame(self, bg=CLR_NAV)
        self.auth_nav_frame.pack(side=tk.RIGHT, padx=4)
        for label, key in sign_pages:
            btn = tk.Button(
                self.auth_nav_frame, text=label,
                bg=CLR_ACCENT if key == "signin" else CLR_NAV,
                fg="white" if key == "signin" else CLR_MUTED,
                font=FONT_NAV, relief=tk.FLAT, cursor="hand2",
                padx=14, pady=16,
                command=lambda k=key: self.navigate_cb(k),
                activebackground=CLR_NAV, activeforeground=CLR_ACCENT,
                borderwidth=0
            )
            btn.pack(side=tk.LEFT)
            self.nav_buttons[key] = btn

    def set_active(self, page_key: str):
        for key, btn in self.nav_buttons.items():
            if key == page_key:
                btn.config(fg=CLR_ACCENT)
            else:
                btn.config(fg=CLR_MUTED)

    def on_login(self, username: str):
        self.current_user_var.set(f"👤 {username}")
        self.user_label.pack(side=tk.LEFT, padx=(0, 10))
        self.logout_btn.pack(side=tk.LEFT)
        # hide signin / register buttons
        for key in ("signin", "register"):
            self.nav_buttons[key].pack_forget()

    def on_logout(self):
        self.current_user_var.set("")
        self.logout_btn.pack_forget()
        for key in ("signin", "register"):
            self.nav_buttons[key].pack(side=tk.LEFT)
