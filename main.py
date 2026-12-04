from fastapi import FastAPI, HTTPException

app = FastAPI()

transaction_data = [
   {"id" : 1, "title" : "Monthly Salary", "amount" : 45000, "type" : "income"}, 
   {"id" : 2, "title" : "Groceries", "amount": 2500, "type" : "expense"} 
]

@app.get("/")
def root():
    return {"application" : "Fincore", "version" : "1.0.0", "status" : "running"}

@app.get("/health")
def check_api_health():
    return {"status" : "healthy", "database" : "connected"}

@app.get("/transactions")
def get_transactions():
    return transaction_data 

@app.get("/transactions/{transaction_id}")
def get_transactions_by_id(transaction_id: int):
    
    for transaction in transaction_data:
        if transaction["id"] == transaction_id:
            return transaction
    raise HTTPException(status_code = 404, detail = "Transaction not found")