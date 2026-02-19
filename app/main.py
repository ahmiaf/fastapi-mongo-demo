from fastapi import FastAPI
from app.routers import tasks
from app.database import lifespan

app = FastAPI(
    title="FastAPI Motor MongoDB Demo",
    summary="A sample application demonstrating async MongoDB usage with FastAPI and Motor.",
    lifespan=lifespan
)

app.include_router(tasks.router)

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to the FastAPI Motor MongoDB Demo API!"}
