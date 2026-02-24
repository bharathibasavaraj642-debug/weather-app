from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# 🔑 Paste your OpenWeather API key here
API_KEY = "c1a00bfed7cf2ef136611494bbede9f3"

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")

        if not city:
            error = "Please enter a city name."
            return render_template("index.html", weather=weather, error=error)

        try:
            # OpenWeather API URL
            weather_url = "https://api.openweathermap.org/data/2.5/weather"
            
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }

            response = requests.get(weather_url, params=params)
            data = response.json()

            print(data)  # 👈 For debugging (you can remove later)

            if data.get("cod") == 200:
                weather = {
                    "city": data["name"],
                    "temperature": data["main"]["temp"],
                    "description": data["weather"][0]["description"],
                    "humidity": data["main"]["humidity"],
                    "wind": data["wind"]["speed"]
                }
            else:
                error = data.get("message", "City not found.")

        except Exception as e:
            print("Error:", e)
            error = "Something went wrong. Please try again."

    return render_template("index.html", weather=weather, error=error)


if __name__ == "__main__":
    app.run(debug=True)