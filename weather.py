import requests
import os  # Built-in Python tool for reading computer systems
from dotenv import load_dotenv  # The library we just installed

# 1. Unlock the vault! This loads the secrets from the .env file
load_dotenv()

# 2. Go into the vault and grab the specific key we need
api_key = os.getenv("WEATHER_API_KEY")

base_url = "http://api.weatherapi.com/v1/current.json"

print("👋 Welcome to the Live Weather App!")
print("-" * 30)

while True:
    user_city = (
        input("\n🏙️ Enter a city name (or type 'exit' to quit): ").strip().lower()
    )

    if user_city == "exit":
        print("Goodbye! 👋")
        break

    my_instructions = {"key": api_key, "q": user_city}  # Now our key is safely hidden!

    response = requests.get(base_url, params=my_instructions)
    if response.status_code == 200:
        data = response.json()
        city = data["location"]["name"]
        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        print(f"\n🌤️ Current weather in {city}:")
        print(f"Temperature: {temp_c}°C")
        print(f"Condition: {condition}")
    else:
        print("❌ City not found. Please try again.")
