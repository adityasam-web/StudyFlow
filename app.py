from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "studyflow-dev-key"
DB_PATH = Path(__file__).with_name("studyflow.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                subject TEXT NOT NULL,
                due_date TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium',
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def index():
    with get_db() as conn:
        tasks = conn.execute("""
            SELECT * FROM tasks
            ORDER BY completed ASC,
                     CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END,
                     due_date ASC, id DESC
        """).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        completed = conn.execute("SELECT COUNT(*) FROM tasks WHERE completed=1").fetchone()[0]
        pending = total - completed
        subjects = conn.execute("SELECT DISTINCT subject FROM tasks ORDER BY subject").fetchall()

    progress = round((completed / total) * 100) if total else 0
    return render_template("index.html", tasks=tasks, total=total,
                           completed=completed, pending=pending,
                           progress=progress, subjects=subjects)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    subject = request.form.get("subject", "").strip()
    due_date = request.form.get("due_date", "").strip()
    priority = request.form.get("priority", "Medium")

    if not title or not subject or not due_date:
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("index"))

    if priority not in ("Low", "Medium", "High"):
        priority = "Medium"

    with get_db() as conn:
        conn.execute(
            "INSERT INTO tasks (title, subject, due_date, priority) VALUES (?, ?, ?, ?)",
            (title, subject, due_date, priority)
        )
    flash("Study task added successfully!", "success")
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    with get_db() as conn:
        conn.execute("""
            UPDATE tasks SET completed = CASE completed WHEN 1 THEN 0 ELSE 1 END
            WHERE id = ?
        """, (task_id,))
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    flash("Task deleted.", "success")
    return redirect(url_for("index"))

@app.route("/clear-completed", methods=["POST"])
def clear_completed():
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE completed = 1")
    flash("Completed tasks cleared.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
