#!/usr/bin/env python3
"""Build the phone sheet from data/: one .xlsx with one tab per CSV file.

Usage:
    uv run --with openpyxl tools/build_sheet.py [OUT.xlsx]     # default: scratch/gym-sheet.xlsx

Needs openpyxl, the only tool here that needs anything installed. Upload the result to the
Drive folder "gym" as a Google Sheet. The sheet is a read-only copy of this repository:
never edit it by hand, rebuild it. docs/sheet.md says how it is uploaded and kept current.

Tabs, in order: Plan (plan.csv with the name, weight and next step looked up in
exercises.csv), Exercises, Records, Progress, Log (every month of sets/), Sessions,
Intervals, Knee, Body, Tape, Checkup, Equipment, Rules, Open items, References.
"""
import csv
import pathlib
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
TABS = [('Exercises', 'exercises.csv'), ('Records', 'records.csv'), ('Progress', 'progress.csv'), ('Log', None),
        ('Sessions', 'sessions.csv'), ('Intervals', 'intervals.csv'), ('Knee', 'knee.csv'), ('Body', 'body.csv'),
        ('Tape', 'tape.csv'), ('Checkup', 'checkup.csv'), ('Equipment', 'equipment.csv'), ('Rules', 'rules.csv'),
        ('Open items', 'open-items.csv'), ('References', 'references.csv'), ('Recovery', 'recovery.csv'),
        ('Garmin activities', 'garmin-activities.csv')]
TEXT_COLUMNS = {'date', 'session_id', 'start', 'due', 'max_weight_date', 'longest_date', 'first_date', 'last_date',
                'reps_at_top', 'last_top_reps', 'count', 'sets', 'reps', 'value', 'left', 'right'}


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.reader(f))


def cell(header, text):
    if header in TEXT_COLUMNS or text == '':
        return text
    try:
        number = float(text)
    except ValueError:
        return text
    return int(number) if number.is_integer() else number


def plan_rows():
    ex = {r[0]: dict(zip(read(DATA / 'exercises.csv')[0], r)) for r in read(DATA / 'exercises.csv')[1:]}
    rows = read(DATA / 'plan.csv')
    header = ['day', 'session', 'order', 'exercise', 'sets', 'reps', 'work_weight_kg', 'load_note', 'next_step',
              'station', 'attachment', 'setting', 'condition', 'notes']
    out = [header]
    for r in rows[1:]:
        p = dict(zip(rows[0], r))
        e = ex[p['exercise_id']]
        out.append([p['day'], p['session'], p['order'], e['name'], p['sets'], p['reps'], e['work_weight_kg'], e['load_note'],
                    e['next_step'], e['station'], e['attachment'], e['setting'], p['condition'], p['notes']])
    return out


def log_rows():
    out = []
    for path in sorted((DATA / 'sets').glob('*.csv')):
        rows = read(path)
        out += rows if not out else rows[1:]
    return out


def add(wb, title, rows):
    ws = wb.create_sheet(title)
    header = rows[0]
    ws.append(header)
    for r in rows[1:]:
        ws.append([cell(h, v) for h, v in zip(header, r)])
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.freeze_panes = 'A2'
    for i, h in enumerate(header, 1):
        longest = max([len(h)] + [len(str(r[i - 1])) for r in rows[1:]])
        ws.column_dimensions[get_column_letter(i)].width = min(max(longest + 2, 8), 60)
        if longest > 58:
            for row in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                row[0].alignment = Alignment(wrap_text=True, vertical='top')


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'scratch' / 'gym-sheet.xlsx'
    out.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    wb.remove(wb.active)
    add(wb, 'Plan', plan_rows())
    for title, name in TABS:
        add(wb, title, log_rows() if name is None else read(DATA / name))
    wb.save(out)
    print(out, ', '.join(f'{ws.title} {ws.max_row - 1}' for ws in wb))


if __name__ == '__main__':
    main()
