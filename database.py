from contextlib import contextmanager
from psycopg.rows import dict_row
import os
import psycopg

def get_db_connection():
    conn = psycopg.connect(
        dbname="fincore_db",
        user="fincore_app",
        password=os.environ["FINCORE_DB_PASSWORD"],
        host="172.19.192.1",
        port=5432,
        connect_timeout=5,
        row_factory=dict_row
    )

    try:
        yield conn
    finally:
        conn.close()