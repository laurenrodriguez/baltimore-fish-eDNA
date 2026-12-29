# 02_distance_to_shore.py - distance from each sample to the nearest coastline (GSHHG v2.3.7 full res, incl. islands)
# Coastline extracted with: gmt coast -R-10.2/-8.6/51.0/51.8 -Df -W -M -A0 > input/coastline_GSHHG_full_Baltimore.txt
# Distances computed in UTM 29N (EPSG:32629). Requires: pandas, shapely, pyproj. Run from the project folder after 01.
import pandas as pd, numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
from pyproj import Transformer
tr=Transformer.from_crs(4326,32629,always_xy=True)
segs=[];cur=[]
for l in open('input/coastline_GSHHG_full_Baltimore.txt'):
    if l.startswith('>'):
        if len(cur)>1: segs.append(cur)
        cur=[]
    else:
        x,y=map(float,l.split()[:2]); cur.append(tr.transform(x,y))
if len(cur)>1: segs.append(cur)
lines=[LineString(s) for s in segs]
# closed rings = islands/land polygons; the longest segment = mainland coast
lens=np.array([l.length for l in lines]); main=lines[int(lens.argmax())]
closed=[Polygon(s) for s in segs if np.allclose(s[0],s[-1]) and len(s)>3]
allcoast=unary_union(lines)
s=pd.read_csv('output/samples.csv')
out=[]
for _,r in s.iterrows():
    p=Point(tr.transform(r.lon,r.lat))
    nearest=[i for i in range(len(lines))]
    d_all=p.distance(allcoast); d_main=p.distance(main)
    on_island=any(pg.contains(p) for pg in closed)
    out.append(dict(sample=r['sample'],lat=r.lat,lon=r.lon,dist_shore_m=round(d_all),dist_mainland_m=round(d_main),inside_land_polygon=on_island))
o=pd.DataFrame(out); o.to_csv('input/distance_to_shore.csv',index=False)
print(len(lines),'segments; mainland length km',round(main.length/1000), '| closed rings',len(closed))
print(o[['dist_shore_m','dist_mainland_m']].describe().round(0))
print(o[o.inside_land_polygon])
print(o.sort_values('dist_shore_m').head(5).to_string())
