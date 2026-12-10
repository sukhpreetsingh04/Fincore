from sqlalchemy import insert
from database import engine, transactions

stmt = insert(transactions).values([
    {
        "amount": 1500,
        "type": "income",
        "category": "salary",
        "description": "Monthly salary",
    },
    {
        "amount": 250,
        "type": "expense",
        "category": "food",
        "description": "Dinner with friends",
    },
    {
        "amount": 800,
        "type": "expense",
        "category": "shopping",
        "description": "clothing purchase",
    },
    {
        "amount": 5000,
        "type": "income",
        "category": "freelance",
        "description": "website development",
    },
    {
        "amount": 120,
        "type": "expense",
        "category": "food",
        "description": "lunch",
    },
])

with engine.begin() as conn:
    conn.execute(stmt)