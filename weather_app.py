API_KEY = "a605fcee1df2044f6aedf3c16a22498e"
import requests

API_KEY = "YOUR_API_KEY_HERE"

city = input("Enter City Name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if response.status_code == 200:
        print("\n--- WEATHER REPORT ---")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

        celsius = data["main"]["temp"]
        fahrenheit = (celsius * 9/5) + 32
        print("Temperature:", round(fahrenheit, 2), "°F")

    else:
        print("Error:", data.get("message", "Unable to fetch weather"))

except requests.exceptions.RequestException:
    print("Network error! Please try again.")