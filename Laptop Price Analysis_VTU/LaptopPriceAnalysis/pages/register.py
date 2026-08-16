# ─────────────────────────────────────────────
#  pages/register.py  –  Registration page
# ─────────────────────────────────────────────
import tkinter as tk
from tkinter import messagebox
from utils.db import register_user, ensure_users_table
from utils.auth import hash_password
from config import (CLR_BG, CLR_CARD, CLR_ACCENT, CLR_DANGER,
                    CLR_SUCCESS, CLR_TEXT, CLR_MUTED, CLR_BORDER)


class RegisterPage(tk.Frame):
    def __init__(self, parent, navigate_cb, **kwargs):
        super().__init__(parent, bg=CLR_BG, **kwargs)
        self.navigate_cb = navigate_cb
        self._build()

    def _build(self):
        wrapper = tk.Frame(self, bg=CLR_BG)
        wrapper.place(relx=0.5, rely=0.5, anchor="center")

        card = tk.Frame(wrapper, bg=CLR_CARD, padx=48, pady=40,
                        highlightbackground=CLR_BORDER, highlightthickness=1)
        card.pack()

        tk.Label(card, text="📝", bg=CLR_CARD, fg=CLR_ACCENT,
                 font=("Segoe UI", 36)).pack()
        tk.Label(card, text="Create Account", bg=CLR_CARD, fg=CLR_TEXT,
                 font=("Segoe UI", 22, "bold")).pack(pady=(4, 2))
        tk.Label(card, text="Register to contribute data", bg=CLR_CARD,
                 fg=CLR_MUTED, font=("Segoe UI", 11)).pack(pady=(0, 20))

        self._field(card, "Username", "username")
        self._field(card, "Email", "email")
        self._field(card, "Password", "password", show="•")
        self._field(card, "Confirm Password", "confirm", show="•")

        self.msg_label = tk.Label(card, text="", bg=CLR_CARD,
                                  fg=CLR_DANGER, font=("Segoe UI", 10))
        self.msg_label.pack(pady=(4, 0))

        tk.Button(card, text="Create Account", bg=CLR_ACCENT, fg="white",
                  font=("Segoe UI", 12, "bold"), relief=tk.FLAT,
                  cursor="hand2", pady=10,
                  command=self._submit, width=24).pack(pady=(12, 0))

        link_row = tk.Frame(card, bg=CLR_CARD)
        link_row.pack(pady=(14, 0))
        tk.Label(link_row, text="Already have an account? ", bg=CLR_CARD,
                 fg=CLR_MUTED, font=("Segoe UI", 10)).pack(side=tk.LEFT)
        lnk = tk.Label(link_row, text="Sign In", bg=CLR_CARD,
                        fg=CLR_ACCENT, font=("Segoe UI", 10, "underline"),
                        cursor="hand2")
        lnk.pack(side=tk.LEFT)
        lnk.bind("<Button-1>", lambda e: self.navigate_cb("signin"))

    def _field(self, parent, label, attr, show=None):
        tk.Label(parent, text=label, bg=CLR_CARD, fg=CLR_MUTED,
                 font=("Segoe UI", 10, "bold"), anchor="w").pack(fill=tk.X)
        entry = tk.Entry(parent, bg=CLR_BG, fg=CLR_TEXT,
                         insertbackground=CLR_TEXT,
                         font=("Segoe UI", 12), relief=tk.FLAT,
                         highlightbackground=CLR_BORDER, highlightthickness=1,
                         show=show or "")
        entry.pack(fill=tk.X, ipady=8, pady=(2, 10))
        setattr(self, f"_{attr}_entry", entry)

    def _submit(self):
        username = self._username_entry.get().strip()
        email    = self._email_entry.get().strip()
        password = self._password_entry.get().strip()
        confirm  = self._confirm_entry.get().strip()

        if not all([username, email, password, confirm]):
            self.msg_label.config(text="All fields are required.", fg=CLR_DANGER)
            return
        if password != confirm:
            self.msg_label.config(text="Passwords do not match.", fg=CLR_DANGER)
            return
        if len(password) < 6:
            self.msg_label.config(text="Password must be at least 6 characters.",
                                  fg=CLR_DANGER)
            return

        try:
            ensure_users_table()
            ok = register_user(username, email, hash_password(password))
        except Exception as ex:
            self.msg_label.config(text=f"Error: {ex}", fg=CLR_DANGER)
            return

        if ok:
            self.msg_label.config(text="✅ Account created! You can now sign in.",
                                  fg=CLR_SUCCESS)
            for attr in ("username", "email", "password", "confirm"):
                getattr(self, f"_{attr}_entry").delete(0, tk.END)
        else:
            self.msg_label.config(text="Username or email already exists.",
                                  fg=CLR_DANGER)

    def on_show(self):
        pass
