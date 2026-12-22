# Task API
 
A small CRUD REST API for managing a to-do list, built with [FastAPI](https://fastapi.tiangolo.com/) and SQLite. Tasks are stored in a database file (`tasks.db`), so they survive server restarts. Three sample tasks are added automatically the first time the server starts.
 
Each task looks like this:
 
```json
{ "id": 1, "title": "Study Japanese", "done": true }
```
 
## Install & Run
 
Requires Python 3.10+. SQLite is built into Python, so there is nothing extra to set up for the database.
 
```bash
pip install "fastapi[standard]"
```
 
Start the project (one command):
 
```bash
fastapi dev main.py
```
 
The API is now available at http://127.0.0.1:8000, and interactive docs are at http://127.0.0.1:8000/docs.
 
> If the `fastapi` command isn't recognized (common on Windows), use `python -m fastapi dev main.py` instead.
 
On the first start, the app creates `tasks.db`, creates the `tasks` table, and inserts three example tasks. Opening `http://127.0.0.1:8000/tasks` should return them. No manual setup is needed.
 
## Why SQLite?
 
- **Single file:** the whole database is one file, `tasks.db`.
- **Zero setup:** it ships with Python, so there is no server to install or configure.
- **Survives restarts:** unlike a Python list in memory, the data stays after the server stops.
 
## Where the database lives
 
The database file is `tasks.db`, in the folder where the server is started. It is created automatically on first run and is listed in `.gitignore`, so each clone starts fresh with the three example tasks. To reset your own copy, stop the server, delete `tasks.db`, and start it again.
 
## Postgres database (Docker)
 
Assignment 3 moves the data from a SQLite file to a real PostgreSQL server running in Docker. Start it with one command (requires [Docker Desktop](https://www.docker.com/products/docker-desktop/) to be running):
 
```bash
docker run --name taskdb -e POSTGRES_PASSWORD=dev -e POSTGRES_DB=tasks -p 5432:5432 -v taskdata:/var/lib/postgresql/data -d postgres:16
```
 
- `--name taskdb` names the container.
- `-e POSTGRES_PASSWORD=dev` and `-e POSTGRES_DB=tasks` set the password and create a database called `tasks`.
- `-p 5432:5432` makes the database reachable on `localhost:5432`.
- `-v taskdata:/var/lib/postgresql/data` stores the data in a named volume, so it survives restarts.
- `postgres:16` pins Postgres 16, because the latest image uses a different data directory and the container crashes with this command.
 
Check that it's running and open a SQL prompt inside it:
 
```bash
docker ps
docker exec -it taskdb psql -U postgres -d tasks
```
 
Type `\dt` to list tables and `\q` to leave. Stop and restart the container with `docker stop taskdb` and `docker start taskdb`.
 
## Endpoints
 
| Method | Path | Description | Success | Errors |
|--------|------|-------------|---------|--------|
| GET | `/` | API name, version and endpoint list | 200 | |
| GET | `/health` | Health check, returns `{"status": "ok"}` | 200 | |
| GET | `/tasks` | List all tasks | 200 | |
| GET | `/tasks/{task_id}` | Get one task by id | 200 | 404 if the id doesn't exist |
| POST | `/tasks` | Create a task. Body: `{"title": "Buy milk"}`. The id is assigned automatically by SQLite and `done` starts as `false` | 201 | 400 if the title is missing or empty |
| PUT | `/tasks/{task_id}` | Update a task. Body may include `title` (string) and/or `done` (boolean) | 200 | 400 if the body is empty or has the wrong types, 404 if the id doesn't exist |
| DELETE | `/tasks/{task_id}` | Delete a task | 204 (no body) | 404 if the id doesn't exist |
 
Error responses return JSON in this shape:
 
```json
{ "error": "Task 99 not found" }
```
 
## Example
 
Create a task:
 
```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
```
 
Output:
 
```
HTTP/1.1 201 Created
date: Thu, 17 Dec 2026 02:07:13 GMT
server: uvicorn
content-length: 40
content-type: application/json
 
{"id":4,"title":"Buy milk","done":false}
```
 
> On Windows PowerShell, use `curl.exe` and escape the quotes: `curl.exe -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d "{\"title\":\"Buy milk\"}"`
 
## Swagger UI
 
Interactive docs are generated automatically at http://127.0.0.1:8000/docs while the server is running.
 
![Swagger UI showing all endpoints](swagger.JPG)
 
## Exploring the database
 
The API and [DB Browser for SQLite](https://sqlitebrowser.org/) read the same `tasks.db` file, so a change made by hand shows up in the API right away, with no server restart and no syncing.
 
The `tasks` table open in DB Browser:
 
![tasks.db open in DB Browser for SQLite](db-browser.png)
 
Query run by hand in the **Execute SQL** tab (followed by **Write Changes**):
 
```sql
UPDATE tasks SET done = 1;
```
 
It marked every task as completed, and `GET /tasks` immediately returned `"done": true` for all of them.
 
## Development history
 
This project started as an in-memory API (Assignment 1, commits in this repo). The step-by-step commits for the SQLite stages are in a separate repo: [Week 2 database project](https://github.com/YOUR-USERNAME/YOUR-WEEK2-REPO).
 
