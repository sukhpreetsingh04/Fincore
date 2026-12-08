# Fincore

Fincore is a personal finance management backend project built using **Python and FastAPI**. The goal is to develop a REST API that can eventually support multiple users in managing their personal finances.

The project is currently in its development stage, focusing on backend fundamentals, REST API development, transaction management, and database integration.

## Current Implementation

The current implementation establishes a REST API using **FastAPI**, with the following features:

- **Root Endpoint (`/`)** – Returns basic application information, including its name, version, and running status.
- **Health Endpoint (`/health`)** – Provides a basic API health response.
- **Transaction Models** – Uses Pydantic models to structure transaction data and separate user-provided fields from backend-generated attributes.
- **Automatic Transaction Identification** – Generates unique transaction IDs using UUID version 7 and human-readable reference IDs using Python's `secrets` module.
- **In-Memory Storage** – Stores transaction records in a Python list for temporary data management.
- **Create Transactions** – Supports creating multiple transaction records through a single POST request.
- **Retrieve Transactions** – Supports retrieving all transactions or an individual transaction using its UUID or reference ID.
- **Update Transactions** – Implements partial updates using the PATCH method, allowing users to modify selected transaction fields.
- **Delete Transactions** – Allows users to remove individual transaction records.
- **Reusable Transaction Lookup** – Uses a shared lookup function to find transactions and handle missing records.
- **HTTP Error Handling** – Uses HTTP exceptions to return appropriate error responses when transactions cannot be found.

### Database Development

Initial PostgreSQL integration work has also started:

- **PostgreSQL Setup** – Configured a PostgreSQL database and application role for Fincore.
- **Psycopg Integration** – Uses Psycopg 3 to establish connections between Python and PostgreSQL.
- **Connection Management** – Introduces a reusable database connection function using Python's context manager.
- **Environment Variables** – Uses an environment variable to provide database credentials rather than hardcoding the password.
- **SQL Query Experiments** – Started executing SQL queries from Python to retrieve database records.

Database connectivity has been tested successfully. However, PostgreSQL-backed transaction operations are still under development. The existing transaction API currently uses in-memory storage.

The current implementation focuses on REST API development, CRUD operations, request validation, UUID-based identification, reusable functions, HTTP status codes, PostgreSQL connectivity, and database fundamentals.

## Tech Stack

- **Language:** Python 3.14
- **Backend Framework:** FastAPI
- **Data Validation:** Pydantic
- **Database:** PostgreSQL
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

2. Install project dependencies:

   ```bash
   uv sync
   ```

3. Start the development server:

   ```bash
   uv run fastapi dev main.py
   ```

4. Access the application:

   - API: `http://127.0.0.1:8000`
   - Interactive API documentation: `http://127.0.0.1:8000/docs`

### Database Configuration

PostgreSQL configuration is required when experimenting with the database connection module.

Set the database password as an environment variable:

```bash
export FINCORE_DB_PASSWORD="your_database_password"
```

Ensure PostgreSQL is running and the connection settings in `database.py` match your environment.

## Future Development

The following are some of the learning and development goals for this project. They will be approached incrementally as the implementation progresses.

- **Database Integration:** Replace temporary in-memory storage with PostgreSQL-backed transaction storage.
- **Database Operations:** Implement persistent CRUD operations using SQL and Psycopg.
- **Financial Records:** Gradually introduce more comprehensive income and expense management.
- **User Management:** Understand user registration, authentication, and individual user data.
- **API Validation and Error Handling:** Improve request validation and handle common API errors.
- **Backend Architecture:** Explore separation of concerns, reusable modules, and maintainable project structure.

## Project Status

Fincore is an ongoing learning project. The initial REST API and transaction CRUD operations are implemented using in-memory storage. PostgreSQL connectivity and database operations are currently being explored as the next stage of development.

The functionality and architecture will evolve as new backend concepts are explored and implemented.
