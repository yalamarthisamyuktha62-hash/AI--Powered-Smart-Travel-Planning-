import requests


def get_weather(city):

    api_key = "YOUR_OPENWEATHER_API_KEY"

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()

            temperature = data["main"]["temp"]
            description = data["weather"][0]["description"]

            return {
                "city": city,
                "temperature": temperature,
                "description": description
            }

        return {"error": "Weather information not available."}

    except requests.RequestException:
        return {"error": "Unable to connect to weather service."}
