# data/: every number, one file per subject

CSV, UTF-8, comma-separated, one header row, snake_case columns. Dates are `YYYY-MM-DD`. Weights are kg. An empty cell means not recorded. After any change run `python3 tools/build.py`: it checks every file and rebuilds the two derived ones.

Read a file by its header first (`head -1`), then filter with `grep` on an `exercise_id` or a date. Do not read whole files once they are long.

| File | One row per | Written | Columns worth knowing |
|---|---|---|---|
| `sets/YYYY-MM.csv` | Set. One file per month | After each session | `session_id`, `exercise_id`, `set`, `side`, `type`, `weight_kg`, `reps`, `rir`, `duration_s`, `notes` |
| `sessions.csv` | Activity, back to Oct 2024: every Sala and East West class from the studios' own records, joined to its Garmin recording where there is one, plus every other Garmin activity except plain walks. A row with no heart rate was attended but not on the watch. East West rows for Oct to Dec 2024 are bookings that were not cancelled, from the booking emails: attendance was not recorded then. `type`: `strength`, `treadmill`, `class`, `sauna`, `run`, `hike`, `bike`, `other` | After each session | `session_id` (`date-N`, in time order), `type`, heart rate, Training Effect, `s_at_or_above_163`, `garmin_url` |
| `intervals.csv` | 4×4 round | After each interval day | `grade_pct`, `speed_kmh`, `hr_last2_avg`, `hr_last2_peak`, `hr_after_easy`, `power_w`, `state` |
| `exercises.csv` | Exercise | When a weight, setting or cue changes | `work_weight_kg` and `next_step` (the one home of the current weight), `policy`, `status`, `station`, `attachment`, `setting`, `garmin_name`, cues |
| `plan.csv` | Exercise in the weekly template | When the structure changes | `day`, `order`, `sets`, `reps`, `condition`. No weights: they are in `exercises.csv` |
| `records.csv` | Exercise. **Derived** | By `tools/build.py` | `max_weight_kg`, `reps_at_max`, `max_weight_date`, `longest_s`, `last_top_weight_kg`, `last_top_reps` |
| `progress.csv` | Exercise per day. **Derived** | By `tools/build.py` | `top_weight_kg`, `reps_at_top`, `work_sets`, `total_reps`, `volume_kg` |
| `rules.csv` | Standing rule | When a rule changes | `rule`, `detail` |
| `knee.csv` | Knee reading | When he reports one | `reading_0_10`, `when` |
| `body.csv` | Weigh-in or body scan, back to Aug 2025 | When he sends one, or from a Garmin export | One device per trend: filter on `device`. `Garmin scale` ends on 3 Dec 2026 and `Garmin scale (Checkup baseline)` starts on 4 Dec: its body-fat, water, muscle and bone figures stepped when he set the Garmin profile to the Checkup's numbers. Weight runs straight through both. The time of day is the start of `conditions` |
| `recovery.csv` | Day, from 29 Jul 2025. **Derived** | By `tools/garmin_import.py` from an export in `raw/garmin/` | `sleep_h`, `sleep_score`, `rem_min`, `bed_time`, `wake_time`, `resting_hr`, `hrv_night`, `hrv_7d` and its band, `bb_wake` (Body Battery on waking, from 1 Sep 2026), `stress_avg`, `steps` |
| `garmin-activities.csv` | Garmin activity, every one since Jul 2025, walks included. **Derived** | By `tools/garmin_import.py` | `exercise_load`, Training Effect, `s_zone1` to `s_zone5`. The zones are Garmin's at the time: they moved when the maximum went to 182 in Dec 2026, so do not compare zone time across that |
| `tape.csv` | Tape measurement | Monthly | Waist, hips, shoulders and the two ratios. Empty until the first one |
| `checkup.csv` | Technogym Checkup measure | After each Checkup | `area`, `measure`, `value` or `left` and `right` |
| `equipment.csv` | Item in Sala's open gym | When a label gets read | `to_confirm` lists what is still unread |
| `open-items.csv` | Thing waiting on him or on a date | As they open and close | `type`, `due`, `status` (`open`, `overdue`, `done`) |
| `references.csv` | Study | When a new one is cited | `citation`, `finding` |

## Conventions

- **`exercise_id`** is the `id` in `exercises.csv`. A new exercise gets a row there before its first set is logged.
- **`session_id`** is the date plus the activity's number that day: `2026-12-15-2` is the second activity on 15 Dec 2026.
- **`weight_kg`** is the total moved: both dumbbells together, bar plus plates. One-arm and one-leg work: the single load, each side as its own row.
- **`side`**: `L` or `R`. `a` and `b` mean first and second side done, for sets logged before sides were named. The rule is left first, so `a` should be the left. Log `L` and `R` from now on.
- **`type`**: `work`, `warmup`, `ramp` (finding a weight), `cooldown`, `test`. Warm-ups and cool-downs do not count in the derived files.
- **`rir`** is reps left in the tank. Empty so far.
- **`duration_s`** is seconds, for timed sets: carries, planks, cardio blocks.
- **`policy`** in `exercises.csv`: `progress` (glute and hip work, and upper body and carries since 19 Dec 2026), `hold` (not progressed; no exercise uses it now), `stability` (core), `none`.
- **`status`**: `active`, `parked` (returns when a stated condition is met), `backup`, `extra`, `test`, `history` (logged once, not in the plan), `unavailable`.
- A max in `records.csv` is the heaviest weight logged and the most reps done at it. For a `hold` exercise a max above `work_weight_kg` is an overshoot, not a target.
- `power_w` for 8 Dec 2026 in `intervals.csv` is the session's figure at 15%, not per round.

## Adding to it

- A new kind of measurement gets its own file with a header, a row in the table above, and its header in `tools/build.py`.
- More detail on a set (tempo, superset, range of motion) goes in a new column at the end of the `sets` header, added to every month's file and to `tools/build.py` in the same commit.
- Sets stay in monthly files so no file grows past a few hundred rows. `records.csv` and `progress.csv` answer questions across months without opening them.
