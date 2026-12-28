# Can you catch an early flight from Manchester Airport by train?

**A data journalism pilot using three rail journeys and 64 scheduled departures before 09:00 on Monday 14 December 2026.**

Only **four of the 64 flights** in the sample left at least 135 minutes after the train from Preston arrived. All 64 met that test for the 02:14 arrival from Manchester Piccadilly. None did for the journey from Glossop.

![Share of departures falling short of 135 minutes by train origin. Manchester Piccadilly 0%, Preston 93.8%, Glossop 100%.](accessibility.png)

## How the comparison works

[Manchester Airport](https://www.manchesterairport.co.uk/help/checking-in/) advises passengers to be ready for security at least two hours before departure. Allowing [15 minutes to walk from the station](https://www.manchesterairport.co.uk/getting-to-and-from/by-train/) gives a total of 135 minutes. This assumes online check-in, hand luggage only and trains running on time.

| Origin | Airport arrival | Arrival + 135 min | Flights meeting the allowance |
|---|---:|---:|---:|
| Manchester Piccadilly | 02:14 | 04:29 | 64 of 64 |
| Preston | 06:31 | 08:46 | 4 of 64 |
| Glossop | 07:01 | 09:16 | 0 of 64 |

For Preston, an 08:45 flight falls short by one minute. A departure at 08:46 would qualify. The four qualifying flights in the sample leave at 08:50 and 08:55, two at each time.

**How much does the allowance matter?** Keeping the walk fixed and cutting the security allowance to 90 minutes brings Preston up to 14 flights and Glossop to four. Raising it to 150 minutes leaves both with zero. Piccadilly qualifies for all 64 under all three assumptions, although even the first flight involves a wait of over three hours from arrival.

## What the data can tell us

This tests the time available on three selected journeys. It cannot establish the earliest possible route from every station or how many people missed flights. A shorter gap may be enough for some travellers.

- [Flight times](data/flight_times.csv) come from the project's [FlightsFrom listing](https://www.flightsfrom.com/MAN/departures?departureDate=2026-12-14). Each row counts once, including simultaneous departures. The live page did not reproduce the dated list during review. Without flight numbers, the completeness of the sample and possible duplicate listings cannot be checked.
- [Train arrivals](data/train_arrivals.csv) use local times on the same day. [Northern N27, page 4](https://www.northernrailway.co.uk/sites/default/files/templates/N27/2026-12-13-to-2027-05-15-1793361984.pdf#page=4) shows the 05:25 from Preston. From Glossop, [Northern N24, page 3](https://www.northernrailway.co.uk/sites/default/files/templates/N24/2026-12-13-to-2027-05-15-1793631268.pdf#page=3) shows the 05:54 reaching Piccadilly at 06:28, leaving 19 minutes to change for the 06:47 in N27.
- The 02:00 from Piccadilly appears in the [TransPennine Express draft, page 10](https://www.tpexpress.co.uk/-/media/PDFs/Dec-26-TT/Drafts/DEC-26-North-DEC-MAR.pdf#page=10). The [final timetable](https://www.tpexpress.co.uk/-/media/PDFs/Dec-26-FINAL/DEC-26-North-DEC-MAR.pdf) could not be verified during review, so this journey is provisional.

## Proposed story

**Which towns lose the most early flight options on Sundays?** Compare the same stations on weekdays and Sundays over four weeks. Record flight numbers to count each departure once, verify the first valid rail connection each day and check engineering works. Publish a station lookup showing the earliest reachable flight and the share of departures meeting the allowance. Compare the cost of a taxi or overnight stay for routes with the largest gaps.

## Reproduce the pilot

Run these commands from the project folder with Python 3 in a virtual environment.

```bash
python3 -m pip install pandas matplotlib
python3 analysis.py
```

[analysis.py](analysis.py) prints the counts and percentages, compares 105, 135 and 165 minutes, and recreates the chart. The percentages show the share falling short of each allowance.
