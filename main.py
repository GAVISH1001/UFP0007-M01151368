from datetime import date
from equipment import Laptop, ArduinoKit

def main():
    laptop = Laptop("L01", "Demo laptop")
    kit = ArduinoKit("A01", "Arduino Uno")

    print(laptop.get_name(), "-", laptop.loan_days(), "days")
    print(kit.get_name(), "-", kit.loan_days(), "days")

    # Lend the laptop and display its due date//Testing
    laptop.lend("Nova", date(2026, 11, 28))
    print(laptop.get_name(), "is on loan to", laptop.get_student())
    print("Due date:", laptop.get_due())

    # Return the laptop and check that both loan details were cleared.
    laptop.return_item()
    print("Loan cleared:", laptop.get_student() == "" and laptop.get_due() is None)


if __name__ == "__main__":
    main()