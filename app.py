from flask import Flask, render_template, request, redirect
from todo_logic import TodoApp

app = Flask(__name__)
todo = TodoApp()

@app.route("/")
def index():
    tasks = todo.list_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title")
    priority = int(request.form.get("priority", 0))
    due_date = request.form.get("due_date")

    if title:
        todo.create_task(title, priority, due_date)

    return redirect("/")

@app.route("/toggle/<int:task_id>")
def toggle(task_id):
    todo.toggle_complete(task_id)
    return redirect("/")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    todo.delete_task(task_id)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

