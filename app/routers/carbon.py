from fastapi import APIRouter, Query
from app.services.carbon_calc import estimate_emissions, BIOME_BIOMASS

router = APIRouter()

# Annual Amazon carbon emissions estimates (Mt CO2e)
ANNUAL_EMISSIONS = [
    {"year": 2015, "MtCO2e": 892},
    {"year": 2016, "MtCO2e": 1134},
    {"year": 2017, "MtCO2e": 998},
    {"year": 2018, "MtCO2e": 1082},
    {"year": 2019, "MtCO2e": 1455},
    {"year": 2020, "MtCO2e": 1592},
    {"year": 2021, "MtCO2e": 1901},
    {"year": 2022, "MtCO2e": 1662},
    {"year": 2023, "MtCO2e": 1293},
    {"year": 2024, "MtCO2e": 903},
]


@router.get("/calculate")
def calculate_emissions(
    area_ha: float = Query(..., gt=0, description="Deforested area in hectares"),
    biome: str = Query(default="amazonia", description="Biome name"),
):
    """Calculate CO2 emissions for a given deforested area and biome."""
    if biome not in BIOME_BIOMASS:
        biome = "amazonia"
    return estimate_emissions(area_ha, biome)


@router.get("/annual")
def annual_emissions():
    """Return historical annual Amazon carbon emission estimates."""
    return {
        "source": "SEEG / MapBiomas (estimativas)",
        "unit": "Mt CO2e",
        "data": ANNUAL_EMISSIONS,
        "peak_year": max(ANNUAL_EMISSIONS, key=lambda x: x["MtCO2e"]),
    }


@router.get("/biomes")
def biome_biomass():
    """Return biomass values per biome used in carbon calculations."""
    result = []
    for name, values in BIOME_BIOMASS.items():
        total = values["above_ground"] + values["below_ground"] + values["soil_organic"]
        result.append({
            "biome": name,
            "above_ground_tC_ha": values["above_ground"],
            "below_ground_tC_ha": values["below_ground"],
            "soil_organic_tC_ha": values["soil_organic"],
            "total_tC_ha": round(total, 1),
            "tCO2_ha": round(total * 44 / 12, 1),
        })
    return {"biomes": result}
