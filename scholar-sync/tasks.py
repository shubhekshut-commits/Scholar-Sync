import json, os, uuid
from datetime import date
DATA_FILE = os.path.join("data", "tasks.json")

def load_tasks():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []

def _save(tasks):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)

def user_tasks(username):
    tasks = [t for t in load_tasks() if t["username"] == username]
    return sorted(tasks, key=lambda t: (t["done"], t["deadline"], {"High": 0, "Medium": 1, "Low": 2}.get(t["priority"], 1)))

def add_task(username, title, subject, deadline, priority):
    tasks = load_tasks()
    tasks.append({"id": uuid.uuid4().hex[:10], "username": username, "title": title,
                  "subject": subject, "deadline": deadline, "priority": priority,
                  "done": False})
    _save(tasks)

def update_task(username, task_id, done=True):
    tasks = load_tasks()
    for task in tasks:
        if task["username"] == username and task["id"] == task_id:
            task["done"] = done
            break
    _save(tasks)

def delete_task(username, task_id):
    tasks = [t for t in load_tasks() if not (t["username"] == username and t["id"] == task_id)]
    _save(tasks)
