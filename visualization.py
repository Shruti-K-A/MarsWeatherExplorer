
import csv
import json

# Load analysed weather data
with open("mars_anomaly_results.csv", "r") as file:
    records = list(csv.DictReader(file))

sols = []
minimum = []
maximum = []
pressure = []
longitude = []
temp_range = []
anomaly_sol = []
anomaly_temp = []

# Extract measurements
for row in records:
    sol = int(row["Sol"])
    temp = float(row["Min_Temp"])

    sols.append(sol)
    minimum.append(temp)
    maximum.append(float(row["Max_Temp"]))
    pressure.append(float(row["Pressure"]))
    longitude.append(float(row["Solar_Longitude"]))
    temp_range.append(float(row["Temp_Range"]))

    if row["Anomaly"] == "Yes":
        anomaly_sol.append(sol)
        anomaly_temp.append(temp)

# Generate HTML dashboard
html = """
<!DOCTYPE html>
<html>
<head>
<title>Mars Weather Explorer</title>

<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>


<style>
* {
    box-sizing: border-box;
}

body {
    background: radial-gradient(
        ellipse at top, #49251c, #111827 55%, #080c14
    );
    background-attachment: fixed;
    color: #f8fafc;
    font-family: 'Segoe UI', Arial, sans-serif;
    margin: 0;
    padding: 30px;
}

h1 {
    color: #fb923c;
    text-align: center;
    font-size: 38px;
    letter-spacing: 4px;
    margin-top: 35px;
}

p {
    text-align: center;
    color: #94a3b8;
    line-height: 1.6;
}

.chart {
    background: white;
    border-radius: 16px;
    margin: 25px auto;
    padding: 15px;
    height: 450px;
    width: 100%;
    overflow: hidden;
    box-shadow: 0 8px 30px rgba(0,0,0,0.3);
}

.stats {
    display: grid;
    grid-template-columns: repeat(
        auto-fit, minmax(180px, 1fr)
    );
    gap: 20px;
    margin: 35px 0;
}

.stat-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-top: 3px solid #fb923c;
    border-radius: 14px;
    padding: 25px;
    text-align: center;
}

.stat-card h2 {
    color: #fb923c;
    font-size: 30px;
    margin: 10px 0;
}

.stat-card p {
    font-size: 14px;
    margin: 5px;
}

.insights {
    background: #1e293b;
    border-left: 4px solid #fb923c;
    border-radius: 12px;
    padding: 25px;
    margin: 30px 0;
    line-height: 1.8;
}

.insights h2 {
    color: #fb923c;
}

@media (max-width: 600px) {
    body {
        padding: 12px;
    }

    h1 {
        font-size: 25px;
    }

    .chart {
        height: 400px;
    }
}
</style>

</head>

<body>

<h1>MARS WEATHER EXPLORER</h1>
<p>NASA Curiosity Rover | Martian Weather Analysis</p><div class="stats">

    <div class="stat-card">
        <p>Weather Records</p>
        <h2>4,717</h2>
        <p>Cleaned NASA observations</p>
    </div>

    <div class="stat-card">
        <p>Average Temperature</p>
        <h2>-43.42°C</h2>
        <p>Estimated daily average</p>
    </div>

    <div class="stat-card">
        <p>Atmospheric Pressure</p>
        <h2>817.42 Pa</h2>
        <p>Average pressure</p>
    </div>

    <div class="stat-card">
        <p>Detected Anomalies</p>
        <h2>42</h2>
        <p>0.89% of total records</p>
    </div>

</div>

<div id="temperature" class="chart"></div>
<div id="pressure" class="chart"></div>
<div id="variation" class="chart"></div>
<div id="anomaly" class="chart"></div>
<div class="insights">

    <h2>Scientific Insights</h2>

    <h3>1. Seasonal Temperature Patterns</h3>
    <p style="text-align: left;">
        The temperature data reveals recurring seasonal
        patterns across multiple Martian years.
        These variations are influenced by Mars's
        axial tilt and elliptical orbit.
    </p>

    <h3>2. Atmospheric Pressure Variation</h3>
    <p style="text-align: left;">
        Seasonal pressure changes are influenced by
        the condensation and sublimation of carbon
        dioxide at the Martian polar caps.
    </p>

    <h3>3. Daily Temperature Fluctuations</h3>
    <p style="text-align: left;">
        Mars has a thin atmosphere that retains
        relatively little heat, resulting in large
        temperature differences between day and night.
    </p>

    <h3>4. Temperature Anomaly Detection</h3>
    <p style="text-align: left;">
        Unusual minimum temperature readings are
        identified using a centered 15-record rolling
        median with a deviation threshold of 15°C.
        Flagged observations are preserved for further
        investigation rather than automatically removed.
    </p>

    <h3>5. Scientific Limitations</h3>
    <p style="text-align: left;">
        These observations represent Curiosity's
        measurement location and not the entire planet.
        Seasonal labels follow the northern hemisphere
        convention. The estimated average temperature
        is calculated from daily minimum and maximum
        measurements.
    </p>

</div>
<p>Source: NASA Curiosity Mars Weather Dataset</p>
<p>Outreach data; not a calibrated scientific archive.
Flagged anomalies are not confirmed sensor errors.</p>

<script>

const sols = SOL_DATA;
const minimum = MIN_DATA;
const maximum = MAX_DATA;
const pressure = PRESSURE_DATA;
const longitude = LONGITUDE_DATA;
const variation = RANGE_DATA;
const anomalySol = ANOMALY_SOL;
const anomalyTemp = ANOMALY_TEMP;

const config = {responsive: true};

// Graph 1: Temperature trends
Plotly.newPlot("temperature", [
    {
        x: sols,
        y: minimum,
        name: "Minimum Temperature",
        type: "scatter",
        mode: "lines",
        line: {color: "#2563eb"}
    },
    {
        x: sols,
        y: maximum,
        name: "Maximum Temperature",
        type: "scatter",
        mode: "lines",
        line: {color: "#ea580c"}
    }
], {
    title: "Martian Temperature Trends",
    xaxis: {title: "Sol"},
    yaxis: {title: "Temperature (°C)"}
}, config);

// Graph 2: Atmospheric pressure
Plotly.newPlot("pressure", [
    {
        x: longitude,
        y: pressure,
        type: "scatter",
        mode: "markers",
        marker: {color: "#7c3aed", size: 3}
    }
], {
    title: "Atmospheric Pressure vs Solar Longitude",
    xaxis: {title: "Solar Longitude (degrees)"},
    yaxis: {title: "Pressure (Pa)"}
}, config);

// Graph 3: Daily temperature variation
Plotly.newPlot("variation", [
    {
        x: sols,
        y: variation,
        type: "scatter",
        mode: "lines",
        line: {color: "#059669"}
    }
], {
    title: "Daily Temperature Variation",
    xaxis: {title: "Sol"},
    yaxis: {title: "Temperature Range (°C)"}
}, config);

// Graph 4: Anomaly detection
Plotly.newPlot("anomaly", [
    {
        x: sols,
        y: minimum,
        name: "Minimum Temperature",
        type: "scatter",
        mode: "lines",
        line: {color: "#64748b"}
    },
    {
        x: anomalySol,
        y: anomalyTemp,
        name: "Flagged Anomalies",
        type: "scatter",
        mode: "markers",
        marker: {color: "red", size: 8}
    }
], {
    title: "Temperature Anomaly Detection",
    xaxis: {title: "Sol"},
    yaxis: {title: "Temperature (°C)"}
}, config);

</script>
</body>
</html>
"""

# Insert actual weather data into HTML
html = html.replace("SOL_DATA", json.dumps(sols))
html = html.replace("MIN_DATA", json.dumps(minimum))
html = html.replace("MAX_DATA", json.dumps(maximum))
html = html.replace("PRESSURE_DATA", json.dumps(pressure))
html = html.replace("LONGITUDE_DATA", json.dumps(longitude))
html = html.replace("RANGE_DATA", json.dumps(temp_range))
html = html.replace("ANOMALY_SOL", json.dumps(anomaly_sol))
html = html.replace("ANOMALY_TEMP", json.dumps(anomaly_temp))
# Calculate dynamic dashboard statistics
total = len(records)

avg_temp = sum(
    (a + b) / 2 for a, b in zip(minimum, maximum)
) / total

avg_pressure = sum(pressure) / total

anomaly_rate = len(anomaly_sol) / total * 100

# Update summary cards
html = html.replace(
    "<h2>4,717</h2>", f"<h2>{total:,}</h2>"
)

html = html.replace(
    "<h2>-43.42°C</h2>", f"<h2>{avg_temp:.2f}°C</h2>"
)

html = html.replace(
    "<h2>817.42 Pa</h2>", f"<h2>{avg_pressure:.2f} Pa</h2>"
)

html = html.replace(
    "<h2>42</h2>", f"<h2>{len(anomaly_sol)}</h2>"
)

html = html.replace(
    "<p>0.89% of total records</p>",
    f"<p>{anomaly_rate:.2f}% of total records</p>"
)
# Save dashboard
with open("mars_dashboard.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Mars Weather Dashboard created successfully!")
print("File: mars_dashboard.html")
print("Total records:", len(records))
print("Anomalies displayed:", len(anomaly_sol))
