# FastAPI Motor MongoDB Support System

A production-ready demonstration of a FastAPI application using Motor for asynchronous MongoDB operations, featuring a Dockerized environment and a desktop GUI client.

## Features

- **FastAPI Backend**: Fully async REST API with Pydantic validation.
- **MongoDB**: NoSQL database connection using Motor driver.
- **Desktop Client**: Modern GUI built with CustomTkinter.
- **Dockerized**: Full stack (App + DB) orchestration with Docker Compose.
- **Automation**: Single-script setup and verification.

## Prerequisites

Before running this project, ensure you have the following installed:

1.  **[Docker Desktop](https://www.docker.com/products/docker-desktop)**: Required for running the containers.
2.  **[Python 3.9+](https://www.python.org/downloads/)**: Required for running the setup script and GUI client.

## Quick Start (Automated)

The easiest way to run the project is using the included PowerShell automation script. This script handles everything from building containers to launching the GUI.

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/fastapi-mongo-demo.git
    cd fastapi-mongo-demo
    ```

2.  Run the setup script:
    ```powershell
    .\setup.ps1
    ```

**What happens next?**
- Docker containers will build and start.
- The script waits for the API to come online.
- A local Python virtual environment (`venv`) is created.
- Dependencies are installed.
- Verification tests run against the API.
- The **GUI Client** launches automatically.

## Manual Setup

If you prefer to run things manually:

### 1. Start Backend (Docker)
```bash
docker-compose up --build -d
```
Access the API documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

### 2. Run GUI Client
```bash
# Create venv
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run Client
python gui_client.py
```

## Project Structure

```
fastapi-mongo-demo/
├── app/                # FastAPI Application source
│   ├── main.py         # Entry point
│   ├── database.py     # MongoDB connection
│   ├── models/         # Pydantic models
│   └── routers/        # API Endpoints
├── gui_client.py       # Desktop GUI Client
├── setup.ps1           # Automation script
├── docker-compose.yml  # Docker orchestration
└── requirements.txt    # Python dependencies
```
