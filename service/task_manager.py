from dto.task import Task
from dto.user import User
import uuid

class TaskManager:
    def __init__(self):
        self.tasks = {}  
        self.users = {}

    def create_task(self, title, description, priority, due_date):
        task_id = str(uuid.uuid4())
        new_task = Task(task_id, title, description, priority, due_date)
        self.tasks[task_id] = new_task
        return task_id

    def delete_task(self, task_id):
        if task_id in self.tasks:
            task = self.tasks[task_id]
            if task.assigned_to:
                task.assigned_to.remove_task(task_id)
            del self.tasks[task_id]
            print("Task deleted.")
        else:
            print("Task not found.")

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def list_all_tasks(self):
        return list(self.tasks.values())

    def list_tasks_by_user(self, user_id):
        user = self.users.get(user_id)
        if user:
            return user.task_list
        else:
            print("User not found.")
            return []

    def list_tasks_by_status(self, status):
        return [task for task in self.tasks.values() if task.status == status]

    def create_user(self, name, email):
        new_user = User(name, email)
        self.users[new_user.user_id] = new_user
        return new_user.user_id

    def assign_task_to_user(self, task_id, user_id):
        task = self.tasks.get(task_id)
        user = self.users.get(user_id)

        if task and user:
            if task.assigned_to:
                task.assigned_to.remove_task(task_id)
            task.assign_to(user)
            user.add_task(task)
            print("Task assigned successfully.")
        else:
            print("Task or User not found.")

