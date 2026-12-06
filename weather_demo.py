#!/usr/bin/env python3
"""Look up sample weather data through a local mock API."""

import argparse
import json
from pathlib import Path


class MockWeatherAPI:
    """A deterministic stand-in for a remote weather service."""

    _weather_by_city = {
        "San Francisco": {"temperature_c": 18, "condition": "Foggy"},
        "Tokyo": {"temperature_c": 22, "condition": "Cloudy"},
        "Reykjavik": {"temperature_c": 7, "condition": "Windy"},
    }

    def get_current_weather(self, city):
        normalized_city = city.strip().title()
        try:
            weather = self._weather_by_city[normalized_city]
        except KeyError as error:
            raise ValueError(f"No mock weather data for city: {city}") from error
        return {"city": normalized_city, **weather}


def load_cities(input_path):
    with input_path.open(encoding="utf-8") as input_file:
        data = json.load(input_file)

    cities = data.get("cities") if isinstance(data, dict) else None
    if not isinstance(cities, list) or not cities:
        raise ValueError('Input must be a JSON object with a non-empty "cities" array.')
    if not all(isinstance(city, str) and city.strip() for city in cities):
        raise ValueError('Every item in "cities" must be a non-empty string.')
    return cities


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).with_name("sample_input.json"),
        help="JSON file containing a cities array (default: sample_input.json)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).parent / "output" / "weather_report.json",
        help="Where to write the JSON report (default: output/weather_report.json)",
    )
    args = parser.parse_args()

    try:
        cities = load_cities(args.input)
        api = MockWeatherAPI()
        report = {"source": "MockWeatherAPI", "weather": [api.get_current_weather(city) for city in cities]}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as output_file:
            json.dump(report, output_file, indent=2)
            output_file.write("\n")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        parser.error(str(error))

    print(f"Wrote weather report to {args.output}")


if __name__ == "__main__":
    main()
