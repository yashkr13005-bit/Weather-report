import requests
from dotenv import load_dotenv
import os


load_dotenv()


def openweather(city_name):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        print("Error: OPENWEATHER_API_KEY not found in .env file.")
        return

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city_name}&appid={api_key}&units=metric"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        content = response.json()

        print(f"\nWeather in {city_name}")
        print(f"Sky looks like {content['weather'][0]['description']}")
        print(f"Current temperature: {content['main']['temp']}°C")
        print(f"Humidity: {content['main']['humidity']}%")
        print(f"Wind speed: {content['wind']['speed']} m/s")

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("Error: City not found. Please enter a valid city name.")
        elif response.status_code == 401:
            print("Error: Invalid API key.")
        else:
            print(f"HTTP Error: {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to OpenWeather. Check your internet connection.")

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again later.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")


city_name = input("Enter city name to search: ").strip()

if city_name:
    openweather(city_name)
else:
    print("Please enter a city name.")