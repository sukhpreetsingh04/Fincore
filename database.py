import os
import psycopg

def get_db_connection():
    with psycopg.connect(
        dbname="fincore_db",
        user="fincore_app",
        password=os.environ["FINCORE_DB_PASSWORD"],
        host="172.19.192.1",
        port=5432,
        connect_timeout=5
    ) as connection:
        yield connection
