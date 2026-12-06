# Farm Field Monitor

A Python agriculture demo that reads field measurements, calls a **mock weather API**, and writes a field-monitoring report. Its weather data and thresholds are illustrative, not real forecasts or irrigation advice.

## Setup

Requires Python 3.8 or newer.

```bash
git clone https://github.com/shanvijaygit/testskill.git
cd testskill
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

The project uses only the Python standard library. No API key, network call, or `.env` file is needed.

## Run

```bash
python farm_monitor.py
```

The script reads `sample_input.json`, looks up each field's location through `MockWeatherAPI.get_forecast`, and writes `output/field_report.json`. The committed report is an example of the result. To use different files:

```bash
python farm_monitor.py --input path/to/fields.json --output path/to/report.json
```

Input must have a non-empty `fields` array. Each field needs a non-empty `name`, a `location` supported by the mock (`North Farm` or `South Farm`), and a numeric `soil_moisture_percent` from 0 to 100. The report includes the input measurements, mock rain forecast, and a simple monitoring flag: below 30% moisture is `low`, above 70% is `high`, and otherwise `normal`. Consult local agronomic guidance and real measurements before making field decisions.

## Check

```bash
python -m unittest discover -s tests
```

The tests exercise the input-to-mock-API-to-output flow and error handling. The sample input and generated sample output are committed.
