# Body composition: how to read it

Readings are in `data/body.csv` (scale and Checkup body scans) and `data/tape.csv` (the scoreboard for the physique goal).

- The Checkup rated muscle, water and fat all "Excellent". Body score: 89 out of 100.
- The Checkup's arrows (fat down 5.8, water up 4.4) are exactly the Garmin numbers minus the Checkup numbers. Its history chart pulls in the Garmin weigh-ins, so the arrows and chart are not progress.

### How to read them

- Neither is his true body fat. The scale measures through the legs and estimates the rest. Eight-electrode machines tend to read a few points low against DXA (McLester et al., *J Clin Densitom* 2020). The truth is probably between the two.
- Both agree he carries a lot of muscle for his height and that fat is not what shapes him.
- **Garmin scale:** same early slot, read the weekly trend.
- **Checkup:** every 3 months, before training and before any sauna. Next one early March 2027. Its value is the arm, trunk and leg split.
- Ignore the Checkup's "Wellness Age" and its generated training programme.

### The Garmin series, filled in on 16 Dec 2026

- `data/body.csv` now holds every weigh-in Garmin has: MyFitnessPal entries from Aug 2025 to Jul 2026 (weight only), then the Garmin scale from 7 Oct 2026.
- **The step on 4 Dec is a setting.** He set the Garmin profile to the Checkup's numbers. Body fat reads 20.5% on 3 Dec and 14.6% on 4 Dec; water, muscle and bone stepped with it. The rows before and after carry different `device` names so the two are never read as one trend. Weight is unaffected.
- **Weight:** 75.4 kg in Aug 2025, lowest 64.5 on 30 Apr 2026, 70.3 in Jul 2026. Morning scale readings average 72.4 in October, 73.0 in November and 74.7 in December; 75.86 on 16 Dec.
- Compare morning readings only (04:00 to 08:00). Evening readings run 1 to 2 kg higher.

### Flagged, not yet discussed

A BMI of 20 is about 59 kg at 172 cm. His fat-free mass is 58–63 kg depending on the device. If that figure is still an aim, it can only be reached by losing muscle, and more muscle goes with longer survival (Srikanthan & Karlamangla, *Am J Med* 2014).

### Tape measurements: the scoreboard for the physique goal

None taken yet. Monthly, in the same early-morning slot as the scale: waist at the navel, hips at the widest point, shoulders at the widest point. Track two ratios: waist to hip and shoulder to hip. Scale weight and body-fat readings do not show this goal.
