# 🌦️ Weather App – Live Weather & 5-Day Forecast

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/API-OpenWeather-orange?style=for-the-badge&logo=icloud&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Development-yellow?style=for-the-badge" />
</p>

<p align="center">
  <b>A simple and interactive Python application to explore real-time weather information and a 5-day forecast for any city around the world.</b>
</p>

---

## 🌍 About the Project

The **Weather App** is a Python-based application that uses the OpenWeather API to fetch live weather information.

Simply enter a city name to discover its current weather conditions, temperature, humidity, wind speed and upcoming five-day forecast.

## ✨ Key Features

- 🌡️ **Live Temperature** – Displays temperature in Celsius.
- 💧 **Humidity Details** – Shows current humidity percentage.
- 🌤️ **Weather Conditions** – Provides a short weather description.
- 💨 **Wind Speed** – Displays current wind speed.
- 📅 **5-Day Forecast** – Shows upcoming daily weather information.
- 🔍 **City Search** – Search for weather information by city name.
- ⚠️ **Error Handling** – Handles invalid cities and API errors.
- 🔐 **API Key Security** – Protects API credentials using environment variables.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Requests | API communication |
| python-dotenv | Environment variable management |
| OpenWeather API | Live weather data |
| JSON | API response handling |

## 📂 Project Structure

```text
Weather-App/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd Weather-App
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your API key**

Create a `.env` file in the project directory:

```env
OPENWEATHER_KEY=your_api_key_here
```

Get your free API key from [OpenWeather](https://openweathermap.org/).

**5. Run the application**

```bash
python main.py
```

## 📊 Sample Output

```text
========== CURRENT WEATHER ==========

City: Chennai
Temperature: 29.5 °C
Humidity: 75 %
Weather: scattered clouds
Wind Speed: 3.5 m/s

=====================================

========== 5-DAY FORECAST ==========

Date        Temperature    Weather
2026-12-30     28 °C       Clouds
2026-12-31     29 °C       Clear sky
2027-01-01     27 °C       Rain
2027-01-02     28 °C       Clouds
2027-01-03     30 °C       Clear sky

=====================================
```

*Sample values are illustrative, not live readings.*

## 🔒 Security & Best Practices

- Store the API key in `.env`.
- Never upload `.env` to GitHub.
- Add `.env` to `.gitignore`.
- Use request timeouts and handle API errors.
- Use the API responsibly.

## 🎯 Learning Outcomes

Through this project, I learned:

- REST API integration using Python.
- HTTP requests and JSON parsing.
- Working with external APIs.
- Environment variable management.
- Exception handling.
- Building a real-world application.

## 🚀 Future Improvements

- Create a graphical user interface.
- Add weather icons.
- Display sunrise and sunset times.
- Add weather information for multiple cities.

---

<p align="center">
  <b>🌦️ Turning Real-Time Weather Data into Useful Information!</b>
  <br/>
  <br/>
  Developed as part of <b>InternCircle – Python Programming Internship | Project 05</b>
</p>