# Lab Equipment Loans — Test Plan

Date tested:
Program version or commit tested:
Run command: py main.py

| No. | Test | Data | Input | Expected | Actual | Pass/Fail |
|-----|------|------|-------|----------|--------|-----------|
| 1 | Start the program with no equipment.csv | Boundary | | | | |
| 2 | Add a laptop and view the inventory | Normal | | | | |
| 3 | Try to add another item with the same code | Invalid | | | | |
| 4 | Rename an item and search for it using a lowercase code | Normal | | | | |
| 5 | Search for a code that does not exist | Invalid | | | | |
| 6 | Lend a laptop and check its seven-day loan period | Normal | | | | |
| 7 | Try to lend the same laptop to a second student | Invalid | | | | |
| 8 | Lend an Arduino kit and check its fourteen-day loan period | Normal | | | | |
| 9 | Save a loan, inspect equipment.csv, restart and search again | Normal | | | | |
| 10 | Return an item and check its availability | Normal | | | | |
| 11 | Check an active loan on its due date | Boundary | | | | |
| 12 | Check an active loan one day after its due date | Boundary | | | | |
| 13 | Enter an invalid menu choice, then a valid choice | Invalid | | | | |