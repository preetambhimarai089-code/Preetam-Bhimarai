# ─────────────────────────────────────────────
#  pages/signin.py  –  Sign In page
# ─────────────────────────────────────────────
import tkinter as tk
from tkinter import messagebox
from utils.db import get_user
from utils.auth import verify_password
from config import (CLR_BG, CLR_SURFACE, CLR_CARD, CLR_ACCENT, CLR_DANGER,
                    CLR_TEXT, CLR_MUTED, CLR_BORDER, CLR_SUCCESS)


class SignInPage(tk.Frame):
    def __init__(self, parent, navigate_cb, on_login_cb, **kwargs):
        super().__init__(parent, bg=CLR_BG, **kwargs)
        self.navigate_cb = navigate_cb
        self.on_login_cb = on_login_cb
        self._build()

    def _build(self):
        # Centre card
        wrapper = tk.Frame(self, bg=CLR_BG)
        wrapper.place(relx=0.5, rely=0.5, anchor="center")

        card = tk.Frame(wrapper, bg=CLR_CARD, padx=48, pady=40,
                        highlightbackground=CLR_BORDER, highlightthickness=1)
        card.pack()

        tk.Label(card, text="🔐", bg=CLR_CARD, fg=CLR_ACCENT,
                 font=("Segoe UI", 36)).pack()
        tk.Label(card, text="Welcome Back", bg=CLR_CARD, fg=CLR_TEXT,
                 font=("Segoe UI", 22, "bold")).pack(pady=(4, 2))
        tk.Label(card, text="Sign in to your account", bg=CLR_CARD,
                 fg=CLR_MUTED, font=("Segoe UI", 11)).pack(pady=(0, 20))

        # Username
        self._field(card, "Username", "username")
        # Password
        self._field(card, "Password", "password", show="•")

        self.error_label = tk.Label(card, text="", bg=CLR_CARD,
                                    fg=CLR_DANGER, font=("Segoe UI", 10))
        self.error_label.pack(pady=(4, 0))

        tk.Button(card, text="Sign In", bg=CLR_ACCENT, fg="white",
                  font=("Segoe UI", 12, "bold"), relief=tk.FLAT,
                  cursor="hand2", padx=0, pady=10,
                  command=self._submit, width=24).pack(pady=(12, 0))

        # Register link
        link_row = tk.Frame(card, bg=CLR_CARD)
        link_row.pack(pady=(14, 0))
        tk.Label(link_row, text="Don't have an account? ", bg=CLR_CARD,
                 fg=CLR_MUTED, font=("Segoe UI", 10)).pack(side=tk.LEFT)
        lnk = tk.Label(link_row, text="Register", bg=CLR_CARD,
                        fg=CLR_ACCENT, font=("Segoe UI", 10, "underline"),
                        cursor="hand2")
        lnk.pack(side=tk.LEFT)
        lnk.bind("<Button-1>", lambda e: self.navigate_cb("register"))

    def _field(self, parent, label, attr, show=None):
        tk.Label(parent, text=label, bg=CLR_CARD, fg=CLR_MUTED,
                 font=("Segoe UI", 10, "bold"), anchor="w").pack(fill=tk.X)
        entry = tk.Entry(parent, bg=CLR_BG, fg=CLR_TEXT, insertbackground=CLR_TEXT,
                         font=("Segoe UI", 12), relief=tk.FLAT,
                         highlightbackground=CLR_BORDER, highlightthickness=1,
                         show=show or "")
        entry.pack(fill=tk.X, ipady=8, pady=(2, 10))
        setattr(self, f"_{attr}_entry", entry)

    def _submit(self):
        username = self._username_entry.get().strip()
        password = self._password_entry.get().strip()
        if not username or not password:
            self.error_label.config(text="Please fill in all fields.")
            return
        try:
            row = get_user(username)
        except Exception as ex:
            self.error_label.config(text=f"DB error: {ex}")
            return
        if row is None or not verify_password(password, row[3]):
            self.error_label.config(text="Invalid username or password.")
            return
        self.error_label.config(text="")
        self._password_entry.delete(0, tk.END)
        self.on_login_cb(username)

    def on_show(self):
        pass
