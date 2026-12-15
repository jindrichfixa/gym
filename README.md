# gym

Training plan, log and coaching context for Jindrich's weekday sessions at Sala Studio, Ponsonby. Private: it holds body, injury and heart-rate data.

This repository is the single source of truth. The Google Sheet "Gym Plan & Training Log" is a mirror for reading on the phone (`docs/sheet.md`).

## Layout

| Path | What it is |
|---|---|
| `CLAUDE.md` | Instructions for the coaching session, and the map of where each fact lives |
| `NOW.md` | The next session and the state of the week. Rewritten after every session |
| `data/` | Every number, as CSV. `data/README.md` describes each file and column |
| `data/sets/YYYY-MM.csv` | One row per set, one file per month |
| `data/exercises.csv` | Each exercise: current weight, what earns the next one, where and how it is done |
| `data/records.csv`, `data/progress.csv` | Derived by `tools/build.py`: best per exercise, and each exercise day by day |
| `docs/` | Short documents, one subject each: goals, plan reasoning, heart-rate settings, knees, body, venues, corrections, blind spots |
| `log/YYYY/YYYY-MM-DD.md` | One file per day: what happened, the verdict, what he said |
| `raw/tcx/` | Files exported from the Technogym treadmill and bike, named `YYYY-MM-DD-what.tcx` |
| `raw/photos/` | The gym's equipment, photographed on 4 and 7 Dec 2026 |
| `tools/build.py` | Checks the CSV files and rebuilds the derived ones. Standard library only |
| `tools/build_sheet.py` | Builds the phone sheet as one `.xlsx`, one tab per CSV. Needs `openpyxl` |
| `tools/tcx_summary.py` | Summarises a machine file. Standard library only |

## Starting a session

Open the folder in Claude Code and ask for the next session, or send a Garmin link or a machine file after one. `CLAUDE.md` tells the session to read `NOW.md` first and then only what the question needs.

## Commands

```
python3 tools/build.py            # check data/, rebuild records.csv and progress.csv
python3 tools/build.py --check    # check only
python3 tools/tcx_summary.py raw/tcx/2026-12-15-treadmill-4x4.tcx --rounds 5:00-9:00,12:00-16:00,19:00-23:00
grep barbell_hip_thrust data/progress.csv
```

`uv run tools/...` works as well. Nothing needs installing.

## Commits

One commit per logged session or plan change, with a message that says which:

```
log: 2026-12-15 hip thrust, RDL, abduction, 4×4
plan: Friday becomes a second 4×4
```
