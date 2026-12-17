from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Task(BaseModel):
    id: int  | None = None
    title: str | None = None
    done: bool | None = None

tasks_list = [
]

app = FastAPI()

#Initialize Sample Tasks
tasks_list.append(Task(id=1,title="Study Japanese",done=True))
tasks_list.append(Task(id=2,title="Cook Pancakes",done=False))
tasks_list.append(Task(id=3,title="Take a Bath",done=True))

@app.get("/")
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
async def root():
    return { "status": "ok" }

@app.get("/tasks")
async def all_tasks():
    return tasks_list

@app.get("/tasks/{task_id}")
async def find_task_id(task_id: int):
    for x in tasks_list:
        if x.id == task_id:
            return x
    raise HTTPException(status_code=404, detail={ "error": f"Task {task_id} not found" })

@app.post("/tasks", status_code=201)
async def create_item(new_task: Task):
    if new_task.title is None:
        raise HTTPException(status_code=400, detail={"error": "Missing Title"})
    
    elif new_task.title.strip() == "":
        raise HTTPException(status_code=400, detail={"error": "Empty Title"})

    current_ids = [t.id for t in tasks_list]

    i = 1
    while i in current_ids:
        i += 1

    new_task.id = i
    new_task.done = False

    tasks_list.append(new_task)
    return new_task
