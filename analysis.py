import csv
import statistics

# Load the cleaned dataset
with open("cleaned_mars_weather.csv", "r") as file:
    records = list(csv.DictReader(file))

min_temps = []
max_temps = []
pressures = []
temp_ranges = []
avg_temps = []

# Extract weather measurements
for row in records:
    minimum = float(row["Min_Temp"])
    maximum = float(row["Max_Temp"])

    min_temps.append(minimum)
    max_temps.append(maximum)
    pressures.append(float(row["Pressure"]))
    temp_ranges.append(float(row["Temp_Range"]))
    avg_temps.append((minimum + maximum) / 2)

# Display statistical results
print("===== MARS WEATHER ANALYSIS =====")

print("Total records:", len(records))

print("Average temperature:",
      round(statistics.mean(avg_temps), 2), "C")

print("Lowest recorded temperature:",
      min(min_temps), "C")

print("Highest recorded temperature:",
      max(max_temps), "C")

print("Average atmospheric pressure:",
      round(statistics.mean(pressures), 2), "Pa")

print("Highest atmospheric pressure:",
      max(pressures), "Pa")

print("Lowest atmospheric pressure:",
      min(pressures), "Pa")

print("Largest daily temperature variation:",
      max(temp_ranges), "C")

print("===== ANALYSIS COMPLETED =====")