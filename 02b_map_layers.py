# 02b_map_layers.py - land polygons and distance-to-shore bands for the Fig. 1 map
# Uses the same GSHHG v2.3.7 full-resolution coastline as 02_distance_to_shore.py.
# Writes input/map_land.csv (polygons) and input/map_dist_bands.csv (offshore distance lines), lon/lat WGS84.
import pandas as pd, numpy as np
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union, polygonize
from pyproj import Transformer
fwd=Transformer.from_crs(4326,32629,always_xy=True); inv=Transformer.from_crs(32629,4326,always_xy=True)
segs=[];cur=[]
for l in open('input/coastline_GSHHG_full_Baltimore.txt'):
    if l.startswith('>'):
        if len(cur)>1: segs.append(cur)
        cur=[]
    else:
        x,y=map(float,l.split()[:2]); cur.append(fwd.transform(x,y))
if len(cur)>1: segs.append(cur)
xs,ys=fwd.transform([-10.2,-8.6],[51.0,51.8])
frame=box(min(xs)+1,min(ys)+1,max(xs)-1,max(ys)-1)
lines=[LineString(s) for s in segs]
polys=list(polygonize(unary_union(lines+[frame.exterior])))
inland=Point(*fwd.transform(-9.30,51.62))                      # a point on the mainland
closed=[Polygon(s) for s in segs if np.allclose(s[0],s[-1]) and len(s)>3]
land=[p for p in polys if p.contains(inland)] + closed
land=unary_union(land).intersection(frame)
def to_rows(geom, kind):
    rows=[]; gid=0
    gs=getattr(geom,'geoms',[geom])
    for g in gs:
        if g.is_empty: continue
        ring = g.exterior.coords if g.geom_type=='Polygon' else g.coords
        gid+=1
        for x,y in ring:
            lo,la=inv.transform(x,y); rows.append((kind,gid,lo,la))
    return rows
rows=to_rows(land,'land')
pd.DataFrame(rows,columns=['layer','id','lon','lat']).to_csv('input/map_land.csv',index=False)
band=[]
for d in [500,1000,2000,5000]:
    b=land.buffer(d).boundary.intersection(frame)
    for g in getattr(b,'geoms',[b]):
        if g.length<300: continue
        for i,(x,y) in enumerate(g.coords):
            lo,la=inv.transform(x,y); band.append((d,f'{d}_{id(g)}',lo,la))
pd.DataFrame(band,columns=['dist_m','id','lon','lat']).to_csv('input/map_dist_bands.csv',index=False)
print('land polygons',len(getattr(land,'geoms',[land])),'band vertices',len(band))
