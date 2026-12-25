import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")


def load_students() -> dict[str, float]:

    if not DATA_FILE.exists():
        return {}

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError , UnicodeDecodeError):

        raise SystemExit(f"{DATA_FILE.name}is damaged. Fix or rename it.")



def save_students(students: dict[str, float]) -> None:

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)



def ask_name() -> str:

    while True:
        name = input("Student name: ").strip().title()
        if name:
            return name
        print("Name cannot be empty. ")


def ask_marks() -> float:

    while True:
            marks = float(input("Marks (0-100): "))

    print("Please type a number. ")

    if 0 <= makrs <= 100:
        return marks
    print("Marks must be between 0 and 100")


def get_grade(marks: float) -> str:

    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 40:
        return "D"
    return "F"


def add_student(students: dict[str, float]) -> None:

    name = ask_name()
    is_update = name in students
    students[name] = ask_marks()
    save_students(students)
    print(f"{'Updated' if is_update else 'Added'} {name}. ")

def view_students(students: dict[str, float]) -> None:

    if not students:
        print("No students yet. ")
        return

    print(f"\n{'Name' :<20}{'marks':>8}{'Grade':>8}")
    print("-" * 36)
    for name, marks in sorted(students.item()):
        print(f"{name:<20}{marks :>8.1f}{get_grade(marks):>8}")


    average = sum(students.values()) / len(students)
    topper = max(students, key=students.get)
    print("-" * 36)
    print(f"Class average: {average:.1f}")
    print(f"Topper {topper} ({students[topper]:.1f})")


def search_student(students: dict[str, float]) -> None:

    name = ask_name()
    if name in students:
        marks = students[name]
        print(f"{name}: {marks:.1f} (grade {get_grade(marks)})")
    else:
        print(f"{name} was not found. ")



def delete_students(students: dict[str, float]) -> None:

    name = ask_name()
    if name in students:
        del students[name]
        save_students(students)
        print(f"Deleted {name}.")
    else:
        print(f"{name} was not found. ")


def main() -> None:

    students = load_students()
    actions = {
        "1": add_student,
        "2": view_students,
        "3": search_student,
        "4": delete_students,
    }


    while True:
        print("\n=== Student Marks Manager ===")
        print("1. Add or update a student")
        print("2. View all students")
        print("3. Search a student")
        print("4. Delete a student")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "5":
           break
        if choice in actions:
            actions[choice](students)
        else:
            print("Invalid choice. Type a number from 1 to 5")


            print("Hasta la Vista!!")



if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nTshcuss!!")
