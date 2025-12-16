import requests

# Open-Meteo APIs (Free, No Key)
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# External WMO Codes JSON
WMO_CODES_URL = "https://gist.githubusercontent.com/stellasphere/9490c195ed2b53c707087c8c2db4ec0c/raw/76b0cb0ef0bfd8a2ec988aa54e30ecd1b483495d/descriptions.json"
_WMO_CODES_CACHE = None

def get_wmo_description(code: int, is_day: int = 1):
    """
    Fetch and return the weather description for a given code.
    Uses cached JSON if available, otherwise fetches from URL.
    """
    global _WMO_CODES_CACHE
    
    # Fetch if not cached
    if _WMO_CODES_CACHE is None:
        try:
            response = requests.get(WMO_CODES_URL)
            if response.status_code == 200:
                _WMO_CODES_CACHE = response.json()
            else:
                print(f"Failed to fetch WMO codes: {response.status_code}")
                _WMO_CODES_CACHE = {} 
        except Exception as e:
            print(f"Error fetching WMO codes: {e}")
            _WMO_CODES_CACHE = {}

    # Retrieve description
    code_str = str(code)
    if code_str in _WMO_CODES_CACHE:
        time_key = "day" if is_day else "night"
        return _WMO_CODES_CACHE[code_str][time_key]["description"]
    
    return "Unknown"

def get_lat_lon(city: str):
    """Get coordinates using Open-Meteo Geocoding API."""
    try:
        response = requests.get(GEOCODING_URL, params={"name": city, "count": 1, "language": "en", "format": "json"})
        data = response.json()
        
        if "results" in data and data["results"]:
            return data["results"][0]["latitude"], data["results"][0]["longitude"], data["results"][0]["name"]
        return None, None, None
    except Exception as e:
        print(f"Geocoding Error: {e}")
        return None, None, None

def get_current_weather(city: str):
    lat, lon, city_name = get_lat_lon(city)
    if not lat:
        return {"error": f"City '{city}' not found"}
        
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,is_day,weather_code,wind_speed_10m",
        "timezone": "auto"
    }
    
    try:
        response = requests.get(WEATHER_URL, params=params)
        if response.status_code != 200:
            return {"error": "Open-Meteo API Error"}
            
        data = response.json()
        current = data["current"]
        w_code = current["weather_code"]
        
        return {
            "city": city_name,
            "temperature": current["temperature_2m"],
            "condition": get_wmo_description(w_code, current["is_day"]),
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "is_day": current["is_day"],
            "weather_code": w_code
        }
    except Exception as e:
        return {"error": f"Failed to fetch weather: {str(e)}"}

def get_forecast(city: str, days: int = 5):
    lat, lon, city_name = get_lat_lon(city)
    if not lat:
        return {"error": f"City '{city}' not found"}
    
    # Cap days at 7 (Open-Meteo free limit is usually 7-14 depending on params, keep simple)
    if days > 7: days = 7
    
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
        "forecast_days": days
    }
    
    try:
        response = requests.get(WEATHER_URL, params=params)
        data = response.json()
        daily = data["daily"]
        
        forecast_list = []
        for i in range(len(daily["time"])):
            w_code = daily["weather_code"][i]
            forecast_list.append({
                "date": daily["time"][i],
                "max_temp": daily["temperature_2m_max"][i],
                "min_temp": daily["temperature_2m_min"][i],
                "condition": get_wmo_description(w_code, is_day=1), # Default to day for forecast
                "precipitation": daily["precipitation_sum"][i]
            })
            
        return {"city": city_name, "forecast": forecast_list}
    except Exception as e:
        return {"error": f"Failed to fetch forecast: {str(e)}"}

def check_alerts(city: str):
    """
    Generate alerts based on Open-Meteo Forecast.
    Rain: Weather code >= 50 or precipitation > 5mm
    Heat: Max Temp > 35°C
    """
    lat, lon, city_name = get_lat_lon(city)
    if not lat:
        return {"error": f"City '{city}' not found"}
        
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "weather_code,temperature_2m_max,precipitation_sum",
        "timezone": "auto",
        "forecast_days": 3 # Check next 3 days
    }
    
    try:
        response = requests.get(WEATHER_URL, params=params)
        data = response.json()
        daily = data["daily"]
        
        alerts = []
        rain_detected = False
        heat_detected = False
        
        for i in range(len(daily["time"])):
            w_code = daily["weather_code"][i]
            max_temp = daily["temperature_2m_max"][i]
            precip = daily["precipitation_sum"][i]
            
            # Check Rain (Code >= 50 implies rain/snow/drizzle/storm)
            if w_code >= 50 or precip > 5.0:
                rain_detected = True
            
            # Check Heat
            if max_temp > 35.0:
                heat_detected = True
                
        if rain_detected:
            alerts.append("🌧️ Rain Alert: Rain, snow, or storm expected in the next 3 days.")
            
        if heat_detected:
            alerts.append("🔥 Heat Alert: High temperatures (>35°C) expected.")
            
        if not alerts:
            alerts.append("✅ No severe weather alerts based on forecast.")
            
        return {"city": city_name, "alerts": alerts}
        
    except Exception as e:
        return {"error": f"Failed to fetch alerts: {str(e)}"}
