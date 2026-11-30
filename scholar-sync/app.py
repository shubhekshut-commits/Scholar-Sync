from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from auth import register_user, authenticate_user
from tasks import load_tasks, add_task, update_task, delete_task, user_tasks
from utils import dashboard_stats, deadline_alerts
from datetime import date

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"

@app.route("/")
def index():
    return redirect(url_for("dashboard") if session.get("username") else url_for("login"))

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        display_name = request.form.get("display_name", "").strip()
        password = request.form.get("password", "")
        ok, message = register_user(username, display_name, password)
        if ok:
            flash("Account created. You can now sign in.", "success")
            return redirect(url_for("login"))
        flash(message, "error")
    return render_template("auth.html", mode="signup")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = authenticate_user(username, password)
        if user:
            session["username"] = username
            session["display_name"] = user.get("display_name") or username
            return redirect(url_for("dashboard"))
        flash("Incorrect username or password.", "error")
    return render_template("auth.html", mode="login")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if not session.get("username"):
        return redirect(url_for("login"))
    tasks = user_tasks(session["username"])
    stats = dashboard_stats(tasks)
    alerts = deadline_alerts(tasks)
    return render_template("dashboard.html", tasks=tasks, stats=stats, alerts=alerts,
                           display_name=session.get("display_name", "Student"),
                           today=date.today().isoformat())

@app.route("/tasks", methods=["POST"])
def create_task():
    if not session.get("username"):
        return redirect(url_for("login"))
    title = request.form.get("title", "").strip()
    subject = request.form.get("subject", "").strip()
    deadline = request.form.get("deadline", "").strip()
    priority = request.form.get("priority", "Medium")
    if not title or not subject or not deadline:
        flash("Please complete all task fields.", "error")
    else:
        add_task(session["username"], title, subject, deadline, priority)
        flash("Task added to your list.", "success")
    return redirect(url_for("dashboard"))

@app.route("/tasks/<task_id>/complete", methods=["POST"])
def complete_task(task_id):
    if not session.get("username"):
        return jsonify({"error": "Unauthorized"}), 401
    update_task(session["username"], task_id, done=True)
    return redirect(url_for("dashboard"))

@app.route("/tasks/<task_id>/delete", methods=["POST"])
def remove_task(task_id):
    if not session.get("username"):
        return redirect(url_for("login"))
    delete_task(session["username"], task_id)
    flash("Task deleted.", "success")
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    app.run(debug=True)
