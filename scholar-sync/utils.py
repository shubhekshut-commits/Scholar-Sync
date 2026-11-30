from datetime import date, timedelta

def dashboard_stats(tasks):
    total = len(tasks)
    completed = sum(1 for t in tasks if t["done"])
    pending = total - completed
    overdue = sum(1 for t in tasks if not t["done"] and t["deadline"] < date.today().isoformat())
    percent = round((completed / total) * 100) if total else 0
    return {"total": total, "completed": completed, "pending": pending,
            "overdue": overdue, "percent": percent}

def deadline_alerts(tasks):
    today = date.today()
    alerts = []
    for task in tasks:
        if task["done"]:
            continue
        try:
            due = date.fromisoformat(task["deadline"])
        except ValueError:
            continue
        days = (due - today).days
        if days < 0:
            alerts.append({"task": task["title"], "message": f"Overdue by {abs(days)} day(s)", "kind": "overdue"})
        elif days <= 3:
            label = "Due today" if days == 0 else f"Due in {days} day(s)"
            alerts.append({"task": task["title"], "message": label, "kind": "soon"})
    return alerts
