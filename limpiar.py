import geopandas as gpd

# Cargar el KML
gdf = gpd.read_file(
    "/mnt/data/farmacie_lombardia_milano_provincia_maps.csv.kml",
    driver="KML"
)

# Extraer lat / lon
gdf["lon"] = gdf.geometry.x
gdf["lat"] = gdf.geometry.y

# Guardar CSV limpio
gdf[["Name", "lat", "lon"]].to_csv(
    "farmacias_latlon.csv",
    index=False
)

print(len(gdf), "farmacias exportadas")
