#!/usr/bin/env python3
"""
Extract motorways + A roads for West London from OS Open Roads (current release),
clip to the West London BNG bounding box, reproject to WGS84, write GeoJSON.

OS Open Roads 'allGB' ESRI Shapefile is tiled per 100km grid square; West London
falls in squares TQ (east) and SU (west). We read only those RoadLink shapefiles.
"""
import glob, json, os
import shapefile           # pyshp
from pyproj import Transformer

HERE = os.path.dirname(__file__)
RAW = os.path.join(HERE, "..", "data_raw", "os_open_roads", "extracted")
OUT = os.path.join(HERE, "..", "web", "data", "roads.geojson")

# West London BNG bbox (from Code-Point Open extent) + margin
E0, E1, N0, N1 = 479846 - 2000, 532001 + 2000, 165647 - 2000, 194407 + 2000
KEEP_CLASS = {"Motorway", "A Road"}
tf = Transformer.from_crs(27700, 4326, always_xy=True)

def bbox_hit(b):
    return not (b[2] < E0 or b[0] > E1 or b[3] < N0 or b[1] > N1)

def find_field(fields, *needles):
    for i, f in enumerate(fields):
        nm = f[0].lower()
        if any(n in nm for n in needles):
            return i
    return None

shps = sorted(glob.glob(os.path.join(RAW, "**", "*RoadLink*.shp"), recursive=True))
# prefer TQ and SU tiles if present
want = [s for s in shps if os.path.basename(s)[:2].upper() in ("TQ", "SU")] or shps
print("RoadLink shapefiles:", [os.path.basename(s) for s in want])

feats, numbers = [], set()
for shp in want:
    r = shapefile.Reader(shp)
    fields = r.fields[1:]  # drop DeletionFlag
    if feats == []:
        print("fields:", [f[0] for f in fields])
    ci = find_field(fields, "class")
    ni = find_field(fields, "number", "numb")
    na = find_field(fields, "name1", "name")
    pi = find_field(fields, "primary")   # Primary Route Network flag
    for sr in r.iterShapeRecords():
        if not bbox_hit(sr.shape.bbox):
            continue
        rec = sr.record
        rclass = rec[ci] if ci is not None else ""
        if rclass not in KEEP_CLASS:
            continue
        rnum = (rec[ni] if ni is not None else "") or ""
        rname = (rec[na] if na is not None else "") or ""
        rprimary = 1 if (pi is not None and str(rec[pi]).strip().lower() in ("true", "1", "yes")) else 0
        pts, parts = sr.shape.points, list(sr.shape.parts) + [len(sr.shape.points)]
        lines = []
        for k in range(len(parts) - 1):
            seg = pts[parts[k]:parts[k + 1]]
            seg = [list(tf.transform(x, y)) for (x, y) in seg]
            if len(seg) >= 2:
                lines.append(seg)
        if not lines:
            continue
        geom = ({"type": "LineString", "coordinates": lines[0]} if len(lines) == 1
                else {"type": "MultiLineString", "coordinates": lines})
        if rnum:
            numbers.add(rnum)
        feats.append({"type": "Feature",
                      "properties": {"roadNumber": rnum, "roadClass": rclass,
                                     "name": rname, "primary": rprimary},
                      "geometry": geom})

fc = {"type": "FeatureCollection",
      "attribution": "Contains OS data (c) Crown copyright and database right 2026.",
      "features": feats}
with open(OUT, "w") as fh:
    json.dump(fc, fh)
print(f"wrote roads.geojson: {len(feats)} links, {os.path.getsize(OUT)//1024} KB")

key = ["A312", "A40", "A4", "A406", "M4", "M25"]
feeders = ["A312", "A40", "A4", "A406", "A316", "A30", "A308", "A4020", "A404", "A4127", "A3005"]
n_primary = sum(1 for f in feats if f["properties"]["primary"] == 1)
print("KEY ROADS PRESENT:", {k: (k in numbers) for k in key})
print("KEY FEEDER ROUTES PRESENT:", {k: (k in numbers) for k in feeders})
print(f"primary-route A/M links: {n_primary}")
missing = [k for k in key if k not in numbers]
print("OK: all key roads present." if not missing else "!! MISSING KEY ROADS: " + str(missing))
