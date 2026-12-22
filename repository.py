import os, psycopg
from fastapi import HTTPException
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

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
