# Mock Weather API Demo

A small, runnable Python example that reads city names from a sample JSON file, calls a local mock weather API, and writes the results as JSON. It uses only Python's standard library; no API key or `.env` file is needed.

## Setup

1. Clone this public repository and change into its directory:
   ```bash
   git clone https://github.com/shanvijaygit/mock-weather-api-demo.git
   cd mock-weather-api-demo
   ```
2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
   ```
3. Install the listed requirements:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Run

Run the sample input through the mock API:

```bash
python weather_demo.py
```

The script reads `sample_input.json` and writes `output/weather_report.json`, creating the output directory if needed. To use different paths:

```bash
python weather_demo.py --input path/to/input.json --output path/to/report.json
```

Input files must contain a `cities` array of supported city names. The mock API supports San Francisco, Tokyo, and Reykjavik. Unsupported city names produce a clear error.

## Project files

- `weather_demo.py` — runnable script and local mock API implementation.
- `sample_input.json` — example city list.
- `output/weather_report.json` — example output; regenerated when the script runs.
- `requirements.txt` — dependency list (standard library only).

No API keys or secrets are used or committed.