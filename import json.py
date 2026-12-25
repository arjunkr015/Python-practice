import json
import os

FILENAME = "/Users/arjunkrishnatre/Desktop/Python/task.json"
PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def load_tasks():
    if os.path.exists(FILENAME) and os.path.getsize(FILENAME) > 0:
        print("File exists")

        with open(FILENAME, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks):
    task = input("Task: ").strip()
    priority = input("Priority (high/medium/low): ").strip().lower()
    if priority not in PRIORITY_ORDER:
        print("Invalid priority, defaulting to 'low'.")
        priority = "low"
    tasks.append({"task": task, "priority": priority, "done": False})
    save_tasks(tasks)
    print(f"Added: {task}")


def view_tasks(tasks):
    if not tasks:
        print("No tasks.")
        return
    sorted_tasks = sorted(tasks, key=lambda t: PRIORITY_ORDER[t["priority"]])
    for i, t in enumerate(sorted_tasks, 1):
        status = "✓" if t["done"] else " "
        print(f"{i}. [{status}] ({t['priority']}) {t['task']}")


def get_sorted_index_map(tasks):
    """Returns tasks sorted by priority, paired with their index in the original list."""
    indexed = list(enumerate(tasks))
    return sorted(indexed, key=lambda pair: PRIORITY_ORDER[pair[1]["priority"]])


def mark_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Task number to mark done: ").strip())
        sorted_pairs = get_sorted_index_map(tasks)
        original_index, _ = sorted_pairs[num - 1]
        tasks[original_index]["done"] = True
        save_tasks(tasks)
        print("Marked done.")
    except (ValueError, IndexError):
        print("Invalid task number.")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Task number to delete: ").strip())
        sorted_pairs = get_sorted_index_map(tasks)
        original_index, _ = sorted_pairs[num - 1]
        removed = tasks.pop(original_index)
        save_tasks(tasks)
        print(f"Deleted: {removed['task']}")
    except (ValueError, IndexError):
        print("Invalid task number.")


def main():
    tasks = load_tasks()
    menu = """
1. Add task
2. View tasks
3. Mark task done
4. Delete task
5. Exit
"""
    while True:
        print(menu)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()