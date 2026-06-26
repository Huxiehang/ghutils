import math
from pyproj import Transformer
radius = 20037508.342789244
transformer= Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)

# 创建转换器：EPSG:4326 -> EPSG:3857
def LngLatToWebMecator(lng, lat):
    return transformer.transform(lng, lat)
def WebMecatorToLngLat(mx, my):
    return transformer.transform(mx, my, direction='INVERSE')

def LngLatToTileCoord(lng, lat, zoom):
    lat_rad = math.radians(lat)
    mercator_y = 0.5 - math.log(math.tan(math.pi / 4 + lat_rad / 2)) / (2 * math.pi)
    tile_x = (lng + 180) / 360
    scale = 2 ** zoom
    return math.floor(scale * tile_x), math.floor(scale * mercator_y)

def TileCoordToLngLat(tile_x, tile_y, zoom):
    scale = 2 ** zoom
    lng = (tile_x / scale) * 360 - 180
    mercator_y = tile_y / scale
    mercator_y = max(0.0, min(1.0, mercator_y))
    lat_rad = 2 * math.atan(math.exp(math.pi - 2 * math.pi * mercator_y)) - math.pi / 2
    lat = math.degrees(lat_rad)
    return lng, lat

def WebMecatorToTileCoord(mx, my, zoom):
    px = 1+mx/radius
    py = 1-my/radius

    scale = 2 ** zoom
    return px*scale, py*scale

def TileCoordToWebMecator(tile_x, tile_y, zoom):
    scale = 2 ** zoom
    px = tile_x/scale-1
    py = 1-tile_y/scale
    return px*radius, py*radius

def get_tile_extent(x, y, z):
    x_min, y_min = TileCoordToWebMecator(x, y + 1, z)
    x_max, y_max = TileCoordToWebMecator(x + 1, y, z)
    return x_min, y_min, x_max, y_max