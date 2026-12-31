# Task API
 
A small CRUD REST API for managing a to-do list, built with [FastAPI](https://fastapi.tiangolo.com/) and PostgreSQL. The API and the database each run in their own Docker container, and one command starts both. Tasks are stored in a Postgres volume, so they survive restarts. Three example tasks are added automatically the first time the stack starts.
 
Each task looks like this:
 
```json
{ "id": 1, "title": "Study Japanese", "done": true }
```
 
## Run it (one command)
 
Requires [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Podman) to be running. Nothing else needs to be installed.
 
```bash
git clone https://github.com/gmmanaig/CRUD-API.git
cd CRUD-API
cp .env.example .env && docker compose up
```
 
On Windows PowerShell, use `copy .env.example .env && docker compose up`.
 
The first start builds the API image and creates the database, so it takes a minute. When it's ready:
 
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
 
Check it with:
 
```bash
curl -i http://localhost:8000/tasks
```
 
It should return `200` and the three example tasks. No manual database setup is needed: on startup the API creates the `tasks` table if it doesn't exist and seeds the three examples only when the table is empty.
 
Stop everything with `docker compose down`. Your tasks are kept in the `taskdata` volume, so they are still there after the next `docker compose up`. To wipe the data and start fresh, run `docker compose down -v`.
 
## Configuration
 
Settings come from a `.env` file, which is git-ignored so passwords never reach GitHub. `.env.example` is committed and lists every variable with a placeholder value. Copy it to `.env` and fill in your own values.
 
| Variable | What it is | Example |
|----------|------------|---------|
| `DATABASE_URL` | Connection string the API uses to reach Postgres | `postgres://postgres:your_password@db:5432/tasks` |
 
Inside Docker Compose the database host is the service name `db`, not `localhost`.
 
## Endpoints
 
| Method | Path | Description | Success | Errors |
|--------|------|-------------|---------|--------|
| GET | `/` | API name, version and endpoint list | 200 | |
| GET | `/health` | Health check, returns `{"status": "ok"}` | 200 | |
| GET | `/tasks` | List all tasks | 200 | |
| GET | `/tasks/{task_id}` | Get one task by id | 200 | 404 if the id doesn't exist |
| POST | `/tasks` | Create a task. Body: `{"title": "Buy milk"}`. The id is assigned by Postgres and `done` starts as `false` | 201 | 400 if the title is missing or empty |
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
date: Thu, 31 Dec 2026 02:07:13 GMT
server: uvicorn
content-length: 40
content-type: application/json
 
{"id":4,"title":"Buy milk","done":false}
```
 
> On Windows PowerShell, use `curl.exe` and escape the quotes: `curl.exe -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d "{\"title\":\"Buy milk\"}"`
 
## Swagger UI
 
Interactive docs are generated automatically at http://localhost:8000/docs while the stack is running.
 
![Swagger UI showing all endpoints](swagger.JPG)
 
## Looking inside the database
 
With the stack running, open a SQL prompt inside the database container:
 
```bash
docker compose exec db psql -U postgres -d tasks
```
 
Then list the tables and read the rows:
 
```sql
\dt
SELECT * FROM tasks;
```
 
Type `\q` to leave. The data stored in Postgres:
 
![tasks table in Postgres](db-screenshot.PNG)
 
## Development history
 
This repo started as an in-memory API (Assignment 1) and moved to SQLite (Assignment 2), then to Postgres in Docker (this version). The step-by-step commits for the SQLite stages are in a separate repo: [Week 2 database project](https://github.com/YOUR-USERNAME/YOUR-WEEK2-REPO).
 
