# The Google Sheet mirror

"Gym Plan & Training Log", in the Drive folder "gym": https://docs.google.com/spreadsheets/d/17BK3I9dLgpzC_HRDgn7Jfq2IEsziDq5H_8IQiWb6hcA

It is a copy of this repository for reading on the phone. Git is the single source of truth: write the CSV files first, then copy to the sheet. If the two disagree, the repository wins and the sheet gets corrected. It holds no formulas.

It was moved from a Claude artifact on 15 Dec 2026. The artifact (https://claude.ai/artifact/Dd31uGJnh5Uz5wQNfZcUju) is kept, frozen at that date, and is no longer updated.

## Tab to file

| Tab | Source in git |
|---|---|
| Log | `data/sets/*.csv`, all months, oldest first |
| Sessions | `data/sessions.csv` |
| Plan | `data/plan.csv`, with name, weight and next step looked up in `data/exercises.csv` |
| Exercises | `data/exercises.csv`: name, weight, cues, Garmin name, next step |
| Setup | `data/exercises.csv`: station, attachment, setting |
| Rules | `data/rules.csv` |
| Body | `data/body.csv` |
| Checkup | `data/checkup.csv` |
| Equipment | `data/equipment.csv` |

## How to write to it

Through the Google Sheets connector. Spreadsheet id `17BK3I9dLgpzC_HRDgn7Jfq2IEsziDq5H_8IQiWb6hcA`. Read with `get_values` (for example `Log!A:K`). Append rows with `append_values`, change cells with `update_values`. Dates go in as `YYYY-MM-DD`, numbers as numbers.

If the connector is missing in a session, say so, finish the work in git and tell him the sheet needs syncing.

## Not in git

The sheet itself stays at its link. The screenshots he sent as evidence (Checkup screens, treadmill summary screens, the grip retest) are not in the repository: their numbers are in `data/checkup.csv`, `data/body.csv` and `log/`. Raw Garmin activities stay in Garmin Connect; their links are in `data/sessions.csv`.
