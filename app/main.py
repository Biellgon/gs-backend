from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import fires, deforestation, carbon

app = FastAPI(
    title="GreenSky API",
    description="Plataforma de Monitoramento Ambiental — Desmatamento & Carbono",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(fires.router,         prefix="/api/fires",         tags=["Queimadas"])
app.include_router(deforestation.router, prefix="/api/deforestation", tags=["Desmatamento"])
app.include_router(carbon.router,        prefix="/api/carbon",        tags=["Carbono"])


@app.get("/api/dashboard")
async def dashboard():
    """Quick summary for the main dashboard cards."""
    fires_data   = await fires.fire_hotspots(days=7)
    alerts_data  = deforestation.deforestation_alerts()
    carbon_data  = carbon.annual_emissions()
    latest_year  = carbon_data["data"][-1]
    return {
        "fires_last_7_days":      fires_data["total"],
        "high_confidence_fires":  fires_data["high_confidence"],
        "deforestation_km2_12m":  alerts_data["total_km2"],
        "deforestation_ha_12m":   alerts_data["total_ha"],
        "carbon_MtCO2e_latest":   latest_year["MtCO2e"],
        "carbon_year":            latest_year["year"],
    }


@app.get("/")
def root():
    return {"message": "GreenSky API online", "docs": "/docs"}


@app.get("/api/health")
def health():
    return {"status": "ok"}
