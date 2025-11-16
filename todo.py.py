def load_tasks(filename):
    try:
        with open(filename, "r") as f:
            tasks = [line.strip() for line in f]
        return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks, filename):
    with open(filename, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def main():
    filename = "tasks.txt"
    tasks = load_tasks(filename)
    
    while True:
        print("\n--- To-Do List ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Choose option (1/2/3/4): ")

        if choice == '1':
            if not tasks:
                print("No tasks found.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
        elif choice == '2':
            new_task = input("Enter new task: ")
            tasks.append(new_task)
            save_tasks(tasks, filename)
            print("Task added.")
        elif choice == '3':
            if not tasks:
                print("No tasks to remove.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
                idx = int(input("Enter task number to remove: ")) - 1
                if 0 <= idx < len(tasks):
                    removed = tasks.pop(idx)
                    save_tasks(tasks, filename)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid task number.")
        elif choice == '4':
            print("Exiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()

