from fastapi import APIRouter

router = APIRouter()

# Historical INPE PRODES data (km²/year) — Amazon Legal
PRODES_AMAZON = [
    {"year": 2015, "area_km2": 6207},
    {"year": 2016, "area_km2": 7893},
    {"year": 2017, "area_km2": 6947},
    {"year": 2018, "area_km2": 7536},
    {"year": 2019, "area_km2": 10129},
    {"year": 2020, "area_km2": 11088},
    {"year": 2021, "area_km2": 13235},
    {"year": 2022, "area_km2": 11568},
    {"year": 2023, "area_km2": 9001},
    {"year": 2024, "area_km2": 6288},
]

# Deforestation alerts per state (DETER - last 12 months estimate, km²)
STATE_ALERTS = [
    {"state": "Pará",          "uf": "PA", "area_km2": 2154, "lat": -3.42, "lon": -52.65},
    {"state": "Amazonas",      "uf": "AM", "area_km2": 1876, "lat": -3.47, "lon": -65.10},
    {"state": "Mato Grosso",   "uf": "MT", "area_km2": 1243, "lat": -12.64, "lon": -55.42},
    {"state": "Rondônia",      "uf": "RO", "area_km2": 987,  "lat": -10.83, "lon": -63.34},
    {"state": "Acre",          "uf": "AC", "area_km2": 425,  "lat": -9.02,  "lon": -70.81},
    {"state": "Maranhão",      "uf": "MA", "area_km2": 312,  "lat": -4.96,  "lon": -45.27},
    {"state": "Tocantins",     "uf": "TO", "area_km2": 287,  "lat": -10.18, "lon": -48.33},
    {"state": "Roraima",       "uf": "RR", "area_km2": 245,  "lat": 1.99,   "lon": -61.33},
    {"state": "Amapá",         "uf": "AP", "area_km2": 87,   "lat": 1.41,   "lon": -51.77},
    {"state": "Mato Grosso Sul","uf":"MS", "area_km2": 198,  "lat": -20.51, "lon": -54.54},
]

# Hotspot polygons for map visualization (simplified boundaries in degrees)
DEFORESTATION_POLYGONS = [
    {
        "id": 1,
        "name": "Arco do Desmatamento - PA",
        "area_km2": 1205,
        "severity": "critical",
        "coordinates": [
            [-49.5, -4.2], [-48.0, -4.2], [-48.0, -5.8], [-49.5, -5.8], [-49.5, -4.2]
        ],
    },
    {
        "id": 2,
        "name": "Terra do Meio - PA",
        "area_km2": 687,
        "severity": "high",
        "coordinates": [
            [-52.5, -5.0], [-51.0, -5.0], [-51.0, -6.5], [-52.5, -6.5], [-52.5, -5.0]
        ],
    },
    {
        "id": 3,
        "name": "Sul do Amazonas",
        "area_km2": 534,
        "severity": "high",
        "coordinates": [
            [-63.0, -7.5], [-61.5, -7.5], [-61.5, -9.0], [-63.0, -9.0], [-63.0, -7.5]
        ],
    },
    {
        "id": 4,
        "name": "Nordeste de Mato Grosso",
        "area_km2": 412,
        "severity": "medium",
        "coordinates": [
            [-53.5, -10.5], [-52.0, -10.5], [-52.0, -12.0], [-53.5, -12.0], [-53.5, -10.5]
        ],
    },
    {
        "id": 5,
        "name": "Porto Velho - RO",
        "area_km2": 298,
        "severity": "medium",
        "coordinates": [
            [-64.0, -9.0], [-62.5, -9.0], [-62.5, -10.5], [-64.0, -10.5], [-64.0, -9.0]
        ],
    },
]


@router.get("/history")
def deforestation_history():
    """Return annual PRODES Amazon deforestation data."""
    return {
        "source": "INPE PRODES",
        "region": "Amazônia Legal",
        "unit": "km²",
        "data": PRODES_AMAZON,
        "total_2015_2024_km2": sum(r["area_km2"] for r in PRODES_AMAZON),
    }


@router.get("/alerts")
def deforestation_alerts():
    """Return deforestation alerts by state (last 12 months)."""
    total = sum(s["area_km2"] for s in STATE_ALERTS)
    return {
        "period": "últimos 12 meses",
        "total_km2": total,
        "total_ha": total * 100,
        "states": STATE_ALERTS,
    }


@router.get("/polygons")
def deforestation_polygons():
    """Return deforestation hotspot polygons for map rendering."""
    return {"polygons": DEFORESTATION_POLYGONS}
