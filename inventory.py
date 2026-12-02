from equipment import Laptop, ArduinoKit

def find_item(items, code):
    code = code.strip().upper()
    for item in items:
        if item.get_code() == code:
            return item
    return None


def add_item(items, kind, code, name):
    if find_item(items, code) is not None:
        raise ValueError("Code already exists.")

    kind = kind.strip().lower()
    if kind == "laptop":
        item = Laptop(code, name)
    elif kind == "arduino":
        item = ArduinoKit(code, name)
    else:
        raise ValueError("Choose laptop or arduino.")

    items.append(item)
    return item


def show_item(item):
    print(item.get_code(), "-", item.get_name())
    if item.get_due() is None:
        print("Available")
    else:
        print("On loan to", item.get_student(), "- due", item.get_due())
