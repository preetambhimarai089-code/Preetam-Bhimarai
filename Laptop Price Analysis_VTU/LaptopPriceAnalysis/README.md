# Laptop Price Analysis - Tkinter App

## Folder Structure
```
LaptopPriceAnalysis/
├── main.py                    # Entry point - launches the app
├── config.py                  # DB connection config & constants
├── requirements.txt           # Python dependencies
├── README.md
│
├── assets/                    # Icons, images
│
├── utils/
│   ├── db.py                  # SQL Server connection & queries
│   └── auth.py                # Auth logic (hash, validate)
│
├── pages/
│   ├── home.py                # Home page frame
│   ├── about.py               # About page frame
│   ├── register.py            # Register page frame
│   ├── signin.py              # Sign-in page frame
│   └── analyse.py             # Analyse page with charts & KPIs
│
└── components/
    ├── navbar.py              # Top navigation bar
    ├── kpi_card.py            # Reusable KPI card widget
    └── data_entry.py          # Data entry form (protected)
```

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Edit `config.py` with your SQL Server connection string.

3. Run:
   ```
   python main.py
   ```

## Database
- Server: `.\SQLEXPRESS`
- Table: `[dbo].[LapTop]`
- Users table: `[dbo].[Users]` (auto-created on first run)
