"""
Carbon emissions calculator based on IPCC methodology.
Biomass values (tC/ha) from IPCC 2006 Guidelines for national GHG inventories.
"""

BIOME_BIOMASS = {
    "amazonia": {"above_ground": 186.4, "below_ground": 37.3, "soil_organic": 89.0},
    "cerrado":  {"above_ground": 66.5,  "below_ground": 26.6, "soil_organic": 54.0},
    "caatinga": {"above_ground": 35.0,  "below_ground": 14.0, "soil_organic": 28.0},
    "mata_atlantica": {"above_ground": 150.0, "below_ground": 30.0, "soil_organic": 70.0},
    "pampa":    {"above_ground": 18.0,  "below_ground": 7.2,  "soil_organic": 32.0},
    "pantanal": {"above_ground": 52.0,  "below_ground": 20.8, "soil_organic": 42.0},
}

CO2_FACTOR = 44 / 12  # CO2 to C molecular weight ratio

def estimate_emissions(area_ha: float, biome: str) -> dict:
    """
    Estimate CO2e emissions from deforestation.
    Returns tonnes of CO2 equivalent.
    """
    biomass = BIOME_BIOMASS.get(biome, BIOME_BIOMASS["amazonia"])
    total_biomass_c = (
        biomass["above_ground"] + biomass["below_ground"] + biomass["soil_organic"]
    )
    co2_emissions = area_ha * total_biomass_c * CO2_FACTOR
    trees_equivalent = area_ha * 400  # ~400 trees/ha average
    cars_equivalent = co2_emissions / 4.6  # avg car emits 4.6 tCO2/year
    return {
        "area_ha": round(area_ha, 2),
        "biome": biome,
        "biomass_tC_per_ha": round(total_biomass_c, 2),
        "total_biomass_tC": round(area_ha * total_biomass_c, 2),
        "co2_emissions_t": round(co2_emissions, 2),
        "co2_emissions_Mt": round(co2_emissions / 1_000_000, 6),
        "trees_equivalent": round(trees_equivalent),
        "cars_equivalent_year": round(cars_equivalent),
    }
