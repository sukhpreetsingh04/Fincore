from fastapi import FastAPI, HTTPException, Depends, Request
from psycopg import Connection
from sqlalchemy import text, select
from sqlalchemy.engine import Connection
from database import get_db_connection, transactions
from pydantic import BaseModel, Field
import uuid
import secrets
import database

app = FastAPI()

def generate_short_ref() -> str:
    return f"TXN-{secrets.token_hex(3).upper()}"

def find_transaction(identifier: str) -> Transaction:
    for transaction in my_transactions:
        if str(transaction["id"]) == identifier or transaction["reference_id"].lower() == identifier.lower():
            return transaction
    raise HTTPException(status_code=404, detail="Transaction not found")

class TransactionCreate(BaseModel):
    amount: float
    type: str
    category: str
    description: str | None = None
    
class Transaction(TransactionCreate):
    id: uuid.UUID = Field(default_factory=uuid.uuid7)
    reference_id: str = Field(default_factory=generate_short_ref)
    
class UpdateTransaction(BaseModel):
    amount: float | None = None
    type: str | None = None
    category: str | None = None
    description: str | None = None

my_transactions: list[Transaction] = []
active_processes = [0]

def get_database_status(connection: Connection) -> dict:
    try:
        result = connection.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "test_query": result.scalar()
        }

    except Exception as exc:
        return {
            "status": "not connected",
            "error": str(exc)
        } 

@app.middleware("http")
async def track_active_requests(request: Request, call_next):
    if request.url.path != "/":
        active_processes[0] += 1
        try:
            response = await call_next(request)
            return response
        finally:
            active_processes[0] -= 1
            
    return await call_next(request)

@app.get("/")
def root():
    return {
        "application": "Fincore",
        "version": "1.0.0",
        "status": "running" if active_processes[0] > 0 else "idle"
    }
    
@app.get("/db-check")
def database_check(connection: Connection = Depends(get_db_connection)):
    db_info = get_database_status(connection)
    return {
        "database": db_info["status"],
        "test_query": db_info.get("test_query"),    
    }

@app.get("/health")
def check_api_health(connection: Connection = Depends(get_db_connection)):
    db_info = get_database_status(connection)
    return {"status" : "healthy", "database" : db_info["status"]}

@app.get("/transactions")
def get_transactions(connection = Depends(get_db_connection)):

    stmt = select(transactions)

    result = connection.execute(stmt)

    rows = result.mappings().all()

    return [dict(row) for row in rows]
     
# Create a Transaction
@app.post("/createtransactions", response_model=list[Transaction], status_code=201)
def create_transactions(transact: list[TransactionCreate]):
    active_processes[0] += 1
    try:
        new_transactions = [Transaction(**t.model_dump()) for t in transact]
        my_transactions.extend(new_transactions)
        return new_transactions
    finally:
        active_processes[0] -= 1

# Access a Transaction by it's ID
@app.get("/transactions/{identifier}", response_model=Transaction)
def get_transaction(identifier: str):
    return find_transaction(identifier)

# Update specific details of Transaction by it's ID
@app.patch("/transactions/{identifier}", response_model=Transaction)
def update_transaction(identifier: str, transact: UpdateTransaction):
    stored_transact = find_transaction(identifier)
    
    update_data = transact.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(stored_transact, key, value)
        
        
    return stored_transact

# Delete a Transaction
@app.delete("/transactions/{identifier}")
def delete_transaction(identifier: str):
    stored_transact = find_transaction(identifier)
    my_transactions.remove(stored_transact)
    return {"message": "Transaction deleted successfully"}