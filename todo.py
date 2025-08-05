import os
def select_file():
    print("1. Use default file (tasks.txt)")
    print("2. Create/use a new file")
    choice = input("Select an option (1/2): ").strip()
    if choice == '1':
        return "tasks.txt"
    elif choice == '2':
        filename = input("Enter the new file name (with .txt): ").strip()
        if not filename.endswith(".txt"):
            filename += ".txt"
        if not os.path.exists(filename):
            with open(filename, "w") as f:
                pass  # Create empty file
            print(f"New file '{filename}' created.\n")
        else:
            print(f"Using existing file '{filename}'.\n")
        return filename
    else:
        print("Invalid option. Using default file 'tasks.txt'.")
        return "tasks.txt"
def load_tasks(filename):
    try:
        with open(filename, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        tasks = []
    return tasks
def save_tasks(tasks, filename):
    with open(filename, "w") as file:
        for task in tasks:
            file.write(task + "\n")
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.\n")
    else:
        print("\nYour To-Do List:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task}")
        print()
def add_task(tasks, filename):
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks, filename)
        print(f"Task added: {task}\n")
    else:
        print("Empty task not added.\n")
def remove_task(tasks, filename):
    view_tasks(tasks)
    if tasks:
        try:
            index = int(input("Enter the task number to remove: "))
            if 1 <= index <= len(tasks):
                removed = tasks.pop(index - 1)
                save_tasks(tasks, filename)
                print(f"Removed task: {removed}\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid number.\n")
def main():
    filename = select_file()
    tasks = load_tasks(filename)
    while True:
        print("To-Do List Menu:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()
        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks, filename)
        elif choice == '3':
            remove_task(tasks, filename)
        elif choice == '4':
            print("To-do List exited")
            break
        else:
            print("Invalid choice. Please enter 1-4.\n")
if __name__ == "__main__":
    main()
