# Mars Weather Explorer

An interactive planetary weather analytics dashboard built using real NASA Curiosity Rover weather data.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Plotly](https://img.shields.io/badge/Visualization-Plotly.js-purple)
![Data](https://img.shields.io/badge/Data-NASA-orange)
![Deployment](https://img.shields.io/badge/Deployment-GitHub%20Pages-green)

## 🚀 Live Dashboard

[Launch Mars Weather Explorer](https://shruti-k-a.github.io/MarsWeatherExplorer/)

## Project Overview

Mars Weather Explorer is a data analytics project designed to investigate Martian weather conditions, seasonal temperature patterns, atmospheric pressure variations and unusual temperature measurements.

The project transforms raw NASA weather data into meaningful scientific insights through data preprocessing, statistical analysis, anomaly detection and interactive visualization.

## Key Highlights

| Metric | Result |
|---|---:|
| Raw NASA observations | 4,745 |
| Cleaned observations | 4,717 |
| Data retention | 99.41% |
| Estimated average temperature | -43.42°C |
| Average atmospheric pressure | 817.42 Pa |
| Flagged temperature anomalies | 42 |
| Interactive visualizations | 4 |

## Dashboard Preview

![Dashboard Overview](dashboard.png.png)

## Objectives

- Retrieve real-world weather data from NASA.
- Clean and preprocess raw weather observations.
- Analyse Martian temperature and atmospheric pressure.
- Investigate seasonal weather patterns.
- Detect unusual temperature measurements.
- Develop an interactive and responsive dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10 | Data processing and statistical analysis |
| Python Standard Library | API requests, JSON, CSV and statistics |
| HTML5 | Dashboard structure |
| CSS3 | Responsive interface and styling |
| JavaScript | Interactive dashboard functionality |
| Plotly.js | Interactive data visualization |
| JSON | Raw dataset storage |
| CSV | Processed dataset storage |
| NASA Weather API | Weather data source |
| Git and GitHub | Version control and project hosting |
| GitHub Pages | Website deployment |

## System Architecture

```mermaid
flowchart TD
    A[NASA Curiosity Weather API] --> B[Data Collection]
    B --> C[Raw JSON Dataset]
    C --> D[Data Cleaning and Preprocessing]
    D --> E[Cleaned CSV Dataset]
    E --> F[Statistical Analysis]
    E --> G[Seasonal Analysis]
    E --> H[Rolling Median Anomaly Detection]
    H --> I[Anomaly Results CSV]
    I --> J[Interactive Dashboard]
    F --> K[Scientific Interpretation]
    G --> K
    J --> L[GitHub Pages]
```

## Dataset

**Source:** NASA Curiosity Rover Weather API

[Access NASA Weather Dataset](https://mars.nasa.gov/rss/api/?feed=weather&category=msl&feedtype=json)

The dataset contains weather observations collected by the Curiosity Rover on Mars.

### Dataset Parameters

- Sol (Martian solar day)
- Terrestrial date
- Minimum temperature
- Maximum temperature
- Atmospheric pressure
- Solar longitude
- Daily temperature range (derived feature)

## Data Cleaning Log

| Parameter | Result |
|---|---:|
| Original records | 4,745 |
| Cleaned records | 4,717 |
| Removed records | 28 |
| Data retention | 99.41% |

### Preprocessing Operations

- Converted numerical strings into numeric values.
- Removed records containing missing or invalid essential numerical measurements.
- Sorted observations by Martian solar day.
- Calculated daily temperature range.
- Preserved the original JSON dataset.
- Exported cleaned observations into CSV format.

## Feature Engineering

### Daily Temperature Range

Daily temperature range is calculated as:

```
Temperature Range = Maximum Temperature - Minimum Temperature
```

### Estimated Daily Average Temperature

```
Average Temperature = (Minimum Temperature + Maximum Temperature) / 2
```

This represents an estimate based on daily temperature extremes rather than a directly measured daily mean.

## Statistical Analysis Results

| Measurement | Result |
|---|---:|
| Estimated average temperature | -43.42°C |
| Lowest recorded temperature | -100°C |
| Highest recorded temperature | 11°C |
| Average atmospheric pressure | 817.42 Pa |
| Highest atmospheric pressure | 925 Pa |
| Lowest atmospheric pressure | 679 Pa |
| Largest daily temperature variation | 106°C |

## Seasonal Weather Analysis

Martian seasons are classified using solar longitude (Ls), following the northern hemisphere convention.

| Season | Solar Longitude | Records | Avg. Temperature | Avg. Pressure |
|---|---|---:|---:|---:|
| Spring | 0–90° | 1,289 | -50.49°C | 856.31 Pa |
| Summer | 90–180° | 1,235 | -46.42°C | 747.29 Pa |
| Autumn | 180–270° | 1,083 | -36.08°C | 832.75 Pa |
| Winter | 270–360° | 1,110 | -39.01°C | 835.34 Pa |

The upper boundary of each seasonal interval is excluded.

These seasonal labels follow the northern hemisphere convention and do not represent local southern hemisphere season names.

### Weather Analysis Visualization

![Weather Analysis](weather_analysis.png.png)

## Anomaly Detection

The project uses a centered rolling median algorithm to identify potentially abnormal minimum temperature readings.

### Algorithm Parameters

| Parameter | Value |
|---|---|
| Window size | 15 observations |
| Minimum observations | 5 |
| Deviation threshold | 15°C |
| Measurement | Minimum temperature |
| Window alignment | Centered |

An observation is flagged when:

```
Absolute(Current Temperature - Rolling Median) > 15°C
```

### Algorithm Workflow

1. Read the cleaned weather observations.
2. Extract minimum temperature values.
3. Calculate the centered rolling median.
4. Calculate the absolute deviation from the median.
5. Flag observations exceeding the threshold.
6. Export the anomaly detection results.
7. Display flagged observations on the dashboard.

### Anomaly Detection Results

| Parameter | Result |
|---|---:|
| Total observations | 4,717 |
| Flagged anomalies | 42 |
| Unflagged observations | 4,675 |
| Anomaly rate | 0.89% |

Flagged observations are preserved rather than automatically deleted because unusual readings may represent genuine weather events.

![Anomaly Detection](anomaly_detection.png.png)

## Interactive Dashboard

The dashboard provides:

- Dynamically calculated summary statistics.
- Minimum and maximum temperature trends.
- Atmospheric pressure versus solar longitude.
- Daily temperature variation.
- Temperature anomaly visualization.
- Interactive zoom and hover controls.
- Responsive Mars-themed interface.
- Scientific insights and limitations.

## Scientific Findings

- Temperature observations exhibit recurring seasonal patterns.
- Atmospheric pressure varies across Martian seasons.
- Seasonal carbon dioxide condensation and sublimation at the polar caps contribute to atmospheric pressure variations.
- Mars's thin atmosphere contributes to large daily temperature fluctuations.
- Rolling median analysis identifies unusual observations for further investigation.

## Project Structure

```text
MarsWeatherExplorer/
├── fetch_data.py
├── clean_data.py
├── analysis.py
├── seasonal_analysis.py
├── anomaly_detection.py
├── visualization.py
├── mars_weather.json
├── cleaned_mars_weather.csv
├── mars_anomaly_results.csv
├── mars_dashboard.html
├── index.html
├── dashboard.png.png
├── weather_analysis.png.png
├── anomaly_detection.png.png
├── .gitignore
└── README.md
```

## How to Run

### Requirements

- Python 3.10 or a compatible Python 3 version.
- A modern web browser.
- Internet connection for NASA API access and Plotly.js.

No external Python packages are required.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shruti-K-A/MarsWeatherExplorer.git
cd MarsWeatherExplorer
```

Alternatively, download the repository as a ZIP file and extract it.

### Step 2: Fetch Weather Data (Optional)

```bash
python fetch_data.py
```

**Note:** This overwrites the existing raw JSON dataset. Back up the original dataset before downloading new observations.

Skip this step to reproduce the results documented in this README.

### Step 3: Run the Data Processing Pipeline

```bash
python clean_data.py
python analysis.py
python seasonal_analysis.py
python anomaly_detection.py
python visualization.py
```

### Step 4: Open the Dashboard

Open `mars_dashboard.html` in a web browser.

An internet connection is required to load Plotly.js.

### Step 5: Update the Website Entry File

On Windows CMD:

```cmd
copy /Y mars_dashboard.html index.html
```

Upload the updated files to GitHub to publish the regenerated dashboard.

## Testing and Validation

The project was tested for:

- NASA API connectivity.
- Data cleaning consistency.
- Statistical result reproducibility.
- Seasonal analysis consistency.
- Anomaly detection consistency.
- Dashboard generation.
- Interactive graph functionality.
- Desktop and mobile responsiveness.
- GitHub Pages deployment.

## Scientific Limitations

- The observations represent Curiosity's measurement location rather than the entire Martian surface.
- Estimated daily average temperatures are calculated using minimum and maximum measurements.
- Missing observations may affect statistical results.
- Rolling median windows contain available observations, not necessarily consecutive Martian days.
- Flagged anomalies are not confirmed sensor errors.
- The NASA weather feed is intended for public outreach and should not replace calibrated scientific datasets from the NASA Planetary Data System (PDS).
- Reported statistics correspond to the dataset snapshot used during development.
- The deployed dashboard displays a processed dataset snapshot rather than continuously updating live weather measurements.

## Future Enhancements

- Automated periodic weather data updates.
- Interactive date and season filters.
- Comparison across Martian years.
- Weather forecasting using machine learning.
- Integration with calibrated scientific datasets.
- Offline visualization support.

## Learning Outcomes

- REST API integration
- Data preprocessing
- Exploratory data analysis
- Feature engineering
- Statistical analysis
- Anomaly detection
- Interactive data visualization
- Frontend dashboard development
- Scientific data interpretation
- Version control
- Website deployment

## Acknowledgement

NASA and the Curiosity Rover mission for providing publicly accessible Martian weather observations.

Developed as an independent educational and data analytics project. This project is not affiliated with or endorsed by NASA.

## Project Links

- [Live Dashboard](https://shruti-k-a.github.io/MarsWeatherExplorer/)
- [GitHub Repository](https://github.com/Shruti-K-A/MarsWeatherExplorer)
- [NASA Mars Exploration](https://mars.nasa.gov/)
- [NASA Planetary Data System](https://pds.nasa.gov/)
