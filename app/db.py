# app/db.py
import os
import psycopg
from psycopg.rows import dict_row

# Example:
# export DATABASE_URL="postgresql://postgres:postgres@localhost:5432/invsto"
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/invsto"
)


def get_connection():
    # row_factory=dict_row makes cursor.fetchall() return list[dict]
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def init_db():
    """
    Create table if not exists.
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS ohlcv (
                    id SERIAL PRIMARY KEY,
                    datetime TIMESTAMP NOT NULL,
                    open NUMERIC NOT NULL,
                    high NUMERIC NOT NULL,
                    low NUMERIC NOT NULL,
                    close NUMERIC NOT NULL,
                    volume BIGINT NOT NULL
                );
            """)
            conn.commit()


def fetch_all_ohlcv():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT datetime, open, high, low, close, volume "
                "FROM ohlcv ORDER BY datetime;"
            )
            rows = cur.fetchall()   # list[dict]
            return rows


def insert_ohlcv_many(rows):
    """
    rows: list[dict] with keys: datetime, open, high, low, close, volume
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            query = """
                INSERT INTO ohlcv (datetime, open, high, low, close, volume)
                VALUES (%(datetime)s, %(open)s, %(high)s, %(low)s, %(close)s, %(volume)s)
            """
            cur.executemany(query, rows)
            conn.commit()
