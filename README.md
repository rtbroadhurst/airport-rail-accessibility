# Can you catch an early flight from Manchester Airport by train?

The 05:25 train from Preston was scheduled to reach Manchester Airport at 06:31 on Monday 14 December 2026. That left enough time to follow the airport’s security advice for **just four of the 64 departures before 09:00** in this sample, allowing 15 minutes to walk from the station.

The journey from Glossop left too little time for any of the 64 flights. The 02:00 train from Manchester Piccadilly allowed enough time for all of them, but even the first flight was scheduled to leave more than three hours after the train arrived.

![Share of departures falling short of the 135-minute allowance by origin. Manchester Piccadilly 0%, Preston 93.8%, Glossop 100%.](accessibility.png)

## How the comparison works

[Manchester Airport](https://www.manchesterairport.co.uk/help/checking-in/) advises passengers to be ready for security at least two hours before departure. The [walk from the station](https://www.manchesterairport.co.uk/getting-to-and-from/by-train/) takes between five and 15 minutes. Using the longer walk gives an allowance of **135 minutes** from train arrival to flight departure.

The comparison assumes passengers have checked in online, travel with hand luggage only and take trains that run on time. All times are local.

| Starting station | Arrival at airport station | Earliest departure meeting the allowance | Flights meeting the allowance |
|---|---:|---:|---:|
| Manchester Piccadilly | 02:14 | 04:29 | 64 of 64 |
| Preston | 06:31 | 08:46 | 4 of 64 |
| Glossop | 07:01 | 09:16 | 0 of 64 |

For a passenger from Preston, an 08:45 departure falls short by one minute. The four flights that met the allowance were scheduled for 08:50 and 08:55, two at each time.

## How much difference does the two-hour allowance make?

Even if passengers aimed to reach security just 90 minutes before departure, only four flights would qualify from Glossop. The table keeps the 15-minute walk fixed and shows how many of the 64 flights met each allowance.

| Starting station | Ready 90 min before departure | Ready 120 min before departure | Ready 150 min before departure |
|---|---:|---:|---:|
| Manchester Piccadilly | 64 | 64 | 64 |
| Preston | 14 | 4 | 0 |
| Glossop | 4 | 0 | 0 |

## Scope and sources

This is a snapshot of three scheduled journeys on one Monday. Other routes may have been available. Falling short of the allowance does not mean a passenger would have missed their flight.

The [flight times](data/flight_times.csv) were taken from a dated [FlightsFrom listing](https://www.flightsfrom.com/MAN/departures?departureDate=2026-12-14). The original extract contained 64 distinct flight numbers. Flights scheduled for the same minute are counted separately. The live page no longer showed the dated list when checked, so the sample’s completeness could not be independently verified.

The [train arrivals](data/train_arrivals.csv) come from published timetables.

- **Manchester Piccadilly** — The 02:00 direct service was scheduled to arrive at 02:14 ([TransPennine Express North, printed page 9](https://retailhub.tpexpress.co.uk/-/media/PDFs/Dec-26-FINAL/DEC-26-North-DEC-MAR.pdf#page=10)).
- **Preston** — The 05:25 direct service was scheduled to arrive at 06:31 ([Northern N27, page 4](https://www.northernrailway.co.uk/sites/default/files/templates/N27/2026-12-13-to-2027-05-15-1793361984.pdf#page=4)).
- **Glossop** — The [05:54 from Glossop](https://www.northernrailway.co.uk/sites/default/files/templates/N24/2026-12-13-to-2027-05-15-1793631268.pdf#page=3) was due at Manchester Piccadilly at 06:28. That allowed 19 minutes to change for the [06:47 airport service](https://www.northernrailway.co.uk/sites/default/files/templates/N27/2026-12-13-to-2027-05-15-1793361984.pdf#page=4), due at 07:01.

## Reproduce the analysis

From the project folder, run these commands in a Python 3 virtual environment.

```bash
python -m pip install pandas matplotlib
python analysis.py
```

[analysis.py](analysis.py) compares each flight with the three train arrivals using total allowances of 105, 135 and 165 minutes. It prints the results and recreates [the chart](accessibility.png). The chart shows the percentage of flights falling short of the 135-minute allowance.
