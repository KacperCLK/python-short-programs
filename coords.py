from pyproj import CRS, Transformer

# Wybór odpowiedniej strefy dla systemu 2000, np. EPSG:2176 dla strefy 6 (18°E)
in_proj = CRS("EPSG:2178")  # System 2000 strefa 6
out_proj = CRS("EPSG:4326")  # WGS84

# Tworzenie transformatora
transformer = Transformer.from_crs(in_proj, out_proj)

# Współrzędne w systemie 2000 (X, Y)
x, y = 5571796, 7357271

# Przekształcenie współrzędnych
latitude, longitude = transformer.transform(x, y)

print(f"Longitude: {longitude}, Latitude: {latitude}")
