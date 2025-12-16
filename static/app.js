const API_BASE = "http://127.0.0.1:8000";

async function getWeather(cityOverride = null) {
    const city = cityOverride || document.getElementById('cityInput').value;
    if (!city) return alert("Please enter a city name");

    try {
        // Fetch Current Weather
        const weatherRes = await fetch(`${API_BASE}/weather/${city}`);
        const weatherData = await weatherRes.json();

        if (weatherData.error) {
            alert(weatherData.error);
            return;
        }

        // Fetch Forecast
        const forecastRes = await fetch(`${API_BASE}/forecast/${city}`);
        const forecastData = await forecastRes.json();

        // Fetch Alerts
        const alertsRes = await fetch(`${API_BASE}/alerts/${city}`);
        const alertsData = await alertsRes.json();

        updateUI(weatherData, forecastData, alertsData);
        loadFavorites(); // Refresh favs
    } catch (e) {
        console.error("Error fetching data:", e);
        alert("Failed to fetch weather data. Is the server running?");
    }
}

function updateUI(current, forecast, alerts) {
    // Show sections
    document.getElementById('weatherDisplay').style.display = 'block';
    document.getElementById('forecastDisplay').style.display = 'block';

    // Current Weather
    document.getElementById('cityName').textContent = current.city;
    document.getElementById('temperature').textContent = `${current.temperature}°C`;
    document.getElementById('condition').textContent = current.condition;
    document.getElementById('humidity').textContent = `${current.humidity}%`;
    document.getElementById('windSpeed').textContent = `${current.wind_speed} km/h`;

    // Alerts
    const alertsDiv = document.getElementById('alerts');
    alertsDiv.innerHTML = '<ul>' + alerts.alerts.map(a => {
        const isSafe = a.includes("No severe weather");
        return `<li class="alert-item ${isSafe ? 'safe' : ''}">${a}</li>`;
    }).join('') + '</ul>';

    // Forecast
    const forecastDiv = document.getElementById('forecastScroll');
    forecastDiv.innerHTML = forecast.forecast.map(day => {
        const date = new Date(day.date).toLocaleDateString(undefined, { weekday: 'short' });
        return `
            <div class="forecast-card">
                <div>${date}</div>
                <div style="font-weight:bold; font-size:1.2rem; margin:0.5rem 0;">${day.max_temp}°</div>
                <div style="font-size:0.8rem">${day.condition}</div>
                <div style="font-size:0.7rem; opacity:0.8">${day.min_temp}°</div>
            </div>
        `;
    }).join('');
}

async function addFavorite() {
    const city = document.getElementById('cityInput').value;
    if (!city) return;

    await fetch(`${API_BASE}/favorites`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ city })
    });
    loadFavorites();
}

async function removeFavorite(city) {
    await fetch(`${API_BASE}/favorites/${city}`, { method: 'DELETE' });
    loadFavorites();
}

async function loadFavorites() {
    try {
        const res = await fetch(`${API_BASE}/favorites`);
        const data = await res.json();

        const favList = document.getElementById('favoritesList');
        const favSection = document.getElementById('favoritesSection');

        if (data.favorites.length > 0) {
            favSection.style.display = 'block';
            favList.innerHTML = data.favorites.map(city => `
                <div class="fav-chip" onclick="getWeather('${city}')">
                    ${city}
                    <span class="delete-fav" onclick="event.stopPropagation(); removeFavorite('${city}')">&times;</span>
                </div>
            `).join('');
        } else {
            favSection.style.display = 'none';
        }
    } catch (e) {
        console.error("Error loading favorites:", e);
    }
}

// Initial load
loadFavorites();
