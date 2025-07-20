from datetime import datetime, timedelta, timezone
from astral import LocationInfo
from astral.sun import sun
from skyfield.api import load
from skyfield import almanac
import pytz

TS = load.timescale()
EPHEM = load('de421.bsp')

def iter_sun(loc, months: int):
    info = LocationInfo(latitude=loc.lat, longitude=loc.lon, timezone=loc.tz)
    start = datetime.now(tz=pytz.timezone(loc.tz)).date()
    end = start + timedelta(days=30 * months)
    current = start
    while current <= end:
        s = sun(info.observer, date=current)
        yield 'Sunrise', s['sunrise'].replace(second=0, microsecond=0)
        yield 'Sunset', s['sunset'].replace(second=0, microsecond=0)
        current += timedelta(days=1)

def iter_moon_phases(loc, months: int = 12):
    tz = pytz.timezone(loc.tz)
    t0 = TS.utc(datetime.now(tz=timezone.utc))
    t1 = TS.utc((datetime.now(tz=timezone.utc) + timedelta(days=365)))
    phase_times, phase_types = almanac.find_discrete(t0, t1, almanac.moon_phases(EPHEM))
    mapping = {0: 'New Moon', 1: 'First Quarter', 2: 'Full Moon', 3: 'Last Quarter'}
    for t, p in zip(phase_times, phase_types):
        dt = t.utc_datetime().replace(tzinfo=timezone.utc).astimezone(tz)
        yield mapping[int(p)], dt
