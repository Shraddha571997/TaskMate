class Task:
    def __init__(self, task_id, description, due_date, status):
        self.task_id = task_id
        self.description = description
        self.due_date = due_date
        self.status = status

    def __str__(self):
        return f"[{self.task_id}] {self.description} | Due: {self.due_date} | Status: {self.status}"
