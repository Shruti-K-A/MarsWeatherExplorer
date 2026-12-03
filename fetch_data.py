import urllib.request
import json

# NASA Curiosity Rover Weather API
url = "https://mars.nasa.gov/rss/api/?feed=weather&category=msl&feedtype=json"

print("Fetching Mars weather data from NASA...")

try:
    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not data.get("soles"):
        raise ValueError("No weather records received")

    # Save the original dataset
    with open("mars_weather.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Data downloaded successfully!")
    print("Total records:", len(data["soles"]))
    print("File saved: mars_weather.json")

except Exception as error:
    print("Data collection failed:", error)