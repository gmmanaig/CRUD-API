from fastapi import FastAPI, HTTPException
tasks_list = [
    {"id":1, "task":"Study Japanese", "done":True},
    {"id":2, "task":"Cook Pancakes", "done":False},
    {"id":3, "task":"Take a Bath", "done":True}
]

app = FastAPI()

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
async def task_id(task_id: int):
    for x in tasks_list:
        if x["id"] == task_id:
            return x
    raise HTTPException(status_code=404, detail={ "error": f"Task {task_id} not found" })
