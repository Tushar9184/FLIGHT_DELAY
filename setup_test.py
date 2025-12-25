import openmeteo_requests
import requests_cache
from retry_requests import retry

# 1. Setup the Open-Meteo API client with cache
cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session=retry_session)

# 2. Test: Get weather for Delhi Airport (IGIA) for a past date
url = "https://archive-api.open-meteo.com/v1/archive"
params = {
	"latitude": 28.5562, # Delhi Airport Lat
	"longitude": 77.1000, # Delhi Airport Long
	"start_date": "2023-01-01",
	"end_date": "2023-01-01",
	"hourly": ["temperature_2m", "rain", "wind_speed_10m"]
}

print("Testing Weather API connection...")
responses = openmeteo.weather_api(url, params=params)
response = responses[0]

print(f"Success! Fetched weather data for: {response.Latitude()}°N, {response.Longitude()}°E")
print("Your environment is ready for Research-Grade work.")