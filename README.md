# Lab Equipment Loans

UFP0007 — Option B: Lab Equipment Loans

This Python program keeps track of laptops and Arduino kits that students borrow from a lab. Each item has a unique code. The program records who borrowed it, calculates its due date, and shows which loans are overdue.

## How to run the program

1. Open the project folder in VS Code.
2. Select **Terminal → New Terminal**.
3. On Windows, run `py main.py`. You can also use `python main.py` if that is your Python command.
4. Enter a number from the menu and press Enter.

The program uses Python 3 and its standard library. No extra packages are required.

## Menu options

| Choice | Action | What it does |
|---|---|---|
| 1 | Add | Add a `laptop` or `arduino` using a unique code and a name. |
| 2 | View all | Display all equipment and its loan status. |
| 3 | Search | Find an item by code. For example, `l01` finds `L01`. |
| 4 | Rename | Change the name of an existing item. |
| 5 | Lend | Enter an item code and a student name to start a loan. |
| 6 | Return | Clear the student and due date so the item is available again. |
| 7 | Show overdue | Display active loans whose due dates have passed. |
| 0 | Save and exit | Save the equipment and current loans to `equipment.csv`, then close the program. |

## Loan rules

- Laptops can be borrowed for **7 days** and Arduino kits for **14 days**.
- A loan starts on the day the item is lent. An item due today becomes overdue tomorrow.
- An item already on loan must be returned before another student can borrow it.

## Saving and loading

The program loads `equipment.csv` when it starts. If the file is missing, it starts with an empty inventory. Choose **0 — Save and exit** before closing the terminal to keep your changes. The next time you run the program from the same folder, it loads the saved items, student names, and due dates.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Starts the program, displays the menu, and handles user choices. |
| `equipment.py` | Defines `Equipment`, `Laptop`, and `ArduinoKit` and their loan rules. |
| `inventory.py` | Adds, finds, and displays equipment. |
| `storage.py` | Saves equipment to CSV and loads it at startup. |
| `equipment.csv` | Stores equipment and loan records using fictional data. |
| `TESTPLAN.md` | Records test inputs, expected results, actual results, and pass/fail outcomes. |

## Example: check that a loan was saved

1. Choose **1** and enter `laptop`, an unused code such as `L99`, and `Practice laptop`.
2. Choose **5**, enter `L99`, and lend it to the fictional student `Nova`. Note the due date.
3. Choose **0** to save and exit.
4. Run `py main.py` again and choose **3**. Search for `l99`.
5. Check that the laptop still shows `Nova` and the same due date.