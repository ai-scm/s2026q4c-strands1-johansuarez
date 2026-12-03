import unittest
from unittest.mock import patch, Mock

import requests

from src.tools.weather import weather_forecast


class TestWeatherForecast(unittest.TestCase):

    @patch("src.tools.weather.requests.get")
    def test_weather_forecast(self, mock_get):
        points_response = Mock()

        points_response.json.return_value = {
            "properties": {
                "forecast": (
                    "https://api.weather.gov/"
                    "gridpoints/SEW/124,68/forecast"
                )
            }
        }

        forecast_response = Mock()

        forecast_response.json.return_value = {
            "properties": {
                "periods": [
                    {
                        "name": "Today",
                        "temperature": 55,
                        "temperatureUnit": "F",
                        "shortForecast": "Rain",
                        "probabilityOfPrecipitation": {
                            "value": 80
                        }
                    }
                ]
            }
        }

        mock_get.side_effect = [
            points_response,
            forecast_response
        ]

        result = weather_forecast("Seattle")

        self.assertEqual(result["city"], "Seattle")
        self.assertEqual(
            result["forecast"][0]["temperature"], 55
        )
        self.assertEqual(mock_get.call_count, 2)

    @patch("src.tools.weather.requests.get")
    def test_unknown_city(self, mock_get):
        result = weather_forecast("Madrid")

        self.assertIn("error", result)
        mock_get.assert_not_called()

    @patch("src.tools.weather.requests.get")
    def test_connection_error(self, mock_get):
        mock_get.side_effect = requests.ConnectionError()

        result = weather_forecast("Seattle")

        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()