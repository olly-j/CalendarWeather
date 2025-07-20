import sqlite3
from .models import Location
from .config import DB_PATH

def _conn():
    return sqlite3.connect(DB_PATH)

def search_location(q: str, limit: int = 20):
    conn = _conn()
    if len(q) <= 4:
        sql = "SELECT geonameid, name, country, latitude, longitude, timezone FROM geonames WHERE name = ? LIMIT ?"
        rows = conn.execute(sql, (q.title(), limit)).fetchall()
    else:
        sql = "SELECT geonameid, name, country, latitude, longitude, timezone FROM geonames WHERE name LIKE ? LIMIT ?"
        rows = conn.execute(sql, (f"%{q.title()}%", limit)).fetchall()
    conn.close()
    return [Location(id=r[0], name=r[1], country=r[2], lat=r[3], lon=r[4], tz=r[5]) for r in rows]

def get_location_by_id(gid: int):
    conn = _conn()
    row = conn.execute(
        "SELECT geonameid, name, country, latitude, longitude, timezone FROM geonames WHERE geonameid = ?",
        (gid,)
    ).fetchone()
    conn.close()
    if not row:
        return None
    return Location(id=row[0], name=row[1], country=row[2], lat=row[3], lon=row[4], tz=row[5])
