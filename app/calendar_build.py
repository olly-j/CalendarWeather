from datetime import datetime
from ics import Calendar, Event
from pytz import timezone
from .models import WeatherPoint
from .astro import iter_sun, iter_moon_phases
from .weather import fetch_weather

MOON_EMOJIS = {'New Moon': '🌑', 'First Quarter': '🌓', 'Full Moon': '🌕', 'Last Quarter': '🌗'}

def _event(prefix, name, start, desc=''):
    e = Event()
    e.name = name
    e.begin = start
    e.uid = f"{prefix}-{int(start.timestamp())}"
    e.description = desc
    return e

def sunrise_sunset_calendar(loc, months, fmt24):
    cal = Calendar()
    for typ, dt in iter_sun(loc, months):
        time_str = dt.strftime('%H:%M' if fmt24 else '%I:%M %p')
        emoji = '🌅' if typ == 'Sunrise' else '🌇'
        name = f"{emoji} {time_str}"
        desc = f"{typ} in {loc.name}\nTime: {time_str}"
        cal.events.add(_event('sun', name, dt, desc))
    cal.extra.append(('X-WR-TIMEZONE', loc.tz))
    return cal.serialize()

def moon_calendar(loc):
    cal = Calendar()
    for typ, dt in iter_moon_phases(loc):
        emoji = MOON_EMOJIS.get(typ, '🌙')
        time_str = dt.strftime('%d %b %Y %H:%M')
        name = f"{emoji} {typ}"
        desc = f"{typ} in {loc.name}\nTime: {time_str}"
        cal.events.add(_event('moon', name, dt, desc))
    cal.extra.append(('X-WR-TIMEZONE', loc.tz))
    return cal.serialize()

def weather_calendar(loc, units, include_alerts):
    cal = Calendar()
    points = fetch_weather(loc.lat, loc.lon, loc.tz, units)
    for p in points:
        cond = p.detail['weather'][0]['main'].lower()
        if 'cloud' in cond: emoji = '☁'
        elif 'rain' in cond: emoji = '🌧'
        elif 'storm' in cond: emoji = '⛈'
        elif 'snow' in cond: emoji = '❄'
        elif 'clear' in cond: emoji = '☀'
        else: emoji = '🌡'
        temp_min = round(p.detail['temp']['min'])
        temp_max = round(p.detail['temp']['max'])
        name = f"{emoji} {temp_min}°/{temp_max}°"
        desc = (
            f"{emoji} {p.detail['weather'][0]['description'].title()}\n"
            f"🌡 Temp (Min/Max): {temp_min}°/{temp_max}°\n"
            f"🌧 Rain: {p.detail.get('rain', 0)} mm\n"
            f"💨 Wind: {p.detail.get('wind_speed', 0)} m/s\n"
            f"💧 Humidity: {p.detail.get('humidity', 0)}%\n"
        )
        cal.events.add(_event('wx', name, p.timestamp, desc))
    cal.extra.append(('X-WR-TIMEZONE', loc.tz))
    return cal.serialize()
