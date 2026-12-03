import csv
import statistics

# Load the cleaned dataset
with open("cleaned_mars_weather.csv", "r") as file:
    records = list(csv.DictReader(file))

temperatures = []

for row in records:
    temperatures.append(float(row["Min_Temp"]))

window_size = 15
threshold = 15
anomaly_count = 0

# Detect abnormal temperature readings
for i in range(len(records)):

    start = max(0, i - 7)
    end = min(len(records), i + 8)

    window = temperatures[start:end]

    records[i]["Rolling_Median"] = ""
    records[i]["Deviation"] = ""
    records[i]["Anomaly"] = "Not evaluated"

    if len(window) < 5:
        continue

    median = statistics.median(window)
    deviation = abs(temperatures[i] - median)

    records[i]["Rolling_Median"] = round(median, 2)
    records[i]["Deviation"] = round(deviation, 2)

    if deviation > threshold:
        records[i]["Anomaly"] = "Yes"
        anomaly_count += 1
    else:
        records[i]["Anomaly"] = "No"

# Save the results
with open("mars_anomaly_results.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=records[0].keys()
    )
    writer.writeheader()
    writer.writerows(records)

print("===== ANOMALY DETECTION =====")
print("Total records:", len(records))
print("Window size:", window_size)
print("Threshold:", threshold, "C")
print("Anomalies detected:", anomaly_count)
print("Results saved successfully!")