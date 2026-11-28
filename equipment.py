from datetime import date, timedelta


# Store the details shared by all equipment.
class Equipment:
    def __init__(self, code, name):
        code = code.strip().upper()
        if not code:
            raise ValueError("ID cannot be blank.")

        self.__code = code
        self.rename(name)
        self.__student = ""
        self.__due = None

    def get_code(self):
        return self.__code

    def get_name(self):
        return self.__name

    def get_student(self):
        return self.__student

    def get_due(self):
        return self.__due

    def rename(self, name):
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be blank.")
        self.__name = name

    def loan_days(self):
        return 1

    def lend(self, student, start):
        if self.__due is not None:
            raise ValueError("Item is already on loan.")

        student = student.strip()
        if not student:
            raise ValueError("Student name cannot be blank.")

        # Use this item's loan period to calculate its due date.
        due = start + timedelta(days=self.loan_days())
        self.__student = student
        self.__due = due
   
    def return_item(self):
        # An item with no due date is already available.
        if self.__due is None:
            raise ValueError("Item is already available.")

        # Clear the student name and due date so the item can be borrowed again.
        self.__student = ""
        self.__due = None


# Each child class sets its own loan period.
class Laptop(Equipment):
    def loan_days(self):
        return 7


class ArduinoKit(Equipment):
    def loan_days(self):
        return 14