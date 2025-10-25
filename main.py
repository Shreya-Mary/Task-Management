from service.task_manager import TaskManager

def main():
    tm = TaskManager()
    print("Welcome to the Task Management System!")

    while True:
        print("\nMenu:")
        print("1. Create a new user")
        print("2. Add a new task")
        print("3. Assign a task to a user")
        print("4. Update task's status")
        print("5. View all tasks")
        print("6. View tasks assigned to a user")
        print("7. View tasks by status")
        print("8. Delete a task")
        print("9. Exit the system")

        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                name = input("User's name: ").strip()
                email = input("User's email: ").strip()
                user_id = tm.create_user(name, email)
                print(f"User created with ID: {user_id}")

            elif choice == "2":
                title = input("Task title: ").strip()
                description = input("Description: ").strip()
                due_date = input("Due date (YYYY-MM-DD): ").strip()
                priority = input("Priority (Low / Medium / High): ").strip().capitalize()

                if priority not in ["Low", "Medium", "High"]:
                    print("Invalid priority level.")
                    continue

                task_id = tm.create_task(title, description, priority, due_date)
                print(f"Task created with ID: {task_id}")

            elif choice == "3":
                task_id = input("Task ID: ").strip()
                user_id = input("User ID: ").strip()
                tm.assign_task_to_user(task_id, user_id)

            elif choice == "4":
                task_id = input("Task ID: ").strip()
                new_status = input("New status (To Do / In Progress / Done): ").strip().title()

                if new_status not in ["To Do", "In Progress", "Done"]:
                    print("Invalid status value.")
                    continue

                task = tm.get_task(task_id)
                if task:
                    task.update_status(new_status)
                    print("Task status updated.")
                else:
                    print("Task not found.")

            elif choice == "5":
                tasks = tm.list_all_tasks()
                if tasks:
                    for task in tasks:
                        print(task.display_info())
                else:
                    print("No tasks found.")

            elif choice == "6":
                user_id = input("User ID: ").strip()
                tasks = tm.list_tasks_by_user(user_id)
                if tasks:
                    for task in tasks:
                        print(task.display_info())
                else:
                    print("No tasks for this user.")

            elif choice == "7":
                status = input("Status (To Do / In Progress / Done): ").strip().title()
                tasks = tm.list_tasks_by_status(status)
                if tasks:
                    for task in tasks:
                        print(task.display_info())
                else:
                    print("No tasks with this status.")

            elif choice == "8":
                task_id = input("Task ID to delete: ").strip()
                tm.delete_task(task_id)

            elif choice == "9":
                print("Exiting the system. Goodbye!")
                break

            else:
                print("Invalid option. Please select from 1 to 9.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
