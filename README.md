# FastAPI TODO

A compact TODO API built with **FastAPI + SQLModel + SQLite**, with **pytest**, **Docker**, and **GitHub Actions CI**.  
Goal: demonstrate **Python backend**, **testing**, **CI/CD**, **documentation**, and **cloud deployment** readiness.

## Features
- CRUD for `/todos` (title, completed, created_at)
- Health check at `/health`
- Auto-creates a local SQLite DB on startup
- Interactive API docs at `/docs` (Swagger UI)
- Tests with **pytest**, CI runs automatically on GitHub
- Ready-to-use **Dockerfile**

## Tech Stack
- **FastAPI**, **SQLModel** (SQLite)
- **Uvicorn**
- **pytest**
- **Docker**
- **GitHub Actions** (CI)

---

## Getting Started

### Prerequisites
- Python **3.11+**
- `pip`
- (optional) Docker

### Setup & Run (development)
```bash
# clone the repo
git clone https://github.com/<your-username>/fastapi-todo.git
cd fastapi-todo

# create venv & install deps
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

# (optional) use a custom DB for dev
export DATABASE_URL="sqlite:///./dev.db"

# run with hot reload
uvicorn main:app --reload
```

Open **http://127.0.0.1:8000/docs** (Swagger UI).  
OpenAPI JSON: **http://127.0.0.1:8000/openapi.json**

---

## Testing
```bash
pytest -q
```
> Note: tests use a **temporary SQLite** DB via `DATABASE_URL`.  
> If CI complains about `httpx`, add to `requirements.txt`:
> ```
> httpx==0.27.0
> ```
> then `pip install -r requirements.txt`.

---

## Docker
```bash
# build image
docker build -t fastapi-todo .

# run container
docker run -p 8000:8000 fastapi-todo

# visit http://127.0.0.1:8000/docs
```

---

## API

### Health
```
GET /health
200 -> {"status":"ok"}
```

### Todo model
```json
{
  "id": 1,
  "title": "Write tests",
  "completed": false,
  "created_at": "2025-08-26T18:20:00Z"
}
```

### Endpoints
- `GET /todos?skip=0&limit=50` – List todos (with pagination)
- `POST /todos` – Create
  - Body: `{"title": "Write tests"}`
- `PATCH /todos/{id}` – Partial update
  - Example body: `{"completed": true}` or `{"title": "New title"}`
- `DELETE /todos/{id}` – Delete (204 No Content)

#### `curl` examples
```bash
# health
curl http://127.0.0.1:8000/health

# create
curl -X POST http://127.0.0.1:8000/todos   -H "Content-Type: application/json"   -d '{"title":"Write tests"}'

# list
curl http://127.0.0.1:8000/todos

# update
curl -X PATCH http://127.0.0.1:8000/todos/1   -H "Content-Type: application/json"   -d '{"completed": true}'

# delete
curl -X DELETE http://127.0.0.1:8000/todos/1
```

---

## Configuration

### Environment variables
- `DATABASE_URL` (optional) – default `sqlite:///./app.db`  
  Example for PostgreSQL (deployment):  
  `DATABASE_URL=postgresql+psycopg2://user:pass@host:5432/dbname`

> **SQLite** needs `check_same_thread=False`; this is already handled in the source code.

---

## Project Structure
```
fastapi-todo/
├── .github/workflows/ci.yml     # CI: install deps + run pytest
├── tests/
│   └── test_todos.py            # unit/integration tests
├── Dockerfile                   # build & run uvicorn
├── main.py                      # FastAPI app
├── requirements.txt             # dependencies
└── .gitignore
```

---

## CI (GitHub Actions)
The `CI` workflow runs on push/PR to `main`:
- Setup Python 3.11
- Install dependencies
- Run `pytest -q`

Check results in your repo’s **Actions** tab.

---

## Deployment Tips

### Render / Railway / Fly.io (Python App)
- Build directly from GitHub.
- **Start command:**  
  `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Configure env vars as needed (e.g., `DATABASE_URL`).
- Verify `/health` & `/docs` after deploy.

### Docker on a VM/VPS
- Push the image to a registry or build on the server.
- Run:
  ```bash
  docker run -d -p 80:8000 --name fastapi-todo fastapi-todo
  ```
- Use Nginx/Caddy as a reverse proxy if you need HTTPS.

---

## Why this repo matches the JD
- **Develop & maintain web/backends:** clean FastAPI CRUD service.
- **Cloud & infra:** Dockerfile and production run command provided.
- **Best practices:** type hints, request/response models, pagination, proper HTTP codes.
- **Reliability & tests:** pytest covers the main flow; CI runs on every push.
- **Documentation:** README + Swagger/OpenAPI + deploy guidance.

---

## License
MIT
