from flask import Flask, jsonify, request
app = Flask(__name__)
TASKS = []
NEXT_ID = 1
VALID_PRIORITIES = {"low", "medium", "high"}
@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200
@app.get("/tasks")
def list_tasks():
    priority = request.args.get("priority")
    if priority:
        return jsonify([t for t in TASKS if t["priority"] == priority]), 200
    return jsonify(TASKS), 200
@app.post("/tasks")
def create_task():
    global NEXT_ID
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    priority = (data.get("priority") or "medium").lower()
    if not title:
        return jsonify({"error": "title is required"}), 400
    if priority not in VALID_PRIORITIES:
        return jsonify({"error": "invalid priority"}), 400
    task = {
        "id": NEXT_ID,
        "title": title,
        "priority": priority,
        "done": False,
    }
    NEXT_ID += 1
    TASKS.append(task)
    return jsonify(task), 201
@app.put("/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    for task in TASKS:
        if task["id"] == task_id:
            if "title" in data and str(data["title"]).strip():
                task["title"] = str(data["title"]).strip()
            if "priority" in data:
                prio = str(data["priority"]).lower()
                if prio not in VALID_PRIORITIES:
                    return jsonify({"error": "invalid priority"}), 400
                task["priority"] = prio
            if "done" in data:
                task["done"] = bool(data["done"])
            return jsonify(task), 200
    return jsonify({"error": "task not found"}), 404
@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    for i, task in enumerate(TASKS):
        if task["id"] == task_id:
            TASKS.pop(i)
            return jsonify({"deleted": task_id}), 200
    return jsonify({"error": "task not found"}), 404
