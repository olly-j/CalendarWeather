from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse
from .search import search_location, get_location_by_id
from .calendar_build import sunrise_sunset_calendar, moon_calendar, weather_calendar

app = FastAPI()

@app.get('/search')
def search(q: str = Query(..., min_length=1, max_length=50)):
    return [loc.model_dump() for loc in search_location(q)]

@app.get('/calendar/sunrise_sunset.ics', response_class=PlainTextResponse)
def get_sun(loc_id: int, months: int = 3, fmt24: bool = True):
    loc = get_location_by_id(loc_id)
    if not loc:
        raise HTTPException(404, 'Location not found')
    return sunrise_sunset_calendar(loc, months, fmt24)

@app.get('/calendar/moon.ics', response_class=PlainTextResponse)
def get_moon(loc_id: int):
    loc = get_location_by_id(loc_id)
    if not loc:
        raise HTTPException(404, 'Location not found')
    return moon_calendar(loc)

@app.get('/calendar/weather.ics', response_class=PlainTextResponse)
def get_weather(loc_id: int, units: str = Query('metric', pattern='^(metric|imperial)$'), alerts: bool = True):
    loc = get_location_by_id(loc_id)
    if not loc:
        raise HTTPException(404, 'Location not found')
    return weather_calendar(loc, units, alerts)
