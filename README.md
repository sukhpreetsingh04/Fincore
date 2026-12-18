# Fincore

Fincore is a personal finance management backend project built using **Python and FastAPI**.

The goal is to build a REST API that can help users manage their personal finances.

The project is currently in development. I am learning and implementing backend concepts through this project.

## Current Implementation

- **FastAPI:** Provides the REST API.
- **Root Endpoint (`/`):** Returns the application name, version, and status.
- **Health Endpoint (`/health`):** Checks the API status.
- **Pydantic Models:** Validates transaction data and separates input fields from generated fields.
- **Transaction IDs:** Uses UUIDs and human-readable reference IDs to identify transactions.
- **Create Transactions:** Supports creating multiple transactions.
- **Retrieve Transactions:** Supports retrieving all transactions and individual transactions.
- **Update Transactions:** Supports partial updates using PATCH.
- **Delete Transactions:** Supports deleting individual transactions.
- **Reusable Lookup Function:** Uses a shared function to find transactions by UUID or reference ID.
- **Error Handling:** Uses HTTP exceptions for errors such as missing transactions.

## Database Development

PostgreSQL integration is currently under development.

- **PostgreSQL:** Database setup for Fincore.
- **SQLAlchemy:** Used to define database tables and build SQL queries.
- **Psycopg 3:** Connects Python to PostgreSQL.
- **Connection Management:** Uses a reusable database connection function.
- **Environment Variables:** Keeps database credentials outside the source code.
- **Seed Data:** Uses a Python script to insert sample transactions.
- **SQL Queries:** Experiments with retrieving and working with database records.

The database connection and initial data insertion have been tested successfully. Transaction operations are being migrated from in-memory storage to PostgreSQL.

## Tech Stack

- **Language:** Python 3.14
- **Backend Framework:** FastAPI
- **Data Validation:** Pydantic
- **Database:** PostgreSQL
- **SQL Toolkit:** SQLAlchemy
- **Database Driver:** Psycopg 3
- **API Testing:** Postman
- **Package Management:** uv
- **Development Environment:** WSL (Ubuntu)

## Getting Started

### Prerequisites

- Python 3.14 or later
- uv package manager

### Setup

1. Clone the repository:

```bash
git clone https://github.com/sukhpreetsingh04/Fincore.git
cd Fincore
```

2. Install dependencies:

```bash
uv sync
```

3. Start the development server:

```bash
uv run fastapi dev main.py
```

4. Open the API:

- API: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs

### Database Configuration

PostgreSQL is required for the database features.

Set your database password as an environment variable:

```bash
export FINCORE_DB_PASSWORD="your_database_password"
```

Make sure PostgreSQL is running and the database settings in `database.py` match your environment.

## Future Development

- Complete PostgreSQL integration.
- Implement database-backed CRUD operations.
- Add user registration and authentication.
- Support individual user transactions.
- Improve request validation and error handling.
- Improve project structure and backend architecture.

## Project Status

Fincore is an ongoing learning project.

The REST API and transaction operations are being developed alongside PostgreSQL integration. Database connectivity, table creation, and sample data insertion are working.

The project will continue to grow as I learn and implement new backend concepts.
