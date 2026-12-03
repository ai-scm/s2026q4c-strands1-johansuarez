from urllib.parse import urlparse

import requests
from strands import tool


NWS_API = "https://api.weather.gov"

HEADERS = {
    "User-Agent": "strands-travel-agent/1.0",
    "Accept": "application/geo+json"
}

CITY_COORDINATES = {
    "seattle": (47.6061, -122.3328),
    "atlanta": (33.7490, -84.3880),
    "new york": (40.7128, -74.0060)
}


@tool
def weather_forecast(city: str) -> dict:
    """Get real weather forecasts and temperature information.

    Use this tool when the user asks about weather,
    rain, temperatures or what clothes to pack.

    Args:
        city: Destination city in English.
    """
    print(f"[Tool] weather_forecast: {city}")

    destination = city.strip().lower()
    coordinates = CITY_COORDINATES.get(destination)

    if coordinates is None:
        return {
            "city": city,
            "error": "Weather data is not supported for this city."
        }

    latitude, longitude = coordinates

    try:
        # First request: retrieve forecast URL
        points_response = requests.get(
            f"{NWS_API}/points/{latitude},{longitude}",
            headers=HEADERS,
            timeout=15,
            allow_redirects=False
        )

        points_response.raise_for_status()

        forecast_url = points_response.json()[
            "properties"
        ]["forecast"]

        parsed_url = urlparse(forecast_url)

        if (
            parsed_url.scheme != "https"
            or parsed_url.netloc != "api.weather.gov"
            or not parsed_url.path.startswith("/gridpoints/")
        ):
            return {
                "city": city,
                "error": "Invalid forecast URL."
            }

        # Second request: retrieve weather forecast
        forecast_response = requests.get(
            forecast_url,
            headers=HEADERS,
            timeout=15,
            allow_redirects=False
        )

        forecast_response.raise_for_status()

        periods = forecast_response.json()[
            "properties"
        ]["periods"]

        forecast = [
            {
                "period": period["name"],
                "temperature": period["temperature"],
                "unit": period["temperatureUnit"],
                "precipitation_probability": period.get(
                    "probabilityOfPrecipitation", {}
                ).get("value"),
                "conditions": period["shortForecast"]
            }
            for period in periods[:14]
        ]

        return {
            "city": city,
            "source": "National Weather Service",
            "forecast": forecast
        }

    except (requests.RequestException, KeyError, ValueError, TypeError):
        return {
            "city": city,
            "error": "Unable to retrieve weather information."
        }