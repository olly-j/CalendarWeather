from datetime import datetime
from pydantic import BaseModel, Field

class Location(BaseModel):
    id: int
    name: str
    country: str
    lat: float
    lon: float
    tz: str

class WeatherPoint(BaseModel):
    timestamp: datetime
    summary: str
    detail: dict
