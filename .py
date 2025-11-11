import requests

def get_weather(city_name):
    # Replace YOUR_API_KEY with your free OpenWeatherMap API key
    api_key = "YOUR_API_KEY"
    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city_name,
        "appid": api_key,
        "units": "metric"  # For Celsius
    }

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if data["cod"] == 200:
            print(f"\n🌦 Weather Information for {data['name']}, {data['sys']['country']}:")
            print(f"Temperature: {data['main']['temp']}°C")
            print(f"Feels Like: {data['main']['feels_like']}°C")
            print(f"Humidity: {data['main']['humidity']}%")
            print(f"Weather: {data['weather'][0]['description'].capitalize()}")
            print(f"Wind Speed: {data['wind']['speed']} m/s")
        else:
            print("❌ City not found! Please check the name.")
    except Exception as e:
        print(f"⚠️ Error: {e}")

# Run the function
city = input("Enter city name: ")
get_weather(city)
