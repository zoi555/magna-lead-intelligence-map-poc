#!/usr/bin/env python3
"""
Mock delivery-area definition for the planning layer (proof of concept).
- Writes delivery_area.json: which DISTRICTS are in the delivery area vs expansion.
- Writes delivery_boundary.geojson: the dissolved delivery-area polygon (one shape),
  for a clean blue outline + light-blue fill.
NOT real Magna delivery data — illustrative only.
"""
import json, os
from shapely.geometry import shape, mapping
from shapely.ops import unary_union

HERE = os.path.dirname(__file__)
D = os.path.join(HERE, "..", "web", "data")

# Mock West London delivery footprint (districts Magna "delivers to").
DELIVERY_DISTRICTS = [
    "UB1","UB2","UB3","UB4","UB5","UB6","UB7","UB8","UB10","UB11",
    "HA0","HA1","HA2","HA3","HA4","HA9",
    "TW3","TW4","TW5","TW6","TW7","TW8","TW13","TW14",
    "W3","W4","W5","W7","W13",
]
# Held as expansion (outside current delivery area).
EXPANSION_DISTRICTS = ["SL1","SL2","SL3","UB9","TW15","TW16","TW17"]
# Area-level membership (for the Area granularity view).
DELIVERY_AREAS = ["UB","HA","TW","W"]
EXPANSION_AREAS = ["SL"]

with open(os.path.join(D, "delivery_area.json"), "w") as fh:
    json.dump({"deliveryDistricts": DELIVERY_DISTRICTS,
               "expansionDistricts": EXPANSION_DISTRICTS,
               "deliveryAreas": DELIVERY_AREAS,
               "expansionAreas": EXPANSION_AREAS}, fh, indent=0)

# Dissolve the delivery districts into one boundary polygon.
districts = json.load(open(os.path.join(D, "pc_districts.geojson")))
geoms = [shape(f["geometry"]) for f in districts["features"]
         if f["properties"]["code"] in set(DELIVERY_DISTRICTS)]
boundary = unary_union(geoms).buffer(0)
fc = {"type": "FeatureCollection",
      "attribution": "Mock delivery area (illustrative) over Code-Point Open derived districts.",
      "features": [{"type": "Feature", "properties": {"name": "Magna delivery area (mock)"},
                    "geometry": mapping(boundary)}]}
with open(os.path.join(D, "delivery_boundary.geojson"), "w") as fh:
    json.dump(fc, fh)

print(f"delivery districts: {len(DELIVERY_DISTRICTS)}, expansion: {len(EXPANSION_DISTRICTS)}")
print(f"dissolved boundary parts: {len(list(boundary.geoms)) if boundary.geom_type=='MultiPolygon' else 1}")
print("wrote delivery_area.json + delivery_boundary.geojson")
