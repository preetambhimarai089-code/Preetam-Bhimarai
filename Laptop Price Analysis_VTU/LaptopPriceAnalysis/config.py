# ─────────────────────────────────────────────
#  config.py  –  Laptop Price Analysis
# ─────────────────────────────────────────────

# SQL Server connection settings
DB_SERVER   = r".\SQLEXPRESS"
DB_DATABASE = "Laptop"          # change to your actual DB name
DB_TRUSTED  = True                # Windows Authentication

# If using SQL Server login instead:
# DB_TRUSTED  = False
# DB_USER     = "sa"
# DB_PASSWORD = "your_password"

TABLE_LAPTOP = "[dbo].[LapTop]"
TABLE_USERS  = "[dbo].[Users]"

# App appearance
APP_TITLE  = "Laptop Price Analysis"
APP_WIDTH  = 1280
APP_HEIGHT = 800

# Theme colors
CLR_BG        = "#0F1117"
CLR_SURFACE   = "#1A1D27"
CLR_CARD      = "#21253A"
CLR_ACCENT    = "#4F8EF7"
CLR_ACCENT2   = "#F76B4F"
CLR_ACCENT3   = "#4FCF8E"
CLR_ACCENT4   = "#F7C94F"
CLR_TEXT      = "#E8EAF2"
CLR_MUTED     = "#7B8099"
CLR_BORDER    = "#2D3148"
CLR_NAV       = "#13151F"
CLR_SUCCESS   = "#4FCF8E"
CLR_DANGER    = "#F76B4F"

FONT_HEADING  = ("Segoe UI", 22, "bold")
FONT_SUBHEAD  = ("Segoe UI", 14, "bold")
FONT_BODY     = ("Segoe UI", 11)
FONT_SMALL    = ("Segoe UI", 9)
FONT_LABEL    = ("Segoe UI", 10, "bold")
FONT_NAV      = ("Segoe UI", 11, "bold")
FONT_HUGE     = ("Segoe UI", 32, "bold")
