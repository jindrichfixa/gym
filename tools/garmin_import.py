#!/usr/bin/env python3
"""Turn a Garmin Connect export in raw/garmin/ into the two Garmin tables in data/.

    python3 tools/garmin_import.py raw/garmin/garmin-dump-YYYY-MM-DD.txt

Writes, whole, from the export:
    data/garmin-activities.csv  one row per activity recorded on the watch
    data/recovery.csv           one row per day: sleep, HRV, resting heart rate, Body Battery, stress, steps

The export is a text file of pipe-separated sections (#ACTIVITIES, #DAILY, #WEIGHT, #BB, #VO2,
#FITNESSAGE, #SETS), read out of Garmin Connect in the browser. Manual entries synced from
MyFitnessPal are left out of the activities table. Weigh-ins go to data/body.csv by hand, because
that file also holds notes and other devices. Standard library only. Run tools/build.py afterwards.
"""
import csv
import pathlib
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent / 'data'

ACTIVITIES = [('activity_id', 'id'), ('date', None), ('start', None), ('type', 'type'), ('name', 'name'),
              ('duration_min', 'dur_min'), ('distance_km', 'dist_km'), ('avg_hr', 'avg_hr'), ('max_hr', 'max_hr'),
              ('aerobic_te', 'aer_te'), ('anaerobic_te', 'ana_te'), ('exercise_load', 'load'), ('kcal', 'kcal'),
              ('sets', 'sets'), ('s_zone1', 'z1'), ('s_zone2', 'z2'), ('s_zone3', 'z3'), ('s_zone4', 'z4'),
              ('s_zone5', 'z5'), ('moderate_min', 'mod_im'), ('vigorous_min', 'vig_im'), ('body_battery', 'bb'),
              ('elevation_m', 'elev'), ('location', 'loc')]
RECOVERY = [('date', 'date'), ('resting_hr', 'rhr'), ('sleep_h', 'sl'), ('sleep_score', 'ss'), ('deep_min', 'deep'),
            ('light_min', 'light'), ('rem_min', 'rem'), ('awake_min', 'awake'), ('bed_time', 's0'), ('wake_time', 's1'),
            ('sleep_need_min', 'need'), ('hrv_night', 'hrv'), ('hrv_7d', 'hrv7'), ('hrv_status', 'hst'),
            ('hrv_band_low', 'hlo'), ('hrv_band_high', 'hhi'), ('stress_avg', 'stress'), ('bb_charged', 'bbc'),
            ('bb_drained', 'bbd'), ('bb_high', 'bb_high'), ('bb_low', 'bb_low'), ('bb_wake', 'bb_wake'),
            ('steps', 'steps'), ('moderate_min', 'mim'), ('vigorous_min', 'vim'), ('active_kcal', 'akcal'),
            ('spo2_sleep_avg', 'spo2'), ('respiration_sleep', 'resp')]


def sections(path):
    out, name = {}, None
    for line in pathlib.Path(path).read_text(encoding='utf-8').split('\n'):
        if line.startswith('#'):
            name = line[1:]
            out[name] = []
        elif line and name:
            out[name].append(line.split('|'))
    return {k: [dict(zip(v[0], row)) for row in v[1:]] for k, v in out.items() if v}


def write(name, header, rows):
    with open(DATA / name, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
    print(f'{name}: {len(rows)} rows')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    s = sections(sys.argv[1])
    acts = []
    for a in s['ACTIVITIES']:
        if a['manual']:
            continue
        a['date'], a['start'] = a['start'].split(' ')
        acts.append([a['date'] if col == 'date' else a['start'] if col == 'start' else a[key] for col, key in ACTIVITIES])
    write('garmin-activities.csv', [c for c, _ in ACTIVITIES], acts)
    bb = {r['date']: r for r in s.get('BB', [])}
    days = []
    for d in s['DAILY']:
        d = dict(d, **{k: bb.get(d['date'], {}).get(k, '') for k in ('bb_high', 'bb_low', 'bb_wake')})
        d['rhr'] = d['rhr'] or d['rhr2']
        if not d['sl']:
            d['bbc'] = d['bbd'] = ''   # watch not worn overnight: Garmin reports zeros
        days.append([d[key] for _, key in RECOVERY])
    write('recovery.csv', [c for c, _ in RECOVERY], days)


if __name__ == '__main__':
    main()
