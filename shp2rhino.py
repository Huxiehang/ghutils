import numpy as np
from shapely import wkb
from shapely.geometry import LineString,Polygon,MultiPolygon

from Rhino.Geometry import Polyline,Point3d
def wkb2rhino(buffer_lst):
    return [[ply2rhino(ply) for ply in wkb2plys(b)] for b in buffer_lst]
def ply2rhino(ply):
    ps=[Point3d(x,y,0) for x,y in ply.astype(np.float64)]
    return Polyline(ps+ps[:1])

def wkb2plys(buffer):
    shp=wkb.loads(buffer.tobytes())
    return parse2plys(shp)

def parse2plys(shp):
    if isinstance(shp,LineString):
        return [build_polyline(shp)]
    elif isinstance(shp,Polygon):
        return build_polygon(shp)
    elif isinstance(shp,MultiPolygon):
        return build_multiypolygon(shp)
    else:
        raise TypeError

def build_polyline(lr:LineString):
    return np.array(lr.coords)

def build_polygon(ply:Polygon):
    return [build_polyline(ply.exterior)]+[build_polyline(p) for p in ply.interiors]

def build_multiypolygon(mp:MultiPolygon):
    plys=[]
    for ply in mp.geoms:
        plys+=build_polygon(ply)
    return plys