import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def get_city():
    """Get city name from the user."""
    city = input("Enter City Name: ").strip()

    if not city:
        raise ValueError("City name cannot be empty.")

    return city


def get_weather(city):
    """Fetch weather details from OpenWeatherMap API."""
    api_key = os.getenv("API_KEY")

    if not api_key:
        raise ValueError("API Key not found. Check your .env file.")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    if data.get("cod") != 200:
        raise ValueError(data.get("message", "City not found."))

    return data


def display_weather(data):
    """Display weather information."""
    city = data["name"]
    country = data["sys"]["country"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"].title()
    wind_speed = data["wind"]["speed"]

    print("\n========== Weather Report ==========")
    print(f"City        : {city}, {country}")
    print(f"Temperature : {temperature} °C")
    print(f"Weather     : {weather}")
    print(f"Humidity    : {humidity}%")
    print(f"Wind Speed  : {wind_speed} m/s")
    print("====================================")


def main():
    try:
        city = get_city()
        weather_data = get_weather(city)
        display_weather(weather_data)

    except ValueError as ve:
        print("Error:", ve)

    except requests.exceptions.HTTPError:
        print("Error: Invalid city name or API request failed.")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")

    except requests.exceptions.RequestException as re:
        print("Request Error:", re)

    except Exception as e:
        print("Unexpected Error:", e)


if __name__ == "__main__":
    main()