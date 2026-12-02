# Lab Equipment Loans

**UFP0007 — Option B: Lab Equipment Loans**

This program helps a lab assistant track laptops and Arduino kits borrowed by students. It records who borrowed each item, calculates when it is due, and shows which loans are overdue. The sample data is fictional.

## How to run the program from the ZIP

1. Right-click the downloaded ZIP file and select **Extract All**.
2. Open the extracted folder. If there is another folder inside it, open that folder until you see `main.py`, `equipment.py`, `inventory.py`, and `storage.py` together.
3. In VS Code, choose **File → Open Folder** and select the folder containing `main.py`.
4. Choose **Terminal → New Terminal**.
5. On Windows, run:

   ```powershell
   py main.py
   ```

   If your computer uses the `python` command instead, run `python main.py`.

6. Enter a menu number and press **Enter**. When finished, choose **0** to save and exit.

Python 3 is required. The program uses only the Python standard library. Keep the files together and run the program from the same folder each time so it can find `equipment.csv`.

## Menu

| Choice | Action | What it does |
|---|---|---|
| 1 | Add | Adds a `laptop` or `arduino` with a unique code and a name. |
| 2 | View all | Lists the equipment and shows whether each item is available or on loan. |
| 3 | Search | Finds an item by code. For example, `l01` finds `L01`. |
| 4 | Rename | Changes the name of an existing item. |
| 5 | Lend | Records the student borrowing the item and calculates its due date. |
| 6 | Return | Clears the student and due date so the item is available again. |
| 7 | Show overdue | Lists borrowed items whose due dates have passed. |
| 0 | Save and exit | Saves the inventory to `equipment.csv` and closes the program. |

## Loan rules

- A laptop can be borrowed for **7 days**.
- An Arduino kit can be borrowed for **14 days**.
- An item due today becomes overdue tomorrow.
- An item already on loan must be returned before another student can borrow it.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Starts the program, displays the menu, and handles the user's choices. |
| `equipment.py` | Defines the `Equipment`, `Laptop`, and `ArduinoKit` classes and their loan rules. |
| `inventory.py` | Adds, finds, and displays equipment. |
| `storage.py` | Saves the inventory to CSV and loads it when the program starts. |
| `equipment.csv` | Stores equipment codes, names, types, students, and due dates. |
| `class-diagram.png` | Shows the parent class and its two child classes. |
| `TESTPLAN.md` | Records test inputs, expected results, actual results, and pass/fail outcomes. |

## How to check that saving works

1. Choose **1** and add a laptop using an unused code, such as `L99`, and the name `Practice laptop`.
2. Choose **5**, enter the same code, and lend the laptop to the fictional student `Nova`. Note the due date shown.
3. Choose **0** to save and exit. Open `equipment.csv` in VS Code and find the row for that code.
4. Run `py main.py` again from the same folder. Choose **3** and search for `l99`.
5. Check that the student and due date match the saved row.

If `equipment.csv` is missing on the first run, the program starts with an empty inventory. Choosing **0** creates the file.