# Lab Equipment Loans

**UFP0007 — Option B: Lab Equipment Loans**

This Python program keeps track of laptops and Arduino kits that students borrow from a lab. It records who has each item, calculates the return date, and lists overdue loans. The sample records use fictional data.

## How to run the program from the ZIP

1. Right-click the ZIP file and choose **Extract All**.
2. Open the extracted folder. If there is another folder inside, open it until you see `main.py`.
3. In VS Code, choose **File → Open Folder** and select the folder containing `main.py`.
4. Choose **Terminal → New Terminal**.
5. On Windows, run:

   ```powershell
   py main.py
   ```

   If your computer uses the `python` command, run `python main.py`.

6. At `Choice:`, enter a menu number and press **Enter**.
7. Choose **0** to save your changes and exit.

The program requires Python 3 and uses the standard library. Run it from the project folder so it can find `equipment.csv`.

## Menu

| Choice | Action | What it does |
|---|---|---|
| 1 | Add | Add a laptop or Arduino kit with a unique code and a name. |
| 2 | View all | Display all equipment and its loan status. |
| 3 | Search | Find an item by code. For example, `l01` finds `L01`. |
| 4 | Rename | Change an item's name. |
| 5 | Lend | Record the student borrowing an item and calculate its due date. |
| 6 | Return | Clear the student and due date so the item is available again. |
| 7 | Show overdue | List borrowed items whose due dates have passed. |
| 0 | Save and exit | Save the inventory to `equipment.csv` and close the program. |

## Loan rules

- A laptop can be borrowed for **7 days**.
- An Arduino kit can be borrowed for **14 days**.
- An item is still on time on its due date. It becomes overdue the following day.
- An item already on loan must be returned before it can be lent again.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Starts the program, displays the menu, and handles the user's choices. |
| `equipment.py` | Defines `Equipment`, `Laptop`, and `ArduinoKit` and their loan rules. |
| `inventory.py` | Adds, finds, and displays equipment. |
| `storage.py` | Saves equipment to CSV and loads it when the program starts. |
| `equipment.csv` | Stores the equipment type, code, name, student, and due date. |
| `class-diagram.png` | Shows the relationship between the parent class and the two child classes. |
| `TESTPLAN.md` | Records test inputs, expected results, actual results, and pass/fail outcomes. |
| `screenshots/debug-search.png` | Shows the VS Code debugger paused during an equipment search. |

## How to check saving and loading

1. Choose **1** and add a laptop with an unused code and a fictional name.
2. Choose **5**, enter that code, and lend the laptop to a fictional student. Note the due date.
3. Choose **0** to save and exit. Open `equipment.csv` and find the item's row.
4. Run `py main.py` again, choose **3**, and search for the same code.
5. Check that the student and due date match the saved row.

If `equipment.csv` is missing on the first run, the program starts with an empty inventory. Choosing **0** creates the CSV file.

## Testing and debugging

Open the [test plan](TESTPLAN.md) for the normal, invalid, and boundary tests. These cover adding equipment, searching, lending, returning, saving and reloading, and checking when a loan becomes overdue.

The [View debugger screenshot](screenshots/debug-search.png) shows the search paused in `find_item()` so the search code and the current item can be inspected.
