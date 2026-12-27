# To-Do List Manager

tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append(taskk)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(i, task)

print("Welcome to To-Do List Manager")
