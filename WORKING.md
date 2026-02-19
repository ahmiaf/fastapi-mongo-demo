# FastAPI Motor MongoDB Demo

This project demonstrates a production-ready FastAPI application using Motor for asynchronous MongoDB operations.

## Prerequisites

- [Docker](https://www.docker.com/)
- Python 3.9+

## Automated Setup (Recommended)

To set up the environment, run verification tests, and launch the GUI client in one go:

```powershell
.\setup.ps1
```

## Quick Start (Docker Compose)

1.  **Run the entire stack:**
    ```bash
    docker-compose up --build -d
    ```

2.  **Access the API:**
    - Documentation: `http://localhost:8000/docs`
    - API Root: `http://localhost:8000`

3.  **Stop services:**
    ```bash
    docker-compose down
    ```

## Manual Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/fastapi-mongo-demo.git
    cd fastapi-mongo-demo
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Start MongoDB:**
    ```bash
    docker run -d -p 27017:27017 --name mongo-local mongo:latest
    ```

5.  **Run the application:**
    ```bash
    uvicorn app.main:app --reload
    ```

## Usage

### Backend API
Access the interactive API documentation at `http://localhost:8000/docs`.

### Desktop GUI Client
To run the desktop client:
1.  Ensure the backend is running (`uvicorn app.main:app --reload`).
2.  Run the client script:
    ```bash
    python gui_client.py
    ```