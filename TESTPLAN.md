# Lab Equipment Loans — Test Plan


Dates tested:
- Tests 1–11: 4 December 2026
- Test 12: 6 December 2026

Starting data for tests 1–11: 
In a separate copy of the project, start with an `equipment.csv` file containing only these two lines:

```csv
kind,id,name,student,due
laptop,L01,Demo Laptop,,
```

Run command: `py main.py`

| No. | Test | Data | Input | Expected | Actual | Pass/Fail |
|---|---|---|---|---|---|---|
| 1 | Load saved equipment | Normal | Start the program and choose 2. | L01 appears as Demo Laptop and Available. | The menu displayed L01 - Demo Laptop and Available. | Pass |
| 2 | Add and view an Arduino kit | Normal | 1 → arduino → A02 → Arduino Uno, then 2 | A02 appears as Arduino Uno and Available. | The program added A02 and displayed Arduino Uno as Available. | Pass |
| 3 | Reject a duplicate code | Invalid | 1 → arduino → a02 → Second kit, then 2 | The duplicate is rejected and the original A02 is kept. | Code already exists. View all still showed one A02 named Arduino Uno. | Pass |
| 4 | Rename and search | Normal | 4 → A02 → Blue kit, then 3 → a02 | A lowercase search finds the renamed kit. | Searching for a02 displayed A02 - Blue kit. | Pass |
| 5 | Search for a missing code | Invalid | 3 → X99 | A message appears and the menu continues. | The program displayed Code not found and returned to the menu. | Pass |
| 6 | Lend a laptop | Normal | 5 → L01 → Joseph on 4 Dec 2026 | Joseph receives a seven-day loan due 11 Dec. | L01 showed On loan to Joseph - due 2026-12-11. | Pass |
| 7 | Reject a second loan | Invalid | 5 → L01 → Halen, then 3 → L01 | The second loan is rejected and Joseph keeps the laptop. | Item is already on loan. Searching L01 still showed Joseph, due 2026-12-11. | Pass |
| 8 | Lend an Arduino kit | Normal | 5 → A02 → Halen on 4 Dec 2026 | Halen receives a fourteen-day loan due 18 Dec. | A02 showed On loan to Halen - due 2026-12-18. | Pass |
| 9 | Save and reload both loans | Normal | Choose 0, inspect equipment.csv, restart, then choose 2 | Both loans reload with their saved students and dates. | The CSV and restarted program both showed L01 with Joseph due 2026-12-11 and A02 with Halen due 2026-12-18. | Pass |
| 10 | Return a laptop | Normal | 6 → L01, then 3 → L01, then 0 | L01 becomes available again. | Searching for L01 after its return displayed Demo Laptop and Available. | Pass |
| 11 | Check the overdue boundary | Boundary | Lend T01 on 1 Dec and check 8 Dec and 9 Dec | The loan is on time on 8 Dec and overdue on 9 Dec. | Due date was 2026-12-08. The check returned False on 8 Dec and True on 9 Dec. | Pass |
| 12 | First run without a CSV file | Normal | Start without equipment.csv, choose 2, then choose 0. | The inventory starts empty and saving creates a CSV with only the header. | The program displayed “Starting with an empty inventory.” Choice 2 showed “Inventory is empty.” After choice 0, equipment.csv contained only the header. | Pass |

## Debugger screenshot

![VS Code debugger paused in find_item with the local variables visible](screenshots/debug-search.png)

Figure 2. Inspecting the equipment code during a search in `find_item()`.