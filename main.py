import csv
from datetime import date

from inventory import add_item, find_item, show_item
from storage import load_items, save_items


def add_equipment(items):
    kind = input("Type (laptop/arduino): ")
    code = input("Code: ")
    name = input("Name: ")
    add_item(items, kind, code, name)
    print("Item added.")


def view_all(items):
    if not items:
        print("Inventory is empty.")

    for item in items:
        show_item(item)


def choose_item(items):
    # Search, rename, lend and return all start with an equipment code.
    code = input("Code: ")
    item = find_item(items, code)

    if item is None:
        raise ValueError("Code not found.")

    return item


def search_equipment(items):
    item = choose_item(items)
    show_item(item)


def rename_equipment(items):
    item = choose_item(items)
    item.rename(input("New name: "))
    show_item(item)


def lend_equipment(items):
    item = choose_item(items)
    student = input("Student: ")
    item.lend(student, date.today())
    show_item(item)


def return_equipment(items):
    item = choose_item(items)
    item.return_item()
    show_item(item)


def show_overdue(items):
    today = date.today()
    found = False

    for item in items:
        if item.is_overdue(today):
            show_item(item)
            found = True

    if not found:
        print("No overdue loans.")


def main():
    print("Welcome to Lab Equipment Loans!")

    print("Use the menu to borrow a laptop or Arduino kit, return an item, or check overdue loans.")

    try:
        items = load_items()
    except (ValueError, OSError, csv.Error) as error:
        print("Could not load inventory:", error)
        return

    # The functions follow the same order as the numbered menu.
    actions = [
        add_equipment,
        view_all,
        search_equipment,
        rename_equipment,
        lend_equipment,
        return_equipment,
        show_overdue
    ]

    while True:
        print("\n1 Add  2 View all  3 Search  4 Rename")
        print("5 Lend  6 Return  7 Show overdue  0 Save and exit")
        choice = input("Choice: ").strip()

        try:
            if choice == "0":
                save_items(items)
                print("Saved. Goodbye.")
                break

            if choice not in ("1", "2", "3", "4", "5", "6", "7"):
                print("Choose a number from 0 to 7.")
                continue

            # Menu numbers start at 1, but list positions start at 0.
            action = actions[int(choice) - 1]
            action(items)

        except (ValueError, OSError) as error:
            print(error)

if __name__ == "__main__":
    main()