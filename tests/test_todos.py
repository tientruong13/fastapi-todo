import os
import tempfile
from fastapi.testclient import TestClient

# Dùng DB tạm cho test
tmp_db = tempfile.NamedTemporaryFile(delete=False)
os.environ["DATABASE_URL"] = f"sqlite:///{tmp_db.name}"

from main import app  # noqa: E402

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_todo_flow():
    # create
    r = client.post("/todos", json={"title": "Write tests"})
    assert r.status_code == 201
    todo = r.json()
    assert todo["title"] == "Write tests"
    assert todo["completed"] is False

    # list
    r = client.get("/todos")
    assert r.status_code == 200
    items = r.json()
    assert any(i["title"] == "Write tests" for i in items)

    # update
    tid = todo["id"]
    r = client.patch(f"/todos/{tid}", json={"completed": True})
    assert r.status_code == 200
    assert r.json()["completed"] is True

    # delete
    r = client.delete(f"/todos/{tid}")
    assert r.status_code == 204
