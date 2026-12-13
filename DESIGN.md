# Average Snowfall Design

## Project Goal

Create a Python program that reads snowfall data from `snowfall_data.csv` and reports:

- Monthly snowfall for each location
- Total annual snowfall for each location
- Average snowfall for each month across all locations
- Average annual snowfall across all locations
- The locations with the highest and lowest annual snowfall

## Input Data

The program reads `snowfall_data.csv` from the same directory as `design.py`. The CSV contains a `Location` column and 12 monthly columns named `Jan` through `Dec`. Snowfall values are stored as numbers measured in inches.

Blank location rows should be ignored. If a monthly value is blank, it will be treated as `0`. The file is opened with UTF-8 encoding and CSV newline handling enabled.

## Main Data Structures

- `months`: A list containing the 12 month abbreviations in calendar order.
- `results`: A list of tuples containing:
  - Location name
  - Dictionary of monthly snowfall values
  - Annual snowfall total
- `average_by_month`: A dictionary containing the average snowfall for each month across all locations.

## Program Flow

1. Import the Python `csv` and `pathlib` modules.
2. Build a file path to `snowfall_data.csv` using `design.py`'s location, so the program works regardless of the current working directory.
3. Open the CSV file and create a `DictReader`.
4. For each row:
   - Trim the location name.
   - Skip the row if the location is empty.
   - Read each month's snowfall value and convert it to a floating-point number.
   - Add the 12 monthly values to calculate the annual total.
   - Store the location, monthly values, and annual total in `results`.
5. If no valid location rows are found, print a clear message and stop.
6. Otherwise, print a formatted table with locations and monthly snowfall values.
7. Calculate and print:
   - The average snowfall for each month.
   - The average annual snowfall across locations.
   - The location with the maximum annual snowfall.
   - The location with the minimum annual snowfall.

## Core Operations

The annual total for a location is calculated as:

```text
annual_total = sum(monthly_snowfall.values())
```

The average annual snowfall is calculated as:

```text
average_annual = sum(all annual totals) / number of locations
```

The average for each month is calculated by summing that month's values across all locations and dividing by the number of locations.

## Output Design

The output is divided into two sections:

- A location table: location names on the left and one column per month
- A summary section: monthly averages followed by annual average, maximum location, and minimum location

All displayed snowfall values use one decimal place. Text alignment keeps the table readable when location names have different lengths.

## Error and Edge-Case Handling

- Blank or malformed location rows are skipped.
- Missing monthly values are interpreted as zero.
- If the CSV contains no valid location records, the program prints `No location data found in the selected CSV.`
- Non-numeric monthly values are not currently accepted; the program may raise a `ValueError` if such data is encountered.
- The CSV file path is resolved relative to the script, reducing working-directory errors.

## Testing Plan

Test the program with:

1. The provided `snowfall_data.csv` file
2. A CSV with one valid location
3. A CSV containing only blank location rows
4. A row containing blank monthly values
5. A row containing a location name but no snowfall values

For the provided data, verify that the table contains all locations, that annual totals equal the sum of their monthly values, and that the reported maximum and minimum match the computed annual totals.
