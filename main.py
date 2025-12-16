from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from contextlib import asynccontextmanager
import database
import weather_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize DB on startup
    database.init_db()
    yield

app = FastAPI(title="Weather API", description="API for weather detection, forecasting, and alerts.", version="1.0.0", lifespan=lifespan)

# Models
class FavoriteCity(BaseModel):
    city: str

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", tags=["General"])
async def read_root():
    return FileResponse('static/index.html')

@app.get("/weather/{city}", tags=["Weather"])
def get_current_weather(city: str):
    """Fetch current weather for a specific city."""
    data = weather_service.get_current_weather(city)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data

@app.get("/forecast/{city}", tags=["Weather"])
def get_forecast(city: str, days: int = 5):
    """Fetch weather forecast for the next few days (default 5)."""
    data = weather_service.get_forecast(city, days)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data

@app.get("/favorites", tags=["Favorites"])
def list_favorites():
    """Retrieve list of favorite cities."""
    return {"favorites": database.get_favorites()}

@app.post("/favorites", tags=["Favorites"])
def add_favorite(favorite: FavoriteCity):
    """Add a city to favorites."""
    success = database.add_favorite(favorite.city)
    if not success:
        raise HTTPException(status_code=400, detail="City already exists in favorites or error occurred.")
    return {"message": f"City '{favorite.city}' added to favorites."}

@app.delete("/favorites/{city}", tags=["Favorites"])
def remove_favorite(city: str):
    """Remove a city from favorites."""
    success = database.remove_favorite(city)
    if not success:
        raise HTTPException(status_code=404, detail="City not found in favorites.")
    return {"message": f"City '{city}' removed from favorites."}

@app.get("/alerts/{city}", tags=["Alerts"])
def check_alerts(city: str):
    """Check for rain or heat alerts based on forecast."""
    data = weather_service.check_alerts(city)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data
