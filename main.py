from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"application" : "Fincore", "version" : "1.0.0", "status" : "running"}

@app.get("/health")
def check_api_health():
    return {"status" : "healthy", "database" : "connected"}