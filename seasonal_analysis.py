import csv
import statistics

# Load the cleaned dataset
with open("cleaned_mars_weather.csv", "r") as file:
    records = list(csv.DictReader(file))

# Create groups for Martian seasons
seasons = {
    "Spring": [],
    "Summer": [],
    "Autumn": [],
    "Winter": []
}

# Classify records using solar longitude
for row in records:
    ls = float(row["Solar_Longitude"]) % 360

    if ls < 90:
        season = "Spring"
    elif ls < 180:
        season = "Summer"
    elif ls < 270:
        season = "Autumn"
    else:
        season = "Winter"

    seasons[season].append(row)

# Analyse each season
print("===== MARS SEASONAL ANALYSIS =====")

for season, readings in seasons.items():

    if not readings:
        continue

    temperatures = []
    pressures = []

    for row in readings:
        minimum = float(row["Min_Temp"])
        maximum = float(row["Max_Temp"])

        temperatures.append((minimum + maximum) / 2)
        pressures.append(float(row["Pressure"]))

    print("\nSeason:", season)
    print("Total records:", len(readings))
    print("Average temperature:",
          round(statistics.mean(temperatures), 2), "C")
    print("Average pressure:",
          round(statistics.mean(pressures), 2), "Pa")

print("\n===== ANALYSIS COMPLETED =====")