# Recycling Collection Tracker (CSC243)

A Python 3 console application that stores recycling collection records, summarizes totals over a week range, tracks group targets, and compares two weeks.

## How to Run
1. Open the folder in VS Code or a terminal.
2. Run python main.py.
3. Choose option 10 and press Enter to load data.txt.

## Menu Choices
- 1–4: Add, edit, delete, and search/view collection records.
- 5: Show group and material totals for a week range, ranked highest to lowest with ties.
- 6–7: Set group targets and view progress percentage and weight still needed.
- 8: Compare two weeks by group (using 0 if a group had no collection) and show overall difference.
- 9–10: Save and load records/targets from a text file.
- 11: Exit.

## How to Test
- Load data.txt using option 10.
- Option 5 with weeks 1 to 2: Green Team and Blue Team tie at 40.0 kg.
- Option 7 with weeks 1 to 2: Green Team shows 0.0 kg needed (114.29%), Eco Club is 100.0% (0.0 kg needed), and Blue Team is 80.0% (10.0 kg needed).
- Option 8 with weeks 1 and 2: Blue Team shows 0.0 in Week 2 (-40.0 decrease) and overall diff is -35.0.
- Test invalid inputs: duplicate ID R1, weight -5, week 53, and loading a missing file (none.txt).

## Contributions
Completed individually by me
