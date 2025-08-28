from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)
api_key = '[your_api_key]'

@app.route('/', methods=['GET', 'POST'])
def index():
    weather = temp = feels_like = error = None
    city_name = state_code = country_code = ''
    if request.method == 'POST':
        city_name = request.form['city_name']
        state_code = request.form['state_code']
        country_code = request.form['country_code']
        response = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city_name},{state_code},{country_code}&units=imperial&APPID={api_key}")
        data = response.json()
        if data.get('cod') == '404':
            error = "Location not found"
        elif data.get('cod') != 200:
            error = "Error fetching weather data"
        elif not city_name or not state_code or not country_code:
            error = "Please enter the required fields."
        else:
            weather = data['weather'][0]['main']
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
    return render_template('index.html', weather=weather, temp=temp, feels_like=feels_like,
                           city_name=city_name, state_code=state_code, error=error)

if __name__ == '__main__':
    app.run(debug=True)