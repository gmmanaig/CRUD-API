import os, psycopg
from fastapi import HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

class Task(BaseModel):
    id: int  | None = None
    title: str | None = None
    done: bool | None = None

def init_db():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id SERIAL PRIMARY KEY,
                    title TEXT NOT NULL,
                    done BOOLEAN DEFAULT FALSE
                )
            """)

            cur.execute("SELECT COUNT(*) FROM tasks")
            count = cur.fetchone()[0]

            if count == 0:
                cur.executemany(
                    "INSERT INTO tasks (title, done) VALUES (%s, %s)",
                    [
                        ("Study Japanese", True),
                        ("Cook Pancakes", False),
                        ("Take a Bath", True),
                    ],
                )

def get_all_tasks():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tasks")
            rows = cur.fetchall()
            return [{"id": r[0], "title": r[1], "done": bool(r[2])} for r in rows]

def get_task(task_id: int):
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
            r = cur.fetchone()
            if r is None:
                raise HTTPException(status_code=404, detail={ "error": f"Task {task_id} not found" })
            return {"id": r[0], "title": r[1], "done": bool(r[2])}

def post_task(new_task: Task):
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            if new_task.title is None:
                raise HTTPException(status_code=400, detail={"error": "Missing Title"})
                    
            elif new_task.title.strip() == "":
                raise HTTPException(status_code=400, detail={"error": "Empty Title"})
            
            cur.execute("INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING *", (new_task.title, False))
            r = cur.fetchone()
            return {"id": r[0], "title": r[1], "done": r[2]}

def put_task(task_id: int, body: dict):
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
            r = cur.fetchone()
            if r is None:
                raise HTTPException(status_code=404, detail={"error": "Unknown id"})

            elif "title" not in body.keys() and "done" not in body.keys():
                raise HTTPException(status_code=400, detail={"error": "Empty Body"})

            elif ("title" in body.keys() and not isinstance(body["title"], str)) or ("done" in body.keys() and not isinstance(body["done"], bool)):
                    raise HTTPException(status_code=400, detail={"error": "Invalid Body"})

            cur.execute(
            "UPDATE tasks SET title = COALESCE(%s, title), done = COALESCE(%s, done) WHERE id = %s",
            (body.get("title"), body.get("done"), task_id),
            )

            cur.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
            r = cur.fetchone()
            return {"id": r[0], "title": r[1], "done": bool(r[2])}

def delete_a_task(task_id: int):
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
            r = cur.fetchone()
            if r is None:
                raise HTTPException(status_code=404, detail={"error": "Unknown id"})
        
            cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
