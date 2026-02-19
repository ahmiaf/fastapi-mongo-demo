from fastapi import APIRouter, Body, HTTPException, status
from fastapi.responses import Response
from typing import List
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.database import db
from bson import ObjectId
import pymongo

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
)

@router.post("/", response_description="Add new task", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate = Body(...)):
    task_dict = task.model_dump()
    new_task = await db.db["tasks"].insert_one(task_dict)
    created_task = await db.db["tasks"].find_one({"_id": new_task.inserted_id})
    return created_task

@router.get("/", response_description="List all tasks", response_model=List[TaskResponse])
async def list_tasks():
    tasks = await db.db["tasks"].find().to_list(1000)
    return tasks

@router.get("/{id}", response_description="Get a single task", response_model=TaskResponse)
async def show_task(id: str):
    if (task := await db.db["tasks"].find_one({"_id": ObjectId(id)})) is not None:
        return task
    raise HTTPException(status_code=404, detail=f"Task {id} not found")

@router.put("/{id}", response_description="Update a task", response_model=TaskResponse)
async def update_task(id: str, task: TaskUpdate = Body(...)):
    task_dict = {k: v for k, v in task.model_dump().items() if v is not None}

    if len(task_dict) >= 1:
        update_result = await db.db["tasks"].update_one({"_id": ObjectId(id)}, {"$set": task_dict})

        if update_result.modified_count == 1:
            if (updated_task := await db.db["tasks"].find_one({"_id": ObjectId(id)})) is not None:
                return updated_task

    if (existing_task := await db.db["tasks"].find_one({"_id": ObjectId(id)})) is not None:
        return existing_task

    raise HTTPException(status_code=404, detail=f"Task {id} not found")

@router.delete("/{id}", response_description="Delete a task")
async def delete_task(id: str):
    delete_result = await db.db["tasks"].delete_one({"_id": ObjectId(id)})

    if delete_result.deleted_count == 1:
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    raise HTTPException(status_code=404, detail=f"Task {id} not found")
