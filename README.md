:

🌤 WeatherCast – Python API Project
Overview

WeatherCast is a Python script that fetches and logs weather data for Addis Ababa, Ethiopia, using the Open-Meteo API
.
It demonstrates:

Python requests for APIs

Data handling with pandas

Mapping numerical weather codes to human-readable descriptions

Saving results as a CSV and a log file

This project is part of a Phase 1 training mission for learning automation and API handling.

Features

Fetch current and hourly weather data

Convert UTC time to Addis Ababa local time (EAT)

Translate weather codes to descriptive text with emojis

Convert wind direction from degrees to compass points (N, NE, E…)

Export clean CSV for analysis

Save a log file with a readable summary

Usage

Clone the repository:

git clone https://github.com/your-username/weathercast.git
cd weathercast


Install dependencies (if you use venv, activate first):

pip install pandas requests


Run the script:

python weathercast.py


Outputs:

weathercast.csv → Hourly weather data with readable descriptions

weathercast.log → Current weather summary