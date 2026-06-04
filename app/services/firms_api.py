"""
NASA FIRMS fire hotspot data fetcher.
Falls back to curated mock data if API key is absent or request fails.
"""

import os
import io
import csv
import random
import httpx
from datetime import date, timedelta

MAP_KEY = os.getenv("NASA_FIRMS_MAP_KEY", "")

# Bounding box: Brazil
BRAZIL_BBOX = "-73.98,-33.75,-28.85,5.27"

MOCK_FIRES = [
    {"lat": -3.10, "lon": -60.02, "brightness": 335.2, "confidence": 91, "date": "2026-05-30", "biome": "amazonia"},
    {"lat": -4.50, "lon": -55.80, "brightness": 312.7, "confidence": 85, "date": "2026-05-30", "biome": "amazonia"},
    {"lat": -6.20, "lon": -57.30, "brightness": 298.1, "confidence": 78, "date": "2026-05-29", "biome": "amazonia"},
    {"lat": -8.90, "lon": -63.50, "brightness": 345.6, "confidence": 95, "date": "2026-05-31", "biome": "amazonia"},
    {"lat": -10.50, "lon": -55.70, "brightness": 320.4, "confidence": 88, "date": "2026-05-31", "biome": "cerrado"},
    {"lat": -12.20, "lon": -52.30, "brightness": 287.3, "confidence": 72, "date": "2026-05-28", "biome": "cerrado"},
    {"lat": -14.80, "lon": -49.10, "brightness": 302.8, "confidence": 82, "date": "2026-05-30", "biome": "cerrado"},
    {"lat": -7.40, "lon": -37.80, "brightness": 278.5, "confidence": 68, "date": "2026-05-29", "biome": "caatinga"},
    {"lat": -9.60, "lon": -40.20, "brightness": 265.2, "confidence": 63, "date": "2026-05-31", "biome": "caatinga"},
    {"lat": -5.30, "lon": -44.70, "brightness": 293.7, "confidence": 75, "date": "2026-05-30", "biome": "cerrado"},
    {"lat": -2.90, "lon": -52.10, "brightness": 318.9, "confidence": 87, "date": "2026-05-31", "biome": "amazonia"},
    {"lat": -15.30, "lon": -59.80, "brightness": 308.4, "confidence": 84, "date": "2026-05-28", "biome": "amazonia"},
    {"lat": -16.70, "lon": -48.90, "brightness": 275.1, "confidence": 70, "date": "2026-05-29", "biome": "cerrado"},
    {"lat": -20.10, "lon": -56.30, "brightness": 285.6, "confidence": 73, "date": "2026-05-30", "biome": "cerrado"},
    {"lat": -1.50, "lon": -48.50, "brightness": 295.3, "confidence": 76, "date": "2026-05-31", "biome": "amazonia"},
    {"lat": -3.80, "lon": -65.20, "brightness": 342.1, "confidence": 93, "date": "2026-05-31", "biome": "amazonia"},
    {"lat": -11.20, "lon": -61.40, "brightness": 328.7, "confidence": 89, "date": "2026-05-30", "biome": "amazonia"},
    {"lat": -13.50, "lon": -46.80, "brightness": 270.4, "confidence": 66, "date": "2026-05-28", "biome": "cerrado"},
    {"lat": -22.90, "lon": -43.10, "brightness": 258.8, "confidence": 61, "date": "2026-05-27", "biome": "mata_atlantica"},
    {"lat": -25.40, "lon": -49.30, "brightness": 262.3, "confidence": 62, "date": "2026-05-29", "biome": "mata_atlantica"},
]


async def get_fire_hotspots(days: int = 7) -> list[dict]:
    """Return fire hotspot data. Uses NASA FIRMS if key available, else mock."""
    if MAP_KEY:
        try:
            return await _fetch_firms(days)
        except Exception:
            pass
    return _enrich_mock(days)


async def _fetch_firms(days: int) -> list[dict]:
    since = (date.today() - timedelta(days=days)).isoformat()
    url = (
        f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{MAP_KEY}"
        f"/VIIRS_SNPP_NRT/{BRAZIL_BBOX}/{days}"
    )
    async with httpx.AsyncClient(timeout=15) as client:
        resp = client.get(url)
        resp.raise_for_status()
    reader = csv.DictReader(io.StringIO(resp.text))
    results = []
    for row in reader:
        try:
            results.append({
                "lat": float(row["latitude"]),
                "lon": float(row["longitude"]),
                "brightness": float(row.get("bright_ti4", row.get("brightness", 300))),
                "confidence": int(row.get("confidence", 70)),
                "date": row.get("acq_date", since),
                "biome": "amazonia",
            })
        except (KeyError, ValueError):
            continue
    return results


def _enrich_mock(days: int) -> list[dict]:
    random.seed(42)
    result = list(MOCK_FIRES)
    for _ in range(days * 2):
        base = random.choice(MOCK_FIRES)
        result.append({
            "lat": base["lat"] + random.uniform(-1.5, 1.5),
            "lon": base["lon"] + random.uniform(-1.5, 1.5),
            "brightness": round(random.uniform(260, 360), 1),
            "confidence": random.randint(60, 95),
            "date": (date.today() - timedelta(days=random.randint(0, days))).isoformat(),
            "biome": base["biome"],
        })
    return result
