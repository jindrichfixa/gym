#!/usr/bin/env python3
"""Summarise a .tcx file exported from a Technogym treadmill or bike.

Usage:
    python3 tools/tcx_summary.py raw/tcx/2026-12-08-treadmill-4x4.tcx
    python3 tools/tcx_summary.py raw/tcx/2026-12-08-treadmill-4x4.tcx --block 60
    python3 tools/tcx_summary.py FILE --rounds 5:00-9:00,12:00-16:00,19:00-23:00

What it prints:
    1. Totals: time, distance, and min / mean / max of every numeric field.
    2. A table in blocks of --block seconds (default 30): speed, watts, cadence, heart rate.
    3. With --rounds: for each round, the average heart rate, the average and
       peak of its last 2 minutes, and the heart rate 3 minutes after it ends.
    4. Time spent at or above 163, 155 and 146 bpm: the floor of the interval
       target, 85% of 182, and the floor of Garmin's zone 4.

Notes:
    - The machines' clocks run up to half an hour off. Take clock times from the watch.
    - The treadmill file has speed and watts but no grade. Read the grade from the plan
      or from a photo of the summary screen.
    - Garmin's zone 5 starts above 163, so Garmin's time in zone 5 is shorter than the
      "at or above 163" line here (8 Dec: 0:43 on Garmin, 1:45 here).
    - Files with a DOCTYPE or ENTITY declaration are refused.
"""
import argparse
import datetime as dt
import statistics as st
import sys
import xml.etree.ElementTree as ET

THRESHOLDS = ((163, 'floor of the interval target'), (155, '85% of 182'), (146, "floor of Garmin's zone 4"))


def tag(element):
    return element.tag.split('}')[-1]


def clock(seconds):
    seconds = int(round(seconds))
    return f"{seconds // 60}:{seconds % 60:02d}"


def parse_clock(text):
    minutes, seconds = text.split(':')
    return int(minutes) * 60 + int(seconds)


def load(path):
    raw = open(path, 'rb').read()
    if b'<!DOCTYPE' in raw or b'<!ENTITY' in raw:
        sys.exit('Refusing to parse: the file declares a DOCTYPE or ENTITY.')
    root = ET.fromstring(raw)
    points = []
    for trackpoint in (e for e in root.iter() if tag(e) == 'Trackpoint'):
        row = {}
        for child in trackpoint.iter():
            name, value = tag(child), (child.text or '').strip()
            if not value or name == 'Trackpoint':
                continue
            if name == 'Time':
                row['time'] = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
            else:
                try:
                    row['HeartRate' if name == 'Value' else name] = float(value)
                except ValueError:
                    pass
        if 'time' in row:
            points.append(row)
    if not points:
        sys.exit('No trackpoints found.')
    start = points[0]['time']
    for row in points:
        row['t'] = (row['time'] - start).total_seconds()
    return points


def values(points, field, lo=None, hi=None, positive=False):
    out = []
    for row in points:
        if field not in row:
            continue
        if lo is not None and row['t'] < lo:
            continue
        if hi is not None and row['t'] >= hi:
            continue
        if positive and row[field] < 0:
            continue
        out.append(row[field])
    return out


def mean(items):
    return st.mean(items) if items else float('nan')


def fmt(value, digits=0):
    return '-' if value != value else f"{value:.{digits}f}"


def time_at_or_above(points, threshold):
    total = 0.0
    for previous, current in zip(points, points[1:]):
        if current.get('HeartRate', 0) >= threshold:
            total += current['t'] - previous['t']
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('file')
    parser.add_argument('--block', type=int, default=30, help='block length in seconds (default 30)')
    parser.add_argument('--rounds', default='', help='hard rounds as start-end pairs, e.g. 5:00-9:00,12:00-16:00')
    args = parser.parse_args()

    points = load(args.file)
    total = points[-1]['t']
    nz = dt.timezone(dt.timedelta(hours=13))
    print(f"File: {args.file}")
    print(f"Trackpoints: {len(points)} | duration {clock(total)} | "
          f"machine clock {points[0]['time'].astimezone(nz):%Y-%m-%d %H:%M} to {points[-1]['time'].astimezone(nz):%H:%M} (NZDT, may be off)")
    if 'DistanceMeters' in points[-1]:
        print(f"Distance: {points[-1]['DistanceMeters'] / 1000:.2f} km")

    print('\nField | min | mean | max')
    for field in ('HeartRate', 'Speed', 'Watts', 'Cadence', 'RunCadence'):
        data = values(points, field, positive=True)
        if data:
            print(f"{field} | {min(data):.1f} | {mean(data):.1f} | {max(data):.1f}")

    speed_field = 'Speed' if values(points, 'Speed') else None
    cadence_field = 'Cadence' if values(points, 'Cadence') else ('RunCadence' if values(points, 'RunCadence') else None)
    print(f"\nBlocks of {args.block} s: start | speed km/h | watts | cadence | HR avg | HR end")
    start = 0
    while start <= total:
        end = start + args.block
        hr = values(points, 'HeartRate', start, end)
        if hr:
            speed = mean(values(points, speed_field, start, end)) if speed_field else float('nan')
            watts = mean(values(points, 'Watts', start, end, positive=True))
            cadence = mean(values(points, cadence_field, start, end, positive=True)) if cadence_field else float('nan')
            print(f"{clock(start)} | {fmt(speed, 1)} | {fmt(watts)} | {fmt(cadence)} | {mean(hr):.0f} | {hr[-1]:.0f}")
        start = end

    if args.rounds:
        print('\nRound | HR avg | last 2 min avg | peak | HR 3 min after')
        for number, pair in enumerate(args.rounds.split(','), 1):
            lo, hi = (parse_clock(x) for x in pair.split('-'))
            whole = values(points, 'HeartRate', lo, hi)
            last = values(points, 'HeartRate', hi - 120, hi)
            after = values(points, 'HeartRate', hi + 150, hi + 180)
            after_text = f"{mean(after):.0f}" if after else 'n/a'
            print(f"{number} ({pair}) | {mean(whole):.0f} | {mean(last):.0f} | {max(whole):.0f} | {after_text}")

    print('\nTime at or above:')
    for threshold, label in THRESHOLDS:
        print(f"  {threshold} bpm ({label}): {clock(time_at_or_above(points, threshold))}")


if __name__ == '__main__':
    main()
