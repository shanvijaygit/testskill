#!/usr/bin/env python3
"""Generate a field monitoring report using a mock weather API."""

import argparse
import json
import math
from pathlib import Path


class MockWeatherAPI:
    """Return fictional next-day rainfall forecasts without network access."""

    _forecasts = {
        "North Farm": {"rainfall_mm_next_24h": 2},
        "South Farm": {"rainfall_mm_next_24h": 12},
    }

    def get_forecast(self, location):
        try:
            return self._forecasts[location].copy()
        except KeyError as error:
            raise ValueError(f"No mock forecast for location: {location}") from error


def load_fields(path):
    with path.open(encoding="utf-8") as file:
        data = json.load(file)
    fields = data.get("fields") if isinstance(data, dict) else None
    if not isinstance(fields, list) or not fields:
        raise ValueError('Input must contain a non-empty "fields" array.')
    for field in fields:
        if not isinstance(field, dict):
            raise ValueError("Each field must be an object.")
        for key in ("name", "location"):
            if not isinstance(field.get(key), str) or not field[key].strip():
                raise ValueError(f'Each field must have a non-empty "{key}".')
        moisture = field.get("soil_moisture_percent")
        if (
            isinstance(moisture, bool)
            or not isinstance(moisture, (int, float))
            or not math.isfinite(moisture)
            or not 0 <= moisture <= 100
        ):
            raise ValueError("Soil moisture must be a number between 0 and 100.")
    return fields


def build_report(fields, api):
    results = []
    for field in fields:
        moisture = field["soil_moisture_percent"]
        flag = "low" if moisture < 30 else "high" if moisture > 70 else "normal"
        results.append({
            "name": field["name"].strip(),
            "location": field["location"].strip(),
            "soil_moisture_percent": moisture,
            "forecast": api.get_forecast(field["location"].strip()),
            "moisture_flag": flag,
        })
    return {"forecast_source": "MockWeatherAPI (fictional data)", "fields": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, default=Path(__file__).with_name("sample_input.json"),
        help="Input JSON file (default: sample_input.json)",
    )
    parser.add_argument(
        "--output", type=Path, default=Path(__file__).parent / "output" / "field_report.json",
        help="Output JSON file (default: output/field_report.json)",
    )
    args = parser.parse_args()
    try:
        report = build_report(load_fields(args.input), MockWeatherAPI())
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=2, allow_nan=False)
            file.write("\n")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Wrote field report to {args.output}")


if __name__ == "__main__":
    main()
