
import os
import requests
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


# Get weather information
def get_weather(city):

    try:
        response = requests.get(
            URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        if response.status_code == 404:
            print("City not found!")
            return None

        if response.status_code == 401:
            print("Invalid API key!")
            return None

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:
        print("Network problem. Check your internet connection.")
        return None


# Display weather information
def display_weather(data):

    print("\n========== WEATHER REPORT ==========")

    print("City:", data.get("name"))

    main = data.get("main", {})
    weather = data.get("weather", [{}])
    wind = data.get("wind", {})

    print("Temperature:", main.get("temp"), "°C")
    print("Humidity:", main.get("humidity"), "%")
    print("Weather:", weather[0].get("description"))
    print("Wind Speed:", wind.get("speed"), "m/s")

    print("====================================")


# Main program
while True:

    city = input("\nEnter city name (blank to exit): ").strip()

    if city == "":
        print("Thank you for using Weather App!")
        break

    data = get_weather(city)

    if data:
        display_weather(data)
