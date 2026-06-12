# Weather API Integration
This project is a backend REST API built with **Python and Flask** that integrates with the OpenWeatherMap third-party API. It securely manages API keys, fetches live weather data asynchronously, reformats it, and serves it to clients — demonstrating real-world API integration skills.
---

## Table of Contents
- [Introduction](#introduction)
- [Features and Objectives](#features-and-objectives)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [API Endpoints](#api-endpoints)
- [Results](#results)
---

## Introduction
Third-party API integration is a core backend skill. This project aims to:
1. Securely store and manage external API keys using environment variables.
2. Fetch live weather data asynchronously from OpenWeatherMap.
3. Reformat and serve the data to users through clean, structured endpoints.
4. Handle real-world API errors gracefully (invalid key, city not found, rate limits).
---

## Features and Objectives
- **Secure API Key Management**:
  - API key stored in a `.env` file using `python-dotenv`.
  - `.env` excluded from version control via `.gitignore`.

- **Asynchronous Data Fetching**:
  - Uses `httpx` with `async/await` for non-blocking HTTP requests.
  - Multi-city endpoint fetches all cities concurrently using `asyncio.gather()`.

- **Data Reformatting**:
  - Raw OpenWeatherMap response transformed into a clean, user-friendly JSON format.
  - Exposes only relevant fields: temperature, humidity, wind, condition, sunrise/sunset.

- **Error Handling**:
  - Handles 401 (invalid key), 404 (city not found), 429 (rate limit exceeded), and 500 (server error).
  - Partial failures in multi-city requests are handled gracefully without crashing the response.
---

## Technologies Used
- **Language**: Python 3.10+
- **Libraries**:
  - Web Framework: Flask
  - Async HTTP Client: httpx
  - Environment Variables: python-dotenv
- **External API**: [OpenWeatherMap API](https://openweathermap.org/api)
- **Environment**: VS Code / Any terminal
---

## Project Structure
weather-api-project/
├── server.py           # Main Flask server with all route logic
├── .env                # Your secrets — NOT committed to Git
├── .env.example        # Safe template to share with others
├── .gitignore          # Excludes .env and node_modules
├── requirements.txt    # Python dependencies
└── README.md           # This file
---

## Installation

### 1. Clone the repository
git clone https://github.com/your-username/weather-api-project.git
cd weather-api-project

### 2. Install dependencies
pip install -r requirements.txt

### 3. Set up your API key

Get a free API key at: https://openweathermap.org/api *(activates in ~10 minutes after sign-up)*
cp .env.example .env
Open `.env` and replace the placeholder with your actual key:
WEATHER_API_KEY=your_actual_api_key_here

### 4. Run the server
python server.py
Server starts at: `http://localhost:3000`
---

## API Endpoints
### `GET /`
Health check — confirms the server is running and lists available endpoints.
---

### `GET /weather?city=<CityName>`
Fetches formatted weather data for a single city.

**Example Request:**
GET http://localhost:3000/weather?city=Jaipur

**Example Response:**
json
{
  "success": true,
  "data": {
    "city": "Jaipur",
    "country": "IN",
    "temperature": {
      "current": 38.5,
      "feels_like": 36.2,
      "min": 35.0,
      "max": 41.0,
      "unit": "°C"
    },
    "humidity": "18%",
    "wind": { "speed": "5.1 m/s", "direction": "290°" },
    "condition": {
      "main": "Clear",
      "description": "clear sky",
      "icon": "https://openweathermap.org/img/wn/01d@2x.png"
    },
    "visibility": "10.0 km",
    "sunrise": "05:27:00 AM",
    "sunset": "07:18:00 PM",
    "fetched_at": "2026-06-12T10:00:00.000Z"
  }
}
---

### `GET /weather/multi?cities=City1,City2,City3`
Fetches weather for up to **5 cities concurrently**.

**Example Request:**
GET http://localhost:3000/weather/multi?cities=Jaipur,Mumbai,Delhi
**Example Response:**
json
{
  "success": true,
  "count": 3,
  "results": [
    { "city": "Jaipur", "success": true, "data": { "..." : "..." } },
    { "city": "Mumbai", "success": true, "data": { "..." : "..." } },
    { "city": "Delhi",  "success": true, "data": { "..." : "..." } }
  ]
}
---

## Results
- Successfully fetches and serves live weather data from OpenWeatherMap.
- Multi-city endpoint fetches all cities in a single concurrent request.
- API key is never exposed in code or version history.
- All common API failure modes are handled with descriptive error messages.
