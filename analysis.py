from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import PercentFormatter


PROJECT = Path(__file__).resolve().parent
ALLOWANCE = 135  # 15 minutes to walk and 120 minutes before departure


def calculate_accessibility(trains, flights, minutes):
    results = trains.copy()
    results["earliest_flight"] = results["arrival"] + pd.Timedelta(minutes=minutes)
    departures = flights["scheduled_departure"]

    # A departure exactly at the cut-off meets the allowance.
    results["inaccessible"] = [
        (departures < cutoff).sum() for cutoff in results["earliest_flight"]
    ]
    results["accessible"] = len(flights) - results["inaccessible"]
    results["inaccessible_pct"] = 100 * results["inaccessible"] / len(flights)
    return results


def draw_chart(results, total):
    fig, ax = plt.subplots(figsize=(9, 4))
    fig.subplots_adjust(left=0.28, right=0.94, top=0.72, bottom=0.23)
    fig.text(0.04, 0.88, "Which Manchester Airport flights leave too early?",
             fontsize=17, weight="bold")
    fig.text(0.04, 0.79, f"Share of {total} departures before 09:00 allowing less than "
             f"{ALLOWANCE} minutes after the train arrives")

    bars = ax.barh(results["origin"], results["inaccessible_pct"],
                   height=0.58, color="#146568")
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.xaxis.set_major_formatter(PercentFormatter(100))
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#dddddd")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8)

    for bar in bars:
        pct = bar.get_width()
        inside = pct >= 20
        ax.text(pct - 2 if inside else pct + 2, bar.get_y() + bar.get_height() / 2,
                f"{pct:.1f}%", va="center", ha="right" if inside else "left",
                color="white" if inside else "black", weight="bold")

    fig.text(0.04, 0.05, "14 December 2026  |  Selected journeys  |  Sources: "
             "FlightsFrom, Northern and TransPennine Express", fontsize=9)
    fig.savefig(PROJECT / "accessibility.png", dpi=180)
    plt.close(fig)


def main():
    flights = pd.read_csv(PROJECT / "data/flight_times.csv")
    trains = pd.read_csv(PROJECT / "data/train_arrivals.csv")
    if flights.empty or trains.empty or flights.isna().any().any() or trains.isna().any().any():
        raise ValueError("Both CSVs need complete rows.")

    flights["scheduled_departure"] = pd.to_datetime(
        flights["scheduled_departure"], format="%H:%M"
    )
    trains["arrival"] = pd.to_datetime(trains["arrival"], format="%H:%M")
    if (flights["scheduled_departure"].dt.hour >= 9).any():
        raise ValueError("The pilot only covers flights before 09:00.")

    results = calculate_accessibility(trains, flights, ALLOWANCE)
    display = results.copy()
    for column in ("arrival", "earliest_flight"):
        display[column] = display[column].dt.strftime("%H:%M")
    display["inaccessible_pct"] = display["inaccessible_pct"].map("{:.1f}%".format)
    print(f"{ALLOWANCE}-minute allowance")
    print(display.to_string(index=False))
    draw_chart(results, len(flights))

    sensitivity = pd.DataFrame({"origin": trains["origin"]})
    for minutes in (105, ALLOWANCE, 165):
        scenario = calculate_accessibility(trains, flights, minutes)
        sensitivity[f"{minutes} min"] = scenario["inaccessible_pct"].map("{:.1f}%".format)
    print("\nShare of departures falling short of each allowance")
    print(sensitivity.to_string(index=False))


if __name__ == "__main__":
    main()
