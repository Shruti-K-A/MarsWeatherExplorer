import json
import csv

# Load the saved NASA dataset
with open("mars_weather.json", "r", encoding="utf-8") as file:
    data = json.load(file)

records = data["soles"]

# Convert readings into numbers
def convert(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None

cleaned_data = []

for record in records:
    sol = convert(record["sol"])
    min_temp = convert(record["min_temp"])
    max_temp = convert(record["max_temp"])
    pressure = convert(record["pressure"])
    ls = convert(record["ls"])

    # Skip records with missing essential values
    if None in (sol, min_temp, max_temp, pressure, ls):
        continue

    cleaned_data.append([
        int(sol),
        record["terrestrial_date"],
        min_temp,
        max_temp,
        pressure,
        ls,
        max_temp - min_temp
    ])

# Arrange records in chronological order
cleaned_data.sort(key=lambda row: row[0])

# Save the cleaned dataset
with open("cleaned_mars_weather.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Sol", "Date", "Min_Temp", "Max_Temp",
        "Pressure", "Solar_Longitude", "Temp_Range"
    ])

    writer.writerows(cleaned_data)

print("Data cleaning completed!")
print("Original records:", len(records))
print("Cleaned records:", len(cleaned_data))
print("Removed records:", len(records) - len(cleaned_data))