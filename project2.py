import json
import os

FILENAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return {}


def save_contacts(contacts):
    with open(FILENAME, "w") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts):
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    contacts[name] = phone
    save_contacts(contacts)
    print(f"Added {name}.")


def view_contacts(contacts):
    if not contacts:
        print("No contacts saved.")
        return
    for name, phone in contacts.items():
        print(f"{name}: {phone}")


def delete_contact(contacts):
    name = input("Name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"Deleted {name}.")
    else:
        print("Not found.")


def search_contact(contacts):
    name = input("Name to search: ").strip()
    print(contacts.get(name, "Not found."))


def main():
    contacts = load_contacts()
    menu = """
1. Add contact
2. View all
3. Search
4. Delete
5. Exit
"""
    while True:
        print(menu)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()