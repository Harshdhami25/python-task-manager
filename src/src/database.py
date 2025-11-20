import json
import os

class Database:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        if not os.path.exists(filename):
            with open(filename, "w") as file:
                json.dump([], file)

    def load_tasks(self):
        with open(self.filename, "r") as file:
            return json.load(file)

    def save_tasks(self, tasks):
        with open(self.filename, "w") as file:
            json.dump(tasks, file, indent=4)

