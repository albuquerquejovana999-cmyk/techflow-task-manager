import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from SRC.app import app
def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}
def test_crud_and_priority_filter():
    client = app.test_client()
    create = client.post("/tasks", json={"title": "Entrega", "priority": "high"})
    assert create.status_code == 201
    task_id = create.get_json()["id"]
    filtered = client.get("/tasks?priority=high")
    assert filtered.status_code == 200
    assert len(filtered.get_json()) >= 1
    update = client.put(f"/tasks/{task_id}", json={"done": True})
    assert update.status_code == 200
    assert update.get_json()["done"] is True
    delete = client.delete(f"/tasks/{task_id}")
    assert delete.status_code == 200
