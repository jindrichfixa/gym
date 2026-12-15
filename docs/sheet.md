# The Google Sheet mirror

"Gym Plan & Training Log v5", in the Drive folder "gym": https://docs.google.com/spreadsheets/d/1145fnOiy45UsKdMgIBj27oTNbAGP0CHoKqpjz4t16nM

Spreadsheet id: `1145fnOiy45UsKdMgIBj27oTNbAGP0CHoKqpjz4t16nM`. Rebuilt from this repository by `tools/build_sheet.py` on 16 Dec 2026 (NZ time), after the Garmin backfill added two tabs.

It is a copy of this repository for reading on the phone. Git is the single source of truth: write the CSV files first, then the sheet. If the two disagree, the repository wins and the sheet gets corrected. It holds no formulas. Nobody edits it by hand.

## Tab to file

Every tab has the same columns as its file, in the same order.

| Tab | Source in git |
|---|---|
| Plan | `data/plan.csv`, with name, weight, next step, station, attachment and setting looked up in `data/exercises.csv` |
| Exercises | `data/exercises.csv` |
| Records | `data/records.csv` |
| Progress | `data/progress.csv` |
| Log | `data/sets/*.csv`, all months, oldest first |
| Sessions | `data/sessions.csv` |
| Intervals | `data/intervals.csv` |
| Knee | `data/knee.csv` |
| Body | `data/body.csv` |
| Tape | `data/tape.csv` |
| Checkup | `data/checkup.csv` |
| Equipment | `data/equipment.csv` |
| Rules | `data/rules.csv` |
| Open items | `data/open-items.csv` |
| References | `data/references.csv` |
| Recovery | `data/recovery.csv` |
| Garmin activities | `data/garmin-activities.csv` |

## Keeping it current

After each session, through the Google Sheets connector, once git is committed:

1. `append_values` the new rows to Log, Sessions, Intervals, Knee, Body and Progress (the day's new rows of `data/progress.csv`).
2. `update_values` the rows that changed in Exercises, Plan, Records and Open items. Find the row with `get_values` first.
3. Dates go in as `YYYY-MM-DD`, numbers as numbers.

If the connector is missing in a session, say so, finish the work in git and tell him the sheet needs syncing.

## Full rebuild

When a file gains a column, a new file appears, or the sheet has drifted:

1. `uv run --with openpyxl tools/build_sheet.py` writes `scratch/gym-sheet.xlsx` (git-ignored).
2. Upload it with the Drive connector's `create_file` into folder `1ybfB9-mNdFj-WgZJ4NtqVYOs8qfh_Asb`, content type `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`. Drive converts it to a Google Sheet.
3. Drive cannot replace an existing sheet's contents, so a rebuild is a new file with a new link. Tell him the new link, put the new id in this file, and ask before the old one goes in the bin.

## Earlier copies

- "Gym Plan & Training Log v4" (id `1-Yy9JFUgnRuAywaal3WDQCuca_CsSe5pdiCIc1xZMa4`): from before the 2024 East West classes went in on 16 Dec 2026. Frozen. He decides when it is deleted.
- "Gym Plan & Training Log v3" (id `15Wqym-yrWtY6rQWLsyIIo4B2_ZeJaTnQiYfxrRhQ8sM`): 17 tabs, from before the studio class records went into Sessions on 16 Dec 2026. Frozen. He decides when it is deleted.
- "Gym Plan & Training Log v2" (id `19yQofeqpEUxLBrkls_2GnHzCjXGHAteBsuwZlu_Q8WE`): the 15-tab sheet from earlier on 16 Dec 2026, before the Recovery and Garmin activities tabs. Frozen. He decides when it is deleted.
- "Gym Plan & Training Log" (id `17BK3I9dLgpzC_HRDgn7Jfq2IEsziDq5H_8IQiWb6hcA`): the first Google Sheet, with the nine tabs and columns from before the 15 Dec 2026 restructure. Frozen at that date. He decides when it is deleted.
- The Claude artifact (https://claude.ai/artifact/Dd31uGJnh5Uz5wQNfZcUju): frozen at 15 Dec 2026, no longer updated.

## Not in git

The sheet itself stays at its link. The screenshots he sent as evidence (Checkup screens, treadmill summary screens, the grip retest) are not in the repository: their numbers are in `data/checkup.csv`, `data/body.csv` and `log/`. Raw Garmin activities stay in Garmin Connect; their links are in `data/sessions.csv`.
