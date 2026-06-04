from fastapi import APIRouter, Query
from app.services.firms_api import get_fire_hotspots

router = APIRouter()


@router.get("/hotspots")
async def fire_hotspots(days: int = Query(default=7, ge=1, le=30)):
    """Return fire hotspot data for Brazil over the last N days."""
    data = await get_fire_hotspots(days)
    high   = [f for f in data if f["confidence"] >= 85]
    medium = [f for f in data if 70 <= f["confidence"] < 85]
    low    = [f for f in data if f["confidence"] < 70]
    return {
        "total": len(data),
        "high_confidence": len(high),
        "medium_confidence": len(medium),
        "low_confidence": len(low),
        "hotspots": data,
    }


@router.get("/summary")
async def fire_summary():
    """Return aggregated fire statistics by biome."""
    data = await get_fire_hotspots(30)
    biomes: dict[str, int] = {}
    for f in data:
        biomes[f["biome"]] = biomes.get(f["biome"], 0) + 1
    return {
        "total_30_days": len(data),
        "by_biome": biomes,
        "avg_brightness": round(sum(f["brightness"] for f in data) / len(data), 1) if data else 0,
    }
