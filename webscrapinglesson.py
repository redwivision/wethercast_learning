import requests
import pandas as pd
from datetime import datetime, timedelta
headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"}
url = (
    "https://api.open-meteo.com/v1/forecast?"
    "latitude=9.03&longitude=38.74&current_weather=true&"
    "hourly=temperature_2m,weathercode,windspeed_10m,winddirection_10m"
)
response = requests.get(url)
with open("weathercast.html" , "w") as f:
  f.write(response.text[:1000])
data = response.json()
hourly = data.get('hourly', {})

weather_map = {
    0: "Clear sky ☀️",
    1: "Mainly clear 🌤️",
    2: "Partly cloudy ⛅",
    3: "Overcast ☁️",
    45: "Fog 🌫️",
    48: "Depositing rime fog 🌫️",
    51: "Light drizzle 🌦️",
    53: "Moderate drizzle 🌦️",
    55: "Dense drizzle 🌦️",
    61: "Slight rain 🌧️",
    63: "Moderate rain 🌧️",
    65: "Heavy rain 🌧️",
    71: "Slight snow ❄️",
    73: "Moderate snow ❄️",
    75: "Heavy snow ❄️",
    95: "Thunderstorm ⛈️",
}

current = data.get('current_weather', {})
temperature = current.get('temperature', 'No temperature data')
windspeed = current.get('windspeed', 'No windspeed data')
winddirection = current.get('winddirection', 'No winddirection data')
time = current.get('time', 'No time data')
weather_code = current.get('weathercode', 'No weather code data')

def utc_to_eat(utc_dt):
    # Convert UTC datetime to East Africa Time (EAT)
    dt = datetime.fromisoformat(utc_dt)
    return (dt + timedelta(hours=3)).strftime("%Y-%m-%d %H:%M")

def wind_dir_text(deg):
   directions = [
        "N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
        "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"
    ]
   return directions[round(deg % 360 / 45) % 8]
#as a data frame
df = pd.DataFrame(hourly)
if "weathercode" in df.columns:
    df["description"] = df["weathercode"].map(weather_map).fillna("Unknown")
df["time"] = df["time"].map(utc_to_eat)
df["winddirection_text"] = df["winddirection_10m"].map(wind_dir_text)

df.to_csv("weathercast.csv", index=False)
#print(df.to_string())

with open("weathercast.log", "w") as f:
    f.write(f"At {utc_to_eat(time)} the temperature is {temperature}°C, "
            f"windspeed is {windspeed} km/h, winddirection is {winddirection}° "
            f"({wind_dir_text(winddirection)}), weather: {weather_map.get(weather_code, 'Unknown')}\n")

