from task import Task
tasks = []

def create_task():
    task_id = input("Enter Task ID: ")
    description = input("Enter Task Description: ")
    due_date = input("Enter Due Date (YYYY-MM-DD): ")
    status = input("Enter Status (Pending/Completed): ")
    task = Task(task_id, description, due_date, status)
    tasks.append(task)
    print(" Task added successfully.\n")

def read_tasks():
    if not tasks:
        print("No tasks found.\n")
    else:
        print("\n Task List:")
        for task in tasks:
            print(task)
        print()

def update_task():
    task_id = input("Enter Task ID to update: ")
    for task in tasks:
        if task.task_id == task_id:
            task.description = input("Enter new description: ")
            task.due_date = input("Enter new due date (YYYY-MM-DD): ")
            task.status = input("Enter new status: ")
            print(" Task updated successfully.\n")
            return
    print(" Task not found.\n")

def delete_task():
    task_id = input("Enter Task ID to delete: ")
    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)
            print("Task deleted successfully.\n")
            return
    print(" Task not found.\n")
