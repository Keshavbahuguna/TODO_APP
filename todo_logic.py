import pickle
import os
from datetime import datetime

class Task:
    def __init__(self, id, title, priority=0, due_date=None, completed=False):
        self.id = id
        self.title = title
        self.priority = priority
        self.due_date = due_date  # YYYY-MM-DD format
        self.completed = completed
        self.created_at = datetime.now().isoformat()

class TodoApp:
    def __init__(self, storage_file="tasks.pkl"):
        self.storage_file = storage_file
        self.tasks = {}
        self.next_id = 1
        self.load()

    def load(self):
        # If file exists, load tasks
        if os.path.exists(self.storage_file):
            with open(self.storage_file, "rb") as f:
                data = pickle.load(f)
                self.tasks = data.get("tasks", {})
                self.next_id = data.get("next_id", 1)

    def save(self):
        with open(self.storage_file, "wb") as f:
            pickle.dump({"tasks": self.tasks, "next_id": self.next_id}, f)

    def create_task(self, title, priority=0, due_date=None):
        task = Task(self.next_id, title, priority, due_date)
        self.tasks[self.next_id] = task
        self.next_id += 1
        self.save()

    def delete_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            self.save()

    def toggle_complete(self, task_id):
        if task_id in self.tasks:
            self.tasks[task_id].completed = not self.tasks[task_id].completed
            self.save()

    def list_tasks(self):
        # Sort by due_date ascending, then by priority descending
        return sorted(
            self.tasks.values(),
            key=lambda t: ((t.due_date or "9999-12-31"), -t.priority)
        )
