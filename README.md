# PythonWeatherApplication

A small Flask web app that looks up current weather conditions for a USA location by ZIP code, using the [OpenWeatherMap](https://openweathermap.org/api) API.

## Features

- Look up current weather (condition, temperature, feels-like) by 5-digit USA ZIP code
- Optional City / State fields for display purposes
- Server-side validation on all fields (ZIP format, state abbreviation, city characters)
- Friendly error messages for invalid input, unreachable API, invalid API key, and unknown ZIP codes

## Requirements

- Python 3.9+
- A free [OpenWeatherMap API key](https://openweathermap.org/appid)

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Set your OpenWeatherMap API key as an environment variable:

   PowerShell:

   ```powershell
   $env:OPENWEATHER_API_KEY = "your-api-key-here"
   ```

   macOS/Linux:

   ```bash
   export OPENWEATHER_API_KEY="your-api-key-here"
   ```

   > Note: newly created OpenWeatherMap keys can take up to a couple of hours to activate.

3. Run the app:

   ```bash
   python PythonWeatherApplication/PythonWeatherApplication.py
   ```

4. Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Usage

Enter a 5-digit USA ZIP code (required) and optionally a City and 2-letter State abbreviation, then submit to see the current weather.

## Project structure

```
PythonWeatherApplication/
├── PythonWeatherApplication.py   # Flask app: routing, validation, API call
└── templates/
    └── index.html                # Form and results page
requirements.txt                  # Python dependencies
```
