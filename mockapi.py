"""4. Weather Info Mock API
 
Description: A mock API that returns dummy weather data for a city.
 
Features:
 
Input city name.
 
Return static/dummy weather info (temperature, humidity, etc.).
 
Bonus: Randomize dummy data for each request."""

from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
import random

app = FastAPI()

weather_conditions = ["Sunny", "Rainy", "Cloudy", "Stormy", "Snowy", "Partly Cloudy", "Foggy"]

@app.get("/weather")
def get_weather(city: str = Query(..., description="Name of the city")):
    
    temperature = f"{random.randint(-10, 45)}°C"
    humidity = f"{random.randint(30, 100)}%"
    condition = random.choice(weather_conditions)
    wind_speed = f"{random.randint(5, 30)} km/h"

    
    weather_data = {
        "city": city,
        "temperature": temperature,
        "humidity": humidity,
        "condition": condition,
        "wind_speed": wind_speed
    }

    return JSONResponse(content=weather_data)

