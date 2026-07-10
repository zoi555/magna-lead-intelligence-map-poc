# Build & Run — Magna Coverage Map POC

Self-hosted, offline-friendly. No external services at runtime.

## Files needed to run the map (already generated)

```
web/index.html                     # the MapLibre map (self-contained logic)
web/vendor/maplibre-gl.js          # vendored MapLibre (open source)
web/vendor/maplibre-gl.css
web/data/pc_areas.geojson          # real postcode AREA polygons
web/data/pc_districts.geojson      # real postcode DISTRICT polygons
web/data/pc_sectors.geojson        # real postcode SECTOR polygons
web/data/roads.geojson             # OS Open Roads motorways + A roads (clipped)
web/data/coverage_mock.json        # mock coverage counts (keyed by real codes)
web/data/delivery_area.json        # mock delivery membership (districts)
web/data/delivery_boundary.geojson # dissolved delivery boundary polygon
web/data/build_summary.json        # build stats (informational)
```

If those `web/data/*` files exist, you can run the map **without** re-downloading anything.

## Run / restart the server

```bash
cd ~/Projects/magna/lead-intelligence-map-poc
./serve.sh                      # python3 -m http.server 8137 (bound to 127.0.0.1)
# open http://127.0.0.1:8137/index.html
```

To stop it: Ctrl-C in that terminal, or `pkill -f "http.server 8137"`.
Re-running `./serve.sh` restarts it. Files are served fresh on each reload — no rebuild
needed after editing `web/`.

## Regenerating the data from scratch (only if needed)

Requires Python 3 and network access. Uses a light, wheel-only GIS stack — **no GDAL, no
geopandas** needed.

```bash
cd ~/Projects/magna/lead-intelligence-map-poc
python3 -m venv .venv && . .venv/bin/activate
pip install shapely pyproj pyshp numpy
```

1. **Download Code-Point Open** (14 MB) and extract the West London area CSVs
   (`ub, ha, tw, w, sw, sl`) into `data_raw/codepoint_open/`.
2. **Download OS Open Roads** (606 MB GB shapefile) into `data_raw/os_open_roads/`; extract
   the `TQ_RoadLink` and `SU_RoadLink` shapefiles into `data_raw/os_open_roads/extracted/`.
   (Downloads via the OS Downloads API — see `DATA_SOURCES.md`. The signed download URL is
   short-lived; if a download truncates, resume with `curl -C -`.)
3. Run the pipeline:

```bash
python3 prep/build_postcodes.py     # -> pc_areas|districts|sectors.geojson
python3 prep/extract_roads.py       # -> roads.geojson (asserts key roads present)
python3 prep/make_mock_coverage.py  # -> coverage_mock.json
python3 prep/make_delivery_area.py  # -> delivery_area.json + delivery_boundary.geojson
python3 prep/validate.py            # sanity checks
```

## Dependencies

- Python 3 + `shapely`, `pyproj`, `pyshp`, `numpy` (data prep only).
- A static file server (`python3 -m http.server`) to view the map.
- No `package.json`, no framework, no database, no cloud service.
