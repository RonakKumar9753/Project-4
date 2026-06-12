import os
import asyncio
import httpx
from flask import Flask, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("WEATHER_API_KEY")


async def get_weather(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)

        response.raise_for_status()

        data = response.json()

        transformed_data = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "weather": data["weather"][0]["description"],
            "wind_speed": data["wind"]["speed"]
        }

        return transformed_data

    except httpx.HTTPStatusError:
        return {"error": "City not found or API issue"}

    except httpx.RequestError:
        return {"error": "Network error"}

    except Exception as e:
        return {"error": str(e)}


@app.route("/")
def home():
    return jsonify({
        "message": "Weather API Backend Project"
    })


@app.route("/weather/<city>")
def weather(city):
    result = asyncio.run(get_weather(city))
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)