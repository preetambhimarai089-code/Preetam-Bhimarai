# ─────────────────────────────────────────────
#  utils/db.py  –  SQL Server helpers
# ─────────────────────────────────────────────
import pyodbc
import pandas as pd
from sqlalchemy import create_engine, text
from config import (DB_SERVER, DB_DATABASE, DB_TRUSTED,
                    TABLE_LAPTOP, TABLE_USERS)

# ── Optional SQL-login fallback ─────────────
try:
    from config import DB_USER, DB_PASSWORD
    _SQL_LOGIN = True
except ImportError:
    _SQL_LOGIN = False


def get_connection():
    if DB_TRUSTED:
        conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={DB_SERVER};"
            f"DATABASE={DB_DATABASE};"
            f"Trusted_Connection=yes;"
        )
    else:
        conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={DB_SERVER};"
            f"DATABASE={DB_DATABASE};"
            f"UID={DB_USER};PWD={DB_PASSWORD};"
        )
    return pyodbc.connect(conn_str)


def get_engine():
    """SQLAlchemy engine for pandas read_sql (avoids UserWarning)."""
    if DB_TRUSTED:
        conn_str = (
            f"mssql+pyodbc://@{DB_SERVER}/{DB_DATABASE}"
            f"?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
        )
    else:
        conn_str = (
            f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_SERVER}/{DB_DATABASE}"
            f"?driver=ODBC+Driver+17+for+SQL+Server"
        )
    return create_engine(conn_str)


def ensure_users_table():
    """Create Users table if it doesn't exist."""
    sql = f"""
    IF NOT EXISTS (
        SELECT * FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = 'dbo' AND TABLE_NAME = 'Users'
    )
    BEGIN
        CREATE TABLE {TABLE_USERS} (
            UserID    INT IDENTITY(1,1) PRIMARY KEY,
            Username  NVARCHAR(100) NOT NULL UNIQUE,
            Email     NVARCHAR(200) NOT NULL UNIQUE,
            Password  NVARCHAR(300) NOT NULL,
            CreatedAt DATETIME DEFAULT GETDATE()
        )
    END
    """
    with get_connection() as conn:
        conn.execute(sql)
        conn.commit()


def register_user(username: str, email: str, hashed_pw: str) -> bool:
    try:
        with get_connection() as conn:
            conn.execute(
                f"INSERT INTO {TABLE_USERS} (Username, Email, Password) VALUES (?,?,?)",
                username, email, hashed_pw
            )
            conn.commit()
        return True
    except pyodbc.IntegrityError:
        return False


def get_user(username: str):
    """Returns (UserID, Username, Email, Password) or None."""
    with get_connection() as conn:
        row = conn.execute(
            f"SELECT UserID, Username, Email, Password FROM {TABLE_USERS} WHERE Username=?",
            username
        ).fetchone()
    return row


def insert_laptop(data: dict) -> bool:
    # Wrap every column name in square brackets to handle spaces e.g. "RAM (GB)"
    cols         = ", ".join(f"[{k}]" for k in data.keys())
    placeholders = ", ".join(["?"] * len(data))
    sql = f"INSERT INTO {TABLE_LAPTOP} ({cols}) VALUES ({placeholders})"
    with get_connection() as conn:
        conn.execute(sql, list(data.values()))
        conn.commit()
    return True


def fetch_all_laptops() -> pd.DataFrame:
    engine = get_engine()
    with engine.connect() as conn:
        df = pd.read_sql(f"SELECT * FROM {TABLE_LAPTOP}", conn)
    return df


def get_total_records() -> int:
    with get_connection() as conn:
        result = conn.execute(f"SELECT COUNT(*) FROM {TABLE_LAPTOP}").fetchone()
    return result[0]


def fetch_filtered(filters: dict) -> pd.DataFrame:
    """Build a WHERE clause from non-empty filter values."""
    conditions = []
    values     = []
    for col, val in filters.items():
        if val and val != "All":
            conditions.append(f"[{col}] = ?")
            values.append(val)
    where = ("WHERE " + " AND ".join(conditions)) if conditions else ""
    sql   = f"SELECT * FROM {TABLE_LAPTOP} {where}"
    engine = get_engine()
    with engine.connect() as conn:
        df = pd.read_sql(text(sql), conn,
                         params=dict(enumerate(values)) if values else None)
    return df


def get_distinct_values(column: str) -> list:
    with get_connection() as conn:
        rows = conn.execute(
            f"SELECT DISTINCT [{column}] FROM {TABLE_LAPTOP} ORDER BY [{column}]"
        ).fetchall()
    return ["All"] + [r[0] for r in rows if r[0] is not None]
