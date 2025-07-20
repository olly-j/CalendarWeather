from datetime import datetime
import requests
import pytz
from .config import OPENWEATHER_KEY
from .models import WeatherPoint

BASE_URL = 'https://api.openweathermap.org/data/2.5/onecall'

def fetch_weather(lat, lon, tz_str, units='metric'):
    if not OPENWEATHER_KEY:
        raise RuntimeError('Set OPENWEATHER_KEY in environment')
    params = {'lat': lat, 'lon': lon, 'exclude': 'minutely,hourly', 'units': units, 'appid': OPENWEATHER_KEY}
    res = requests.get(BASE_URL, params=params, timeout=10)
    res.raise_for_status()
    data = res.json()
    tz = pytz.timezone(tz_str)
    points = []
    for d in data.get('daily', [])[:10]:
        ts = datetime.fromtimestamp(d['dt'], tz)
        points.append(WeatherPoint(timestamp=ts, summary=f"{d['weather'][0]['main']} – {round(d['temp']['min'])}°/{round(d['temp']['max'])}°", detail=d))
    return points
