import os
from dotenv import load_dotenv

load_dotenv()

OPENWEATHER_KEY = os.getenv("OPENWEATHER_KEY")
DB_PATH = os.getenv("GEONAMES_DB", "./data/geonames.sqlite")
