# Fincore

Fincore is a personal finance management backend project built using **Python and FastAPI**. The goal is to develop a REST API that can eventually support multiple users in managing their personal finances.

The project is currently in its early development stage, focusing on understanding backend fundamentals, API development, and gradually building the core functionality.

## Current Implementation

The initial implementation establishes a basic FastAPI application with the following endpoints:

- **Root Endpoint (`/`)** – Returns basic application information, including its name, version, and running status.
- **Health Endpoint (`/health`)** – Provides a basic API health response.

The current implementation serves as a starting point for developing and testing REST APIs.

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
