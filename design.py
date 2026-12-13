"""""
Developer: Hunter Lambert
Collaborator: Rowan Brothers
"""""

import csv
from pathlib import Path


months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sept", "Oct", "Nov", "Dec",
]
csv_path = Path(__file__).with_name("snowfall_data.csv")
results = []

with csv_path.open(newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        location = (row.get("Location") or "").strip()
        if not location:
            continue

        monthly_snowfall = {
            month: float(row[month] or 0)
            for month in months
        }
        annual_snowfall = sum(monthly_snowfall.values())
        results.append((location, monthly_snowfall, annual_snowfall))

if not results:
    print("No location data found in the selected CSV.")
else:
    print(f"{'Location':<24}", end="")
    for month in months:
        print(f"{month:>7}", end="")
    print()

    for location, monthly, annual in results:
        print(f"{location:<24}", end="")
        for month in months:
            print(f"{monthly[month]:>7.1f}", end="")
        print()

    average_annual = sum(row[2] for row in results) / len(results)
    average_by_month = {
        month: sum(row[1][month] for row in results) / len(results)
        for month in months
    }
    max_location = max(results, key=lambda row: row[2])
    min_location = min(results, key=lambda row: row[2])

    print("\nAverage snowfall per month across locations:")
    for month in months:
        print(f"{month}: {average_by_month[month]:.1f} inches")

    print(f"\nAverage annual snowfall across locations: {average_annual:.1f} inches")
    print(
        f"Maximum: {max_location[0]} "
        f"({max_location[2]:.1f} inches)"
    )
    print(
        f"Minimum: {min_location[0]} "
        f"({min_location[2]:.1f} inches)"
    )
