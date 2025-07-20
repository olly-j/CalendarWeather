# isitdaytime-open

Self-serve service to provide iCal calendar feeds for Sunrise/Sunset, Moon Phases, and Weather.

## Setup

1. Clone the repo and navigate into it.
2. Copy `.env.example` to `.env` and set `OPENWEATHER_KEY`.
3. (Optional) Populate `data/geonames.sqlite`:
   ```bash
   pip install sqlite-utils
   python scripts/import_geonames.py /path/to/allCountries.txt
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run with Docker:
   ```bash
   docker build -t isitdaytime-open .
   docker run -p 8000:8000 --env-file .env isitdaytime-open
   ```
6. Or run locally:
   ```bash
   uvicorn app.main:app --reload
   ```

## Usage

- **Search** locations:
  ```
  GET /search?q=<name>
  ```
- **Sunrise/Sunset** calendar:
  ```
  GET /calendar/sunrise_sunset.ics?loc_id=<id>&months=3&fmt24=true
  ```
- **Moon phases**:
  ```
  GET /calendar/moon.ics?loc_id=<id>
  ```
- **Weather**:
  ```
  GET /calendar/weather.ics?loc_id=<id>&units=metric&alerts=true
  ```

## License

MIT License
