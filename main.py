from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse
import sqlite3
from repository import init_db, get_all_tasks, get_task, post_task, put_task, delete_a_task

init_db()

con = sqlite3.connect("tasks.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)")

cur.execute("SELECT COUNT(*) FROM tasks") # Puts number of rows to cursor
count = cur.fetchone()[0] # Reads the value on the cursor

if count == 0:
    cur.execute("""INSERT INTO tasks(title, done) VALUES
        ("Study Japanese", 1),
        ("Cook Pancakes", 0),
        ("Take a Bath", 1)
    """)
    con.commit()

class Task(BaseModel):
    id: int  | None = None
    title: str | None = None
    done: bool | None = None

tasks_list = [
]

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
