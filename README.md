# Mars Weather Explorer

An interactive planetary weather analytics dashboard built using real NASA Curiosity Rover weather data.

## 🚀 Live Dashboard

[Explore Mars Weather Explorer](https://shruti-k-a.github.io/MarsWeatherExplorer/)

## Project Overview
Mars Weather Explorer is a data analytics project designed to investigate Martian weather conditions, seasonal temperature patterns, atmospheric pressure variations and unusual temperature measurements.



The project transforms raw NASA weather data into meaningful scientific insights through data preprocessing, statistical analysis, anomaly detection and interactive visualization.



\## Objectives



\- Retrieve real-world weather data from NASA.

\- Clean and preprocess raw weather observations.

\- Analyse Martian temperature and atmospheric pressure.

\- Investigate seasonal weather patterns.

\- Detect unusual temperature measurements.

\- Develop an interactive and responsive dashboard.



\## Technologies Used



\- Python 3.10

\- HTML5

\- CSS3

\- JavaScript

\- Plotly.js

\- NASA Curiosity Weather API

\- JSON and CSV

\- Python Standard Library



\## System Architecture



NASA Weather API

&#x20;       |

Data Collection

&#x20;       |

Raw JSON Dataset

&#x20;       |

Data Cleaning and Preprocessing

&#x20;       |

Statistical and Seasonal Analysis

&#x20;       |

Rolling Median Anomaly Detection

&#x20;       |

Interactive Dashboard



\## Dataset



Source: NASA Curiosity Rover Weather API



https://mars.nasa.gov/rss/api/?feed=weather\&category=msl\&feedtype=json



Dataset parameters:



\- Sol (Martian solar day)

\- Terrestrial date

\- Minimum temperature

\- Maximum temperature

\- Atmospheric pressure

\- Solar longitude

\- Daily temperature range



\## Data Cleaning Log



| Parameter | Result |

|---|---:|

| Original records | 4745 |

| Cleaned records | 4717 |

| Removed records | 28 |

| Data retention | 99.41% |



Preprocessing operations:



\- Converted numerical strings into numeric values.

\- Removed records containing missing or invalid essential numerical measurements.

\- Sorted observations by Martian solar day.

\- Calculated daily temperature range.

\- Preserved the original JSON dataset.

\- Exported cleaned observations into CSV format.



\## Feature Engineering



Daily Temperature Range:



Temperature Range = Maximum Temperature - Minimum Temperature



Estimated Daily Average Temperature:



Average Temperature = (Minimum Temperature + Maximum Temperature) / 2



\## Statistical Analysis Results



| Measurement | Result |

|---|---:|

| Estimated average temperature | -43.42 C |

| Lowest recorded temperature | -100 C |

| Highest recorded temperature | 11 C |

| Average atmospheric pressure | 817.42 Pa |

| Highest atmospheric pressure | 925 Pa |

| Lowest atmospheric pressure | 679 Pa |

| Largest daily temperature variation | 106 C |



\## Seasonal Weather Analysis



Martian seasons are classified using solar longitude (Ls), following the northern hemisphere convention.



| Season | Solar Longitude | Avg Temperature | Avg Pressure |

|---|---|---:|---:|

| Spring | 0-90 degrees | -50.49 C | 856.31 Pa |

| Summer | 90-180 degrees | -46.42 C | 747.29 Pa |

| Autumn | 180-270 degrees | -36.08 C | 832.75 Pa |

| Winter | 270-360 degrees | -39.01 C | 835.34 Pa |



The upper boundary of each seasonal interval is excluded.



\## Anomaly Detection



The project uses a centered rolling median algorithm to identify potentially abnormal minimum temperature readings.



Algorithm parameters:



\- Window size: 15 observations

\- Minimum observations: 5

\- Deviation threshold: 15 degrees Celsius

\- Measurement: Minimum temperature



An observation is flagged when:



Absolute(Current Temperature - Rolling Median) > 15



\### Anomaly Detection Results



| Parameter | Result |

|---|---:|

| Total observations | 4717 |

| Flagged anomalies | 42 |

| Unflagged observations | 4675 |

| Anomaly rate | 0.89% |



Flagged observations are preserved rather than automatically deleted because unusual readings may represent genuine weather events.



\## Interactive Dashboard



The dashboard provides:



\- Dynamically calculated summary statistics

\- Minimum and maximum temperature trends

\- Atmospheric pressure versus solar longitude

\- Daily temperature variation

\- Temperature anomaly visualization

\- Interactive zoom and hover controls

\- Responsive Mars-themed interface

\- Scientific insights and limitations



\## Scientific Findings



\- Temperature observations exhibit recurring seasonal patterns.

\- Atmospheric pressure varies across Martian seasons.

\- Seasonal carbon dioxide condensation and sublimation at the polar caps contribute to atmospheric pressure variations.

\- Mars's thin atmosphere contributes to large daily temperature fluctuations.

\- Rolling median analysis identifies unusual observations for further investigation.



\## Project Structure



MarsWeatherExplorer/

&#x20;   fetch\_data.py

&#x20;   clean\_data.py

&#x20;   analysis.py

&#x20;   seasonal\_analysis.py

&#x20;   anomaly\_detection.py

&#x20;   visualization.py

&#x20;   mars\_weather.json

&#x20;   cleaned\_mars\_weather.csv

&#x20;   mars\_anomaly\_results.csv

&#x20;   mars\_dashboard.html

&#x20;   README.md



\## How to Run



Python 3.10 or a compatible Python 3 version is required.



No external Python packages are required.



To optionally download the latest available NASA dataset:



&#x20;   python fetch\_data.py



Note: This overwrites the existing raw JSON dataset.



Run the data processing pipeline:



&#x20;   python clean\_data.py

&#x20;   python analysis.py

&#x20;   python seasonal\_analysis.py

&#x20;   python anomaly\_detection.py

&#x20;   python visualization.py



Open mars\_dashboard.html in a web browser.



An internet connection is required to load Plotly.js.



\## Scientific Limitations



\- The observations represent Curiosity's measurement location rather than the entire Martian surface.

\- Estimated daily average temperatures are calculated using minimum and maximum measurements.

\- Missing observations may affect statistical results.

\- Rolling median windows contain available observations, not necessarily consecutive Martian days.

\- Flagged anomalies are not confirmed sensor errors.

\- The NASA weather feed is intended for public outreach and should not replace calibrated scientific datasets from the NASA Planetary Data System (PDS).

\- Reported statistics correspond to the dataset snapshot used during development.



\## Future Enhancements



\- Automated periodic weather data updates

\- Interactive date and season filters

\- Comparison across Martian years

\- Weather forecasting using machine learning

\- Integration with calibrated scientific datasets

\- Offline visualization support



\## Learning Outcomes



\- API integration

\- Data preprocessing

\- Exploratory data analysis

\- Feature engineering

\- Statistical analysis

\- Anomaly detection

\- Interactive data visualization

\- Frontend dashboard development

\- Scientific data interpretation



\## Acknowledgement



NASA and the Curiosity Rover mission for providing publicly accessible Martian weather observations.



Developed as an independent educational and data analytics project.


## Dashboard Screenshots

### 1. Mars Weather Explorer Dashboard

![Dashboard Overview](dashboard.png.png)

### 2. Martian Weather Analysis

![Weather Analysis](weather_analysis.png.png)

### 3. Temperature Anomaly Detection

![Anomaly Detection](anomaly_detection.png.png)
