# Fincore

Fincore is a personal finance management backend project built using **Python and FastAPI**. The goal is to develop a REST API that can eventually support multiple users in managing their personal finances.

The project is currently in its early development stage, focusing on understanding backend fundamentals, API development, and gradually building the core functionality.

## Current Implementation

The current implementation establishes a REST API using **FastAPI**, with the following features:

- **Root Endpoint (`/`)** – Returns basic application information, including its name, version, and running status.
- **Health Endpoint (`/health`)** – Provides a basic API health response.
- **Transaction Models** – Uses Pydantic models to structure transaction data and separate user-provided fields from backend-generated attributes.
- **Automatic Transaction Identification** – Generates unique transaction IDs using UUID version 7 and human-readable reference IDs for transaction identification.
- **In-Memory Storage** – Stores transaction records in a Python list for temporary data management without requiring a database.
- **Create Transactions** – Supports creating multiple transaction records through a single POST request.
- **Retrieve Transactions** – Supports retrieving all transactions or an individual transaction using its UUID or reference ID.
- **Update Transactions** – Implements partial updates using the PATCH method, allowing users to modify selected transaction fields.
- **Delete Transactions** – Allows users to remove individual transaction records.
- **Reusable Transaction Lookup** – Uses a shared lookup function to find transactions and handle missing records.
- **HTTP Error Handling** – Uses HTTP exceptions to return appropriate error responses when transactions cannot be found.

The current implementation focuses on REST API development, CRUD operations, request validation, UUID-based identification, reusable functions, and HTTP status codes before introducing persistent database storage.

## Tech Stack

- **Language:** Python
- **Backend Framework:** FastAPI
- **API Testing:** Postman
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

## Future Development

The following are some of the learning and development goals for this project. They will be approached incrementally as the implementation progresses.

- **API Fundamentals:** Explore HTTP methods, request handling, and response models.
- **Database Integration:** Learn database connectivity and basic CRUD operations.
- **Financial Records:** Gradually introduce income and expense management.
- **User Management:** Understand user registration, authentication, and individual user data.
- **API Validation and Error Handling:** Improve request validation and handle common API errors.

## Project Status

Fincore is an ongoing learning project. Its functionality and architecture will evolve as new backend concepts are explored and implemented.
