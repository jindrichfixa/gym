#!/usr/bin/env python3
"""Check the CSV files in data/ and rebuild the two derived ones.

Usage:
    python3 tools/build.py           # check, then rewrite data/records.csv and data/progress.csv
    python3 tools/build.py --check   # check only; exit 1 if anything is wrong or the derived files are stale

Run it after every change to data/. Standard library only.

Derived files (never edit by hand):
    data/records.csv   one row per exercise: heaviest weight and the best reps at it, longest
                       timed set, last session and its top set, counts.
    data/progress.csv  one row per exercise per day: top weight, reps at it, work sets, volume.

Checks:
    - every file has the header documented in data/README.md
    - every exercise_id in sets, plan and progress exists in exercises.csv
    - every session_id in sets and intervals exists in sessions.csv, and its date matches
    - dates are YYYY-MM-DD, and each sets file holds only its own month
    - numbers are numbers
"""
import csv
import datetime as dt
import io
import pathlib
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent / 'data'

HEADERS = {
    'sets': ['date', 'session_id', 'exercise_id', 'set', 'side', 'type', 'weight_kg', 'reps', 'rir', 'duration_s', 'notes'],
    'sessions.csv': ['session_id', 'date', 'start', 'type', 'venue', 'name', 'duration_min', 'avg_hr', 'max_hr', 'aerobic_te',
                     'anaerobic_te', 'exercise_load', 'kcal', 'his_rating', 's_at_or_above_163', 'garmin_url', 'notes'],
    'exercises.csv': ['id', 'name', 'garmin_name', 'group', 'policy', 'status', 'sided', 'station', 'attachment', 'setting',
                      'work_weight_kg', 'load_note', 'next_step', 'setup', 'how', 'mistake', 'notes'],
    'plan.csv': ['day', 'session', 'order', 'exercise_id', 'sets', 'reps', 'condition', 'notes'],
    'intervals.csv': ['date', 'session_id', 'round', 'grade_pct', 'speed_kmh', 'hr_last2_avg', 'hr_last2_peak', 'hr_after_easy',
                      'power_w', 'state', 'hr_end_warmup', 'notes'],
    'knee.csv': ['date', 'reading_0_10', 'when', 'notes'],
    'body.csv': ['date', 'device', 'weight_kg', 'body_fat_pct', 'skeletal_muscle_kg', 'body_water_pct', 'body_fat_kg', 'bone_kg',
                 'bmi', 'conditions', 'notes'],
    'tape.csv': ['date', 'waist_cm', 'hips_cm', 'shoulders_cm', 'waist_to_hip', 'shoulder_to_hip', 'notes'],
    'checkup.csv': ['date', 'area', 'measure', 'value', 'left', 'right', 'unit', 'rating', 'notes'],
    'equipment.csv': ['zone', 'item', 'count', 'detail', 'to_confirm'],
    'rules.csv': ['rule', 'detail'],
    'open-items.csv': ['id', 'type', 'item', 'due', 'status', 'notes'],
    'references.csv': ['citation', 'finding'],
    'recovery.csv': ['date', 'resting_hr', 'sleep_h', 'sleep_score', 'deep_min', 'light_min', 'rem_min', 'awake_min', 'bed_time',
                     'wake_time', 'sleep_need_min', 'hrv_night', 'hrv_7d', 'hrv_status', 'hrv_band_low', 'hrv_band_high',
                     'stress_avg', 'bb_charged', 'bb_drained', 'bb_high', 'bb_low', 'bb_wake', 'steps', 'moderate_min',
                     'vigorous_min', 'active_kcal', 'spo2_sleep_avg', 'respiration_sleep'],
    'garmin-activities.csv': ['activity_id', 'date', 'start', 'type', 'name', 'duration_min', 'distance_km', 'avg_hr', 'max_hr',
                              'aerobic_te', 'anaerobic_te', 'exercise_load', 'kcal', 'sets', 's_zone1', 's_zone2', 's_zone3',
                              's_zone4', 's_zone5', 'moderate_min', 'vigorous_min', 'body_battery', 'elevation_m', 'location'],
}
SET_TYPES = {'work', 'warmup', 'ramp', 'cooldown', 'test'}
SIDES = {'', 'L', 'R', 'a', 'b'}
RECORDS = ['exercise_id', 'name', 'policy', 'status', 'work_weight_kg', 'max_weight_kg', 'reps_at_max', 'max_weight_date',
           'longest_s', 'longest_date', 'first_date', 'last_date', 'last_top_weight_kg', 'last_top_reps', 'days_trained', 'sets_logged']
PROGRESS = ['date', 'exercise_id', 'top_weight_kg', 'reps_at_top', 'work_sets', 'total_reps', 'volume_kg', 'longest_s']

errors = []


def read(name):
    path = DATA / name
    with open(path, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f))
    want = HEADERS['sets' if name.startswith('sets/') else name]
    if not rows or rows[0] != want:
        errors.append(f'{name}: header is not {want}')
        return []
    out = []
    for n, row in enumerate(rows[1:], 2):
        if len(row) != len(want):
            errors.append(f'{name}:{n}: {len(row)} cells, expected {len(want)}')
            continue
        out.append(dict(zip(want, row), _at=f'{name}:{n}'))
    return out


def is_date(text):
    try:
        dt.date.fromisoformat(text)
        return len(text) == 10
    except ValueError:
        return False


def num(row, key, required=False):
    text = row[key]
    if text == '':
        if required:
            errors.append(f"{row['_at']}: {key} is empty")
        return None
    try:
        return float(text)
    except ValueError:
        errors.append(f"{row['_at']}: {key} is not a number: {text!r}")
        return None


def fmt(x):
    if x is None:
        return ''
    return str(int(x)) if float(x).is_integer() else str(x)


def load():
    tables = {name: read(name) for name in HEADERS if name != 'sets'}
    sets = []
    for path in sorted((DATA / 'sets').glob('*.csv')):
        rows = read(f'sets/{path.name}')
        for r in rows:
            if not r['date'].startswith(path.stem):
                errors.append(f"{r['_at']}: date {r['date']} does not belong in {path.name}")
        sets += rows
    return tables, sets


def check(tables, sets):
    exercises = {r['id'] for r in tables['exercises.csv']}
    if len(exercises) != len(tables['exercises.csv']):
        errors.append('exercises.csv: duplicate id')
    sessions = {r['session_id']: r['date'] for r in tables['sessions.csv']}
    if len(sessions) != len(tables['sessions.csv']):
        errors.append('sessions.csv: duplicate session_id')
    for name in ('sessions.csv', 'intervals.csv', 'knee.csv', 'body.csv', 'tape.csv', 'checkup.csv', 'recovery.csv',
                 'garmin-activities.csv'):
        for r in tables[name]:
            if not is_date(r['date']):
                errors.append(f"{r['_at']}: bad date {r['date']!r}")
    for r in tables['open-items.csv']:
        if r['due'] and not is_date(r['due']):
            errors.append(f"{r['_at']}: bad due date {r['due']!r}")
    for r in tables['plan.csv']:
        if r['exercise_id'] not in exercises:
            errors.append(f"{r['_at']}: unknown exercise_id {r['exercise_id']!r}")
    for r in tables['exercises.csv']:
        num(r, 'work_weight_kg')
    for r in tables['sessions.csv']:
        for key in ('duration_min', 'avg_hr', 'max_hr', 'aerobic_te', 'anaerobic_te', 'exercise_load', 'kcal', 's_at_or_above_163'):
            num(r, key)
    for r in tables['intervals.csv'] + sets:
        if not is_date(r['date']):
            errors.append(f"{r['_at']}: bad date {r['date']!r}")
        if r['session_id'] not in sessions:
            errors.append(f"{r['_at']}: unknown session_id {r['session_id']!r}")
        elif sessions[r['session_id']] != r['date']:
            errors.append(f"{r['_at']}: session {r['session_id']} is dated {sessions[r['session_id']]}")
    for r in tables['intervals.csv']:
        for key in ('round', 'grade_pct', 'speed_kmh', 'hr_last2_avg', 'hr_last2_peak', 'hr_after_easy', 'power_w', 'hr_end_warmup'):
            num(r, key)
    for r in sets:
        if r['exercise_id'] not in exercises:
            errors.append(f"{r['_at']}: unknown exercise_id {r['exercise_id']!r}")
        if r['type'] not in SET_TYPES:
            errors.append(f"{r['_at']}: type {r['type']!r} is not one of {sorted(SET_TYPES)}")
        if r['side'] not in SIDES:
            errors.append(f"{r['_at']}: side {r['side']!r} is not one of L, R, a, b or empty")
        num(r, 'set', required=True)
        for key in ('weight_kg', 'reps', 'rir', 'duration_s'):
            num(r, key)


def derive(tables, sets):
    """Return (records, progress) as lists of rows. Warm-up and cool-down sets count for nothing."""
    by_day = {}
    for r in sets:
        if r['type'] in ('warmup', 'cooldown'):
            continue
        by_day.setdefault((r['exercise_id'], r['date']), []).append(r)
    progress, per_ex = [], {}
    for (ex, day), rows in sorted(by_day.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        weights = [float(r['weight_kg']) for r in rows if r['weight_kg']]
        top = max(weights) if weights else None
        at_top = [r for r in rows if r['reps'] and (top is None or (r['weight_kg'] and float(r['weight_kg']) == top))]
        reps_at_top = '/'.join(r['reps'] + (r['side'] if r['side'] in ('L', 'R') else '') for r in at_top)
        reps = [int(float(r['reps'])) for r in rows if r['reps']]
        volume = sum(float(r['weight_kg']) * float(r['reps']) for r in rows if r['weight_kg'] and r['reps'])
        times = [int(float(r['duration_s'])) for r in rows if r['duration_s']]
        row = {'date': day, 'exercise_id': ex, 'top_weight_kg': fmt(top), 'reps_at_top': reps_at_top, 'work_sets': len(rows),
               'total_reps': sum(reps) if reps else '', 'volume_kg': fmt(volume) if volume else '',
               'longest_s': max(times) if times else ''}
        progress.append(row)
        per_ex.setdefault(ex, []).append((row, rows))
    records = []
    for e in tables['exercises.csv']:
        days = per_ex.get(e['id'])
        if not days:
            continue
        best = None   # (weight, reps, date): heaviest weight, then most reps at it, then earliest date
        longest = None
        for row, rows in days:
            for r in rows:
                if r['weight_kg']:
                    key = (float(r['weight_kg']), int(float(r['reps'])) if r['reps'] else 0)
                    if best is None or key > best[:2]:
                        best = key + (row['date'],)
                if r['duration_s']:
                    seconds = int(float(r['duration_s']))
                    if longest is None or seconds > longest[0]:
                        longest = (seconds, row['date'])
        last = days[-1][0]
        records.append({
            'exercise_id': e['id'], 'name': e['name'], 'policy': e['policy'], 'status': e['status'],
            'work_weight_kg': e['work_weight_kg'],
            'max_weight_kg': fmt(best[0]) if best else '', 'reps_at_max': (best[1] or '') if best else '',
            'max_weight_date': best[2] if best else '',
            'longest_s': longest[0] if longest else '', 'longest_date': longest[1] if longest else '',
            'first_date': days[0][0]['date'], 'last_date': last['date'],
            'last_top_weight_kg': last['top_weight_kg'], 'last_top_reps': last['reps_at_top'],
            'days_trained': len(days), 'sets_logged': sum(len(rows) for _, rows in days),
        })
    return records, progress


def render(header, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, header, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main():
    check_only = '--check' in sys.argv[1:]
    tables, sets = load()
    check(tables, sets)
    if errors:
        print('\n'.join(errors))
        return 1
    records, progress = derive(tables, sets)
    stale = []
    for name, header, rows in (('records.csv', RECORDS, records), ('progress.csv', PROGRESS, progress)):
        text = render(header, rows)
        path = DATA / name
        if not path.exists() or path.read_text(encoding='utf-8') != text:
            stale.append(name)
            if not check_only:
                path.write_text(text, encoding='utf-8')
    if check_only and stale:
        print('stale, run tools/build.py:', ', '.join(stale))
        return 1
    print(f"ok: {len(sets)} sets, {len(tables['sessions.csv'])} sessions, {len(records)} exercises with records"
          + (f". Rewrote {', '.join(stale)}" if stale else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
