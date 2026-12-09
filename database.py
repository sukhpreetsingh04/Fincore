from contextlib import contextmanager
from psycopg.rows import dict_row
import os
import psycopg

@contextmanager
def get_db_connection():
    conn = psycopg.connect(
        dbname="fincore_db",
        user="fincore_app",
        password=os.environ["FINCORE_DB_PASSWORD"],
        host="172.19.192.1",
        port=5432,
        connect_timeout=5,
        row_factory = dict_row
    )
    try:
        yield conn
    finally:
        conn.close()

with get_db_connection() as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM transactions")
        rows = cursor.fetchall()