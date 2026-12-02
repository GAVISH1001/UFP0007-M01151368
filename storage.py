import csv
from datetime import date
from os import replace

from equipment import Laptop
from inventory import add_item

HEADER = ["kind", "id", "name", "student", "due"]

def save_items(items):
    # Write the whole list before replacing the previous save.
    with open("equipment.tmp", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(HEADER)

        for item in items:
            if isinstance(item, Laptop):
                kind = "laptop"
            else:
                kind = "arduino"

            writer.writerow([
                kind,
                item.get_code(),
                item.get_name(),
                item.get_student(),
                item.get_due()
            ])

    replace("equipment.tmp", "equipment.csv")


def load_items():
    items = []
    try:
        with open("equipment.csv", newline="", encoding="utf-8") as file:
            rows = csv.reader(file, strict=True)
            header = next(rows, None)

            # Older saves used "borrower" for the student column.
            old_header = ["kind", "id", "name", "borrower", "due"]
            if header != HEADER and header != old_header:
                raise ValueError("Unexpected CSV header.")

            for kind, code, name, student, due in rows:
                item = add_item(items, kind, code, name)
                if student or due:
                    item.restore_loan(student, date.fromisoformat(due))

    except FileNotFoundError:
        print("Starting with an empty inventory.")

    return items
