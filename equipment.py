from datetime import date, timedelta


# Both types of equipment share these details and loan rules.
class Equipment:
    def __init__(self, code, name):
        code = code.strip().upper()
        if not code:
            raise ValueError("Code cannot be blank.")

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
        # The item's class decides how many days to add.
        due = start + timedelta(days=self.loan_days())
        self.restore_loan(student, due)

    def restore_loan(self, student, due):
        if self.__due is not None:
            raise ValueError("Item is already on loan.")

        student = student.strip()
        if not student:
            raise ValueError("Student cannot be blank.")
        if not isinstance(due, date):
            raise ValueError("Invalid due date.")

        self.__student = student
        self.__due = due

    def return_item(self):
        if self.__due is None:
            raise ValueError("Item is already available.")

        self.__student = ""
        self.__due = None

    def is_overdue(self, today):
        if self.__due is None:
            return False

        # The student can still return the item on its due date.
        return today > self.__due


class Laptop(Equipment):
    def loan_days(self):
        return 7


class ArduinoKit(Equipment):
    def loan_days(self):
        return 14