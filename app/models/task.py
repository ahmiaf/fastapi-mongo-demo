from app.schemas.task import TaskResponse

# In this simple example, the schema `TaskResponse` can serve as the model representation.
# If we had complex DB-specific logic distinct from API schemas, we would define it here.
# For now, we can alias it or leave it empty/just a reference.

TaskModel = TaskResponse
