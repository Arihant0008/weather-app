# Weather Detection Project 🌤️

A FastAPI-based weather detection application with forecasting, alerts, and favorite cities management.

## Features ✨

1. **🌡️ Current Weather** - Get real-time weather for any city
2. **📅 Weather Forecast** - Get 5-7 day weather forecast
3. **⭐ Favorite Cities** - Save and manage your favorite cities
4. **🚨 Weather Alerts** - Rain and heat alerts based on API data

## Tech Stack 🛠️

- **Backend**: FastAPI, Uvicorn
- **Database**: SQLite
- **Weather API**: Open-Meteo (Free, No Key Required)
- **Frontend**: HTML, CSS, JavaScript

## Project Structure 📁

```
weather-app/
├── main.py              # FastAPI server & endpoints
├── weather_service.py   # Weather API integration logic
├── database.py          # SQLite database management
├── static/              # Frontend files
│   ├── index.html       # Web UI
│   ├── app.js           # Frontend logic
│   └── style.css        # Styling
├── test_api.py          # API testing script
└── weather.db           # SQLite database (auto-generated)
```

## Installation 🚀

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Arihant0008/weather-app.git
   cd weather-app
   ```

2. **Create virtual environment (optional)**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn requests
   ```

## Running the Application 🎯

### Start the Server
```bash
uvicorn main:app --reload
```

The server will be available at: `http://127.0.0.1:8000`

### Access the App
- **Web UI**: `http://127.0.0.1:8000/`
- **API Documentation**: `http://127.0.0.1:8000/docs` (Swagger UI)
- **Alternative Docs**: `http://127.0.0.1:8000/redoc`

## API Endpoints 📡

### Weather Endpoints
- `GET /weather/{city}` - Get current weather for a city
- `GET /forecast/{city}?days=5` - Get weather forecast
- `GET /alerts/{city}` - Check rain/heat alerts

### Favorites Endpoints
- `GET /favorites` - List all favorite cities
- `POST /favorites` - Add a city to favorites
- `DELETE /favorites/{city}` - Remove a city from favorites

## Example Usage 💡

### Get Weather for London
```bash
curl http://127.0.0.1:8000/weather/London
```

### Get 5-Day Forecast
```bash
curl http://127.0.0.1:8000/forecast/Paris?days=5
```

### Check Alerts
```bash
curl http://127.0.0.1:8000/alerts/Tokyo
```

### Add to Favorites
```bash
curl -X POST http://127.0.0.1:8000/favorites \
  -H "Content-Type: application/json" \
  -d '{"city": "New York"}'
```

## Testing 🧪

Run the test suite:
```bash
python test_api.py
```

## API Source 🌐

- **Geocoding**: [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)
- **Weather Data**: [Open-Meteo Weather API](https://open-meteo.com/en/docs)
- **WMO Codes**: [Weather Description Codes](https://github.com/stellasphere/weather-code-descriptions)

No API key required - Free and open-source!

## License 📄

MIT License - Feel free to use this project for personal or commercial purposes.

## Author 👨‍💻

Created as a Weather Detection Project submission.

## Support 💬

For issues or questions, open an issue on GitHub.

---

**Happy Weather Tracking! 🌦️**
