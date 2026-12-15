# gym

Training plan, log and coaching context for Jindrich's weekday sessions at Sala Studio, Ponsonby. Private: it holds body, injury and heart-rate data.

## Layout

| Path | What it is |
|---|---|
| `CLAUDE.md` | Instructions for the coaching session: how to work, routines, fixed numbers, tools, git |
| `gym-training-master-context.md` | The single source of context. Section 0 says what happens next |
| `about-me.md` | Wider context about Jindrich that changes training decisions |
| `training-log.csv` | One row per set |
| `sessions.csv` | One row per Garmin activity, with its link |
| `tools/tcx_summary.py` | Summarises a `.tcx` file exported from a Technogym treadmill or bike. Standard library only |
| `data/` | The exported machine files, named `YYYY-MM-DD-what.tcx` |
| `photos/` | The gym's equipment, photographed on 4 and 7 Dec 2026 |

The live spreadsheet, "Gym Plan & Training Log", is at https://claude.ai/artifact/Dd31uGJnh5Uz5wQNfZcUju. The two CSV files mirror its Log and Sessions tabs.

## Starting a session

Open the folder in Claude Code and ask for the next session, or send a Garmin link or a machine file after one. `CLAUDE.md` tells the session to read the master file and `about-me.md` first.

## Reading a machine file

```
python3 tools/tcx_summary.py data/2026-12-15-treadmill-4x4.tcx --rounds 5:00-9:00,12:00-16:00,19:00-23:00
```

`uv run tools/tcx_summary.py ...` works as well. The script needs nothing installed.

## Commits

One commit per logged session or plan change, with a message that says which:

```
log: 2026-12-15 hip thrust, RDL, abduction, 4×4
plan: Friday becomes a second 4×4
```
