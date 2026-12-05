from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Transaction(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    description: str

my_transactions = []

@app.get("/")
def root():
    return {"application" : "Fincore", "version" : "1.0.0", "status" : "running"}

@app.get("/health")
def check_api_health():
    return {"status" : "healthy", "database" : "connected"}

@app.get("/transactions")
def get_transactions():
    return my_transactions

@app.post("/createtransactions", status_code = 201)
def create_transactions(transact: list[Transaction]):
    my_transactions.extend(transact)
    return transact


@app.get("/transactions/{transaction_id}")
def get_transactions_by_id(transaction_id: int):
    
    for transaction in my_transactions:
        if transaction.id == transaction_id:
            return transaction
    raise HTTPException(status_code = 404, detail = "Transaction not found")

@app.delete("/transactions/{transaction_id}")
def delete_transactions_by_id(transaction_id: int):
    for transaction in my_transactions:
        if transaction.id == transaction_id:
            my_transactions.remove(transaction)
            return {"message" : "Transaction deleted successfully"}
    raise HTTPException(status_code = 404, detail = "Transaction not found")