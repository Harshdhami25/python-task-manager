from src.models import Task

class TaskManager:
    def __init__(self, db):
        self.db = db
        self.tasks = self.db.load_tasks()

    def add_task(self, title, description, priority="Medium"):
        task = Task(title, description, priority)
        self.tasks.append(task.to_dict())
        self.db.save_tasks(self.tasks)
        return "Task added successfully."

    def list_tasks(self):
        return self.tasks

    def mark_completed(self, title):
        for task in self.tasks:
            if task["title"].lower() == title.lower():
                task["completed"] = True
                self.db.save_tasks(self.tasks)
                return "Task marked as completed."
        return "Task not found."

    def delete_task(self, title):
        filtered = [t for t in self.tasks if t["title"].lower() != title.lower()]
        if len(filtered) == len(self.tasks):
            return "Task not found."

        self.tasks = filtered
        self.db.save_tasks(self.tasks)
        return "Task deleted."

    def search(self, keyword):
        return [t for t in self.tasks if keyword.lower() in t["title"].lower()]
