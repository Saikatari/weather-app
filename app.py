from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    temperature = None
    humidity = None
    wind_speed = None
    city = None


    if request.method == "POST":

        city = request.form["city"]

        # Geocoding API
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_data = requests.get(geo_url).json()

        if geo_data.get("results"):

            latitude = geo_data["results"][0]["latitude"]
            longitude = geo_data["results"][0]["longitude"]

            # Weather API
            weather_url = (
                f"https://api.open-meteo.com/v1/forecast?"
                f"latitude={latitude}&longitude={longitude}"
                f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
            )

            weather_data = requests.get(weather_url).json()

            temperature = weather_data["current"]["temperature_2m"]

            humidity = weather_data["current"]["relative_humidity_2m"]

            wind_speed = weather_data["current"]["wind_speed_10m"]

    return render_template(
        "index.html",
        temperature=temperature,
        humidity=humidity,
        wind_speed=wind_speed,
        city=city
    )

if __name__ == "__main__":
    app.run(debug=True)