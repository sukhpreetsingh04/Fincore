import os
from sqlalchemy import create_engine, URL
from sqlalchemy import UUID, String, Text, MetaData, Table, Column, Numeric, text, insert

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
        
meta = MetaData()

transactions = Table(
    "transactions",
    meta,
    Column(
        "id",
        UUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    ),
    Column(
        "reference_id",
        String(20),
        unique=True,
        nullable=False,
        server_default=text(
            "('TXN-' || UPPER(ENCODE(gen_random_bytes(3), 'hex')))"
        ),
    ),
    Column("amount", Numeric(12, 2), nullable=False),
    Column("type", String(20), nullable=False),
    Column("category", String(50), nullable=False),
    Column("description", Text, nullable=True),
)

meta.create_all(engine)