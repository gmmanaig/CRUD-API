from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from repository import init_db, get_all_tasks, get_task, post_task, put_task, delete_a_task

init_db()

class Task(BaseModel):
    id: int  | None = None
    title: str | None = None
    done: bool | None = None

app = FastAPI()

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content=exc.detail)

@app.get("/", summary="Return the API name, version and available endpoints.")
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health", summary="Check that the server is alive.")
async def root():
    return { "status": "ok" }

@app.get("/tasks", summary="List all tasks.")
async def all_tasks():
    return get_all_tasks()

@app.get("/tasks/{task_id}", summary="Get a single task by its id.")
async def find_task_id(task_id: int):
    return get_task(task_id)

@app.post("/tasks", status_code=201, summary="Create a new task from a title. The id is assigned automatically and done starts as false.")
async def create_item(new_task: Task):
    return post_task(new_task)

@app.put("/tasks/{task_id}", summary="Update the title and/or done status of a task.")
async def change_task(task_id: int, body: dict):
    return put_task(task_id, body)

@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task by its id.")
async def delete_task(task_id: int):
    return delete_a_task(task_id)
