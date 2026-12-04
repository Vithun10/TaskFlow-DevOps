
from flask import Blueprint, current_app, jsonify, redirect, render_template, request, url_for
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

main = Blueprint("main", __name__)

TASKS_CREATED = Counter(
    "taskflow_tasks_created_total",
    "Total number of tasks created"
)


@main.route("/")
def index():
    db = current_app.get_db()
    tasks = db.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    return render_template("index.html", tasks=tasks)


@main.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()

    if title:
        db = current_app.get_db()
        db.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,)
        )
        db.commit()
        TASKS_CREATED.inc()

    return redirect(url_for("main.index"))


@main.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    db = current_app.get_db()
    db.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ?",
        (task_id,)
    )
    db.commit()

    return redirect(url_for("main.index"))


@main.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    db = current_app.get_db()
    db.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    db.commit()

    return redirect(url_for("main.index"))


@main.route("/health")
def health():
    try:
        db = current_app.get_db()
        db.execute("SELECT 1")
        return jsonify({
            "status": "healthy",
            "application": "TaskFlow",
            "database": "connected"
        }), 200

    except Exception:
        return jsonify({
            "status": "unhealthy",
            "application": "TaskFlow"
        }), 500


@main.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }
