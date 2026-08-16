# ─────────────────────────────────────────────
#  main.py  –  Laptop Price Analysis App
# ─────────────────────────────────────────────
import tkinter as tk
from config import (APP_TITLE, APP_WIDTH, APP_HEIGHT, CLR_BG, CLR_NAV)

from components.navbar import Navbar
from pages.home       import HomePage
from pages.about      import AboutPage
from pages.signin     import SignInPage
from pages.register   import RegisterPage
from pages.data_entry import DataEntryPage
from pages.analyse    import AnalysePage


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.configure(bg=CLR_BG)
        self.minsize(900, 600)

        self._current_user: str | None = None

        # Navigation bar (always visible)
        self.navbar = Navbar(self,
                             navigate_cb=self.navigate,
                             logout_cb=self._logout)
        self.navbar.pack(fill=tk.X, side=tk.TOP)

        # Container for all pages
        self.container = tk.Frame(self, bg=CLR_BG)
        self.container.pack(fill=tk.BOTH, expand=True)

        # Instantiate all pages
        self.pages: dict[str, tk.Frame] = {}
        for key, PageClass, kwargs in [
            ("home",       HomePage,      {"navigate_cb": self.navigate,
                                           "get_user_cb": self.get_current_user}),
            ("about",      AboutPage,     {}),
            ("signin",     SignInPage,    {"navigate_cb": self.navigate,
                                           "on_login_cb": self._on_login}),
            ("register",   RegisterPage,  {"navigate_cb": self.navigate}),
            ("data_entry", DataEntryPage, {"navigate_cb": self.navigate,
                                           "get_user_cb": self.get_current_user}),
            ("analyse",    AnalysePage,   {}),
        ]:
            page = PageClass(self.container, **kwargs)
            page.place(relx=0, rely=0, relwidth=1, relheight=1)
            self.pages[key] = page

        self.navigate("home")

    # ── Navigation ─────────────────────────────

    def navigate(self, page_key: str):
        page = self.pages.get(page_key)
        if page is None:
            return
        page.tkraise()
        self.navbar.set_active(page_key)
        if hasattr(page, "on_show"):
            page.on_show()

    # ── Auth ───────────────────────────────────

    def get_current_user(self):
        return self._current_user

    def _on_login(self, username: str):
        self._current_user = username
        self.navbar.on_login(username)
        self.navigate("home")

    def _logout(self):
        self._current_user = None
        self.navbar.on_logout()
        self.navigate("home")


if __name__ == "__main__":
    app = App()
    app.mainloop()
