#!/usr/bin/env python3
"""
Build CURRENT Code-Point Open derived postcode boundary layers for the POC.

Method (feasibility route — see README):
  1. Read real postcode-unit centroids (EPSG:27700 / British National Grid)
     from the current Code-Point Open CSVs for areas UB, HA, TW, W, SW, SL.
  2. Compute a Voronoi tessellation over those real points (in BNG metres).
  3. Assign each Voronoi cell to its generating postcode via nearest-point.
  4. Dissolve cells -> postcode SECTORS, DISTRICTS, AREAS.
  5. Reproject BNG -> WGS84 and write GeoJSON.

This is a "Current Code-Point Open derived postcode boundary layer for
feasibility testing" — NOT the hand-edited (paid) GeoLytix product.
"""
import csv, glob, json, os, re
from collections import defaultdict
from shapely.geometry import MultiPoint, box, mapping
from shapely.ops import voronoi_diagram, unary_union
from shapely.strtree import STRtree
from pyproj import Transformer

HERE = os.path.dirname(__file__)
CSV_DIR = os.path.join(HERE, "..", "data_raw", "codepoint_open")
OUT_DIR = os.path.join(HERE, "..", "web", "data")
os.makedirs(OUT_DIR, exist_ok=True)

def parse_pc(pc):
    pc = pc.strip().strip('"')
    # Code-Point Open stores the unit postcode; split outward/inward on space.
    parts = pc.split()
    if len(parts) != 2:
        return None
    outward, inward = parts
    area = re.match(r"[A-Z]+", outward).group(0)
    district = outward
    sector = outward + " " + inward[0]
    return area, district, sector, pc

# ---- 1. read points ----
pts, attrs = [], []
seen = set()
for f in sorted(glob.glob(os.path.join(CSV_DIR, "*.csv"))):
    with open(f, newline="") as fh:
        for row in csv.reader(fh):
            if len(row) < 4:
                continue
            pc = row[0]
            try:
                e, n = float(row[2]), float(row[3])
            except ValueError:
                continue
            if e == 0 or n == 0:      # unlocated postcode, skip
                continue
            p = parse_pc(pc)
            if not p:
                continue
            key = (round(e), round(n))
            if key in seen:
                continue
            seen.add(key)
            pts.append((e, n))
            attrs.append(p)   # (area, district, sector, unit)

print(f"points read: {len(pts)}")
areas_in = sorted({a[0] for a in attrs})
print(f"areas: {areas_in}")

xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
print(f"BNG extent E {min(xs):.0f}-{max(xs):.0f}  N {min(ys):.0f}-{max(ys):.0f}")

# ---- 2. Voronoi over real points (BNG) ----
mp = MultiPoint(pts)
env = box(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)
print("computing Voronoi diagram...")
vor = voronoi_diagram(mp, envelope=env)
cells = [g for g in vor.geoms]
print(f"voronoi cells: {len(cells)}")

# ---- 3. assign each cell to its generating point (nearest) ----
tree = STRtree([__import__("shapely").geometry.Point(*p) for p in pts])
clip = env
sector_cells = defaultdict(list)
district_cells = defaultdict(list)
area_cells = defaultdict(list)
for cell in cells:
    cell = cell.intersection(clip)
    if cell.is_empty:
        continue
    idx = tree.nearest(cell.representative_point())
    area, district, sector, unit = attrs[idx]
    sector_cells[sector].append(cell)
    district_cells[district].append(cell)
    area_cells[area].append(cell)

# ---- 4/5. dissolve, reproject, write GeoJSON ----
tf = Transformer.from_crs(27700, 4326, always_xy=True)

def reproj(geom):
    def rp(x, y, z=None):
        return tf.transform(x, y)
    from shapely.ops import transform
    return transform(rp, geom)

def write_layer(name, groups):
    feats = []
    for code, geoms in sorted(groups.items()):
        merged = unary_union(geoms).buffer(0)
        merged = reproj(merged)
        feats.append({
            "type": "Feature",
            "properties": {"code": code},
            "geometry": mapping(merged),
        })
    fc = {"type": "FeatureCollection",
          "attribution": "Contains OS data (c) Crown copyright and database right 2026; "
                         "Royal Mail (c) copyright and database right 2026; "
                         "National Statistics (c) Crown copyright and database right 2026. "
                         "Derived from current Code-Point Open (feasibility layer).",
          "features": feats}
    out = os.path.join(OUT_DIR, name)
    with open(out, "w") as fh:
        json.dump(fc, fh)
    print(f"wrote {name}: {len(feats)} features, {os.path.getsize(out)//1024} KB")
    return sorted(groups.keys())

areas = write_layer("pc_areas.geojson", area_cells)
districts = write_layer("pc_districts.geojson", district_cells)
sectors = write_layer("pc_sectors.geojson", sector_cells)

# ---- validation summary ----
summary = {
    "points": len(pts),
    "areas": areas,
    "n_districts": len(districts),
    "districts": districts,
    "n_sectors": len(sectors),
    "sectors": sectors,
    "codepoint_release": "2026-05 (current quarterly)",
}
with open(os.path.join(OUT_DIR, "build_summary.json"), "w") as fh:
    json.dump(summary, fh, indent=2)
print(f"\nDISTRICTS ({len(districts)}): {', '.join(districts)}")
print(f"SECTORS: {len(sectors)}")
