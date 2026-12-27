def delete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, 1):
        print(i, task)

    choice = int(input("Enter task number to delete: "))

    if 1 <= choice <= len(tasks):
        tasks.pop(choice - 1)
        print("Task deleted successfully!")
    else:
        print("Invalid task number.")

def complete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, 1):
        print(i, task)

    choice = int(input("Enter task number to complete: "))

    if 1 <= choice <= len(tasks):
        print("Task completed:", tasks[choice - 1])
    else:
        print("Invalid task number.")
