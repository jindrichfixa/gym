# Venues, membership and bookings

The equipment inventory is `data/equipment.csv`. Where each exercise is done is in `data/exercises.csv` (station, attachment, setting).

## Sala Studio, Level 1, 48 Brown Street, Ponsonby

**Not in the room:** leg press, leg curl, leg extension, hip abduction machine, chest press machine, lat pulldown machine, 45° back-extension bench, dedicated dip station, Smith machine, rower, sled.

**Barbells can be busy at 05:40.**

**Plates per side on the 15 kg bar:** 35 kg is one 10. 40 kg is 10 + 2.5. 45 kg is 10 + 5. 55 kg is one 20. 75 kg is 20 + 10. 95 kg is two 20s. 100 kg is two 20s + 2.5. 105 kg is two 20s + 5.

**Technogym Checkup 9000:** an assessment station with a built-in scale and 8-electrode body-composition analysis. Also tests mobility, balance, cognition and, with an optional grip meter, strength.

**Other:** reformer studio (Sonar), Chroma treadmill and bench classes (Blue is full body, Red is lower body, Yellow is upper body), barre, infrared sauna, contrast therapy.

**Membership:** All Energy 30 credits a month, $270, started 1 Oct 2026. Four-month minimum ends Sun 31 Jan 2027, then auto-renews.

- A class or an open-gym slot costs 1 credit. Sauna costs 2. Contrast therapy cost 3 when checked in Sep 2026.
- Cancelling inside 12 hours loses the credit plus $5. A no-show loses the credit plus $10.
- A pause needs a week's notice, lasts at least two weeks and costs $20.
- **From January 2027 his full membership renews: unlimited access to all classes and features, Chroma included** (his statement, 16 Dec 2026). Credits stop being the limit. The gym-only plan at $99 a month, seen in Sep 2026, is no longer under consideration.

**Personal training:** Mon 30 Nov, 11:00, "Posterior Strength" semi-private session with Nicky Birch.

### East West Yoga, Ponsonby

Ended. He trained there from October 2024; the last class was Hot Pilates Sculpt on Wed 16 Dec 2026 ("relatively easy" next to Sala Chroma and the gym sessions). He is not going back (his word, 16 Dec). Every class there was heated. The record is in `data/sessions.csv`.

### Calendar and tools

- Sala and East West bookings are added automatically to the Microsoft 365 calendar (jindrich@fixa.nz). Search it for "Sala", "Reformer", "Chroma", "Circadian", "Sauna" or "Eastwest".
- Garmin Connect activity pages need his login. A direct fetch is blocked, so open them in his Chrome session.
- On a Garmin activity page, the "Time in Zones", "Laps" and "Intervals" tabs sit below the charts.
- The Technogym treadmill and bike can export a session as a `.tcx` file. It holds speed, power and cadence second by second, which Garmin does not. `tools/tcx_summary.py` reads it, and the files so far are in `data/`. The machines' clocks run up to half an hour off, so clock times come from the watch.
