import os
from sqlalchemy import create_engine, URL
from sqlalchemy import Connection

database_url = URL.create(
    drivername="postgresql+psycopg",
    username="fincore_app",
    password=os.environ["FINCORE_DB_PASSWORD"],
    host="172.19.192.1",
    port=5432,
    database="fincore_db"
)

engine = create_engine(database_url)

def get_db_connection():
    with engine.connect() as connection:
        yield connection