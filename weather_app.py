import requests
import os

API_KEY = os.environ["OPENWEATHER_KEY"]

def get_forecast(city):
    url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        print("\n===== 5-DAY WEATHER FORECAST =====")

        daily = {}

        for item in data["list"]:
            date = item["dt_txt"].split(" ")[0]

            if date not in daily and "12:00:00" in item["dt_txt"]:
                daily[date] = item

        for date, item in daily.items():
            print("\nDate:", date)
            print("Temperature:", item["main"]["temp"], "°C")
            print("Weather:", item["weather"][0]["description"])

    except requests.exceptions.RequestException:
        print("Unable to get forecast. Please try again.")

city = input("Enter city for forecast: ")
get_forecast(city)
