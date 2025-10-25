class Task: 
    def __init__(self, task_id, title, description, priority, due_date, assigned_to=None, status="To Do"):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.assigned_to = assigned_to
        self.status = status
        self.priority = priority
        self.due_date = due_date

    def update_status(self, new_status):
        if new_status in ["To Do", "In Progress", "Done"]:
            self.status = new_status
        else:
            print("Invalid status value.")

    def update_priority(self, new_priority):
        if new_priority in ["Low", "Medium", "High"]:
            self.priority = new_priority
        else:
            print("Invalid priority value.")

    def assign_to(self, user):
        self.assigned_to = user  

    def display_info(self):
        return (
            f"\nTask ID: {self.task_id}\n"
            f"Title: {self.title}\n"
            f"Description: {self.description}\n"
            f"Status: {self.status}\n"
            f"Priority: {self.priority}\n"
            f"Due Date: {self.due_date}\n"
            f"Assigned To: {self.assigned_to.name if self.assigned_to else 'None'}\n"
        )
