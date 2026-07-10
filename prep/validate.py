#!/usr/bin/env python3
"""POC validation — checks the generated real-data layers against expectations."""
import json, os, re
HERE = os.path.dirname(__file__)
D = os.path.join(HERE, "..", "web", "data")
load = lambda n: json.load(open(os.path.join(D, n)))

areas = load("pc_areas.geojson"); districts = load("pc_districts.geojson")
sectors = load("pc_sectors.geojson"); roads = load("roads.geojson")
cov = load("coverage_mock.json")

def codes(fc): return [f["properties"]["code"] for f in fc["features"]]
def bounds(fc):
    xs=[]; ys=[]
    def walk(a):
        if isinstance(a[0],(int,float)): xs.append(a[0]); ys.append(a[1])
        else:
            for x in a: walk(x)
    for f in fc["features"]: walk(f["geometry"]["coordinates"])
    return min(xs),min(ys),max(xs),max(ys)

print("== EXTENT (WGS84) ==")
for n,fc in [("areas",areas),("districts",districts),("sectors",sectors),("roads",roads)]:
    print(f"  {n}: {len(fc['features'])} feats, bbox {[round(v,3) for v in bounds(fc)]}")

dc = codes(districts)
print("\n== EXPECTED AREAS present ==")
exp_areas={"UB","HA","TW","W","SW","SL"}
print("  areas:", sorted(set(codes(areas))), "-> all expected present:", exp_areas.issubset(set(codes(areas))))

print("\n== DISTRICT credibility (target areas) ==")
for a in ["UB","HA","TW","W","SW","SL"]:
    ds=sorted([c for c in dc if re.match(a+r"\d", c)])
    print(f"  {a}: {len(ds)} districts -> {', '.join(ds)}")

print("\n== COVERAGE JOIN (mock keys must match real polygons) ==")
allcodes=set(codes(areas))|set(dc)|set(codes(sectors))
missing=[k for k in cov if k not in allcodes]
matched=[k for k in cov if k in allcodes]
print(f"  mock coverage entries: {len(cov)}; matched to real polygons: {len(matched)}; unmatched: {missing}")

print("\n== KEY ROADS ==")
nums={f['properties']['roadNumber'] for f in roads['features'] if f['properties']['roadNumber']}
for k in ["A312","A40","A4","A406","M4","M25"]:
    print(f"  {k}: {'present' if k in nums else 'MISSING'}")

print("\n== QUESTIONABLE / NON-GEOGRAPHIC sectors (expected to look odd) ==")
# non-geographic / large-user / single-postcode districts produce tiny or odd cells
nongeo=[c for c in dc if re.search(r"(1[A-Z]$)|(9[0-9]$)", c)]
print("  non-geographic districts flagged:", sorted(nongeo))
print("  (these are large-user/central-London codes; boundaries here are not operationally")
print("   meaningful and are expected to look degenerate — exclude from West London ops scope)")

print("\nVALIDATION COMPLETE")
