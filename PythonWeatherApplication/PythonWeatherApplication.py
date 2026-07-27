from flask import Flask, render_template, request
import os
import re
import requests

app = Flask(__name__)
api_key = os.environ.get('OPENWEATHER_API_KEY')

US_STATE_CODES = {
    'AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA',
    'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'ME', 'MD',
    'MA', 'MI', 'MN', 'MS', 'MO', 'MT', 'NE', 'NV', 'NH', 'NJ',
    'NM', 'NY', 'NC', 'ND', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC',
    'SD', 'TN', 'TX', 'UT', 'VT', 'VA', 'WA', 'WV', 'WI', 'WY',
    'DC',
}

CITY_NAME_PATTERN = re.compile(r"^[A-Za-z .'-]+$")
POSTAL_CODE_PATTERN = re.compile(r"^\d{5}$")


def validate_fields(city_name, state_code, postal_code):
    """Return an error message if any field is invalid, otherwise None."""
    if not postal_code:
        return "Postal code is required."
    if not POSTAL_CODE_PATTERN.match(postal_code):
        return "Postal code must be a valid 5-digit USA ZIP code."
    if city_name and not CITY_NAME_PATTERN.match(city_name):
        return "City name contains invalid characters."
    if state_code and state_code.upper() not in US_STATE_CODES:
        return "State must be a valid 2-letter USA state abbreviation."
    return None


@app.route('/', methods=['GET', 'POST'])
def index():
    weather = temp = feels_like = error = None
    city_name = state_code = postal_code = ''
    if request.method == 'POST':
        city_name = request.form.get('city_name', '').strip()
        state_code = request.form.get('state_code', '').strip()
        postal_code = request.form.get('postal_code', '').strip()

        error = validate_fields(city_name, state_code, postal_code)

        if not error and not api_key:
            error = "Server is missing an OpenWeatherMap API key. Set the OPENWEATHER_API_KEY environment variable."

        if not error:
            try:
                response = requests.get(
                    "https://api.openweathermap.org/data/2.5/weather",
                    params={'zip': f"{postal_code},US", 'units': 'imperial', 'APPID': api_key},
                    timeout=10)
                data = response.json()
            except requests.exceptions.RequestException:
                error = "Unable to reach the weather service. Please try again later."
            except ValueError:
                error = "Received an unexpected response from the weather service."
            else:
                if response.status_code == 401 or data.get('cod') in (401, '401'):
                    error = "Weather service rejected the API key. Check OPENWEATHER_API_KEY."
                elif response.status_code == 404 or data.get('cod') in (404, '404'):
                    error = "No location found for that postal code."
                elif response.status_code != 200 or data.get('cod') not in (200, '200'):
                    error = "Error fetching weather data."
                else:
                    weather = data['weather'][0]['main']
                    temp = data['main']['temp']
                    feels_like = data['main']['feels_like']

    return render_template('index.html', weather=weather, temp=temp, feels_like=feels_like,
                           city_name=city_name, state_code=state_code, postal_code=postal_code,
                           error=error)

if __name__ == '__main__':
    app.run(debug=True)