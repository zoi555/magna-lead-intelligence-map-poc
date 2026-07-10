# Magna Lead Intelligence — Coverage Map POC (West London)

**Design/feasibility POC only.** Separate from the main `lead-intelligence-system` repo.
No app code, no Supabase/Vercel/auth/APIs/migrations, no `package.json` for an app.
This proves a **real geospatial coverage map on a free, self-hosted, open-data stack**.

## Boundary method (read this)

Postcode polygons here are a
**"Current Code-Point Open derived postcode boundary layer for feasibility testing."**

- Built from the **current** OS Code-Point Open release (**2026-05**) — real postcode-unit
  centroids, Voronoi-tessellated in British National Grid, then dissolved to
  **sector → district → area** and reprojected to WGS84.
- These are **derived** boundaries (edges follow Voronoi, not rivers/roads). They correctly
  **enclose the real current postcodes** — a real, current layer, *not* invented shapes.
- This is **not** the hand-edited paid GeoLytix product, and **not** OS Code-Point with
  Polygons (paid, unit-level). Those remain **approval-gated upgrades** if this free route
  fails the accuracy gate.
- The **GeoLytix 2012** open set is a **benchmark/reference only** — it is NOT used here and
  must not become the MVP dataset (stale).

## Datasets used (all free / open, self-hosted)

| Dataset | Version | Licence | Use |
|---|---|---|---|
| OS Code-Point Open | 2026-05 | OGL (© Crown/Royal Mail) | Postcode points → derived polygons; validation |
| OS Open Roads | 2026-04 | OGL (© Crown) | Motorways + A roads (incl. A312) |
| MapLibre GL JS | 4.7.1 | BSD-3 (open source) | Rendering (self-hosted, no tiles) |

No Google Maps. No Mapbox. No hosted/paid tiles. No billing-enabled service.
OS data obtained via the OS Data Hub **OpenData plan (no card)** / public download API.

## How to run

```bash
cd ~/Projects/magna/lead-intelligence-map-poc
./serve.sh            # python3 -m http.server 8137  (from web/)
# open http://127.0.0.1:8137/index.html
```

To regenerate the data from scratch:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install shapely pyproj pyshp numpy
# download Code-Point Open + OS Open Roads into data_raw/ (see prep/ notes)
python3 prep/build_postcodes.py     # -> web/data/pc_areas|districts|sectors.geojson
python3 prep/extract_roads.py       # -> web/data/roads.geojson
python3 prep/make_mock_coverage.py  # -> web/data/coverage_mock.json
python3 prep/validate.py            # checks
```

## What the map does

- Real postcode **area / district / sector** polygons (granularity switch).
- Transparent **coverage shading by run count** (1/2/3/4/5+), plus colour-by leads/exported.
- **Covered / uncovered** filter; uncovered areas shown dashed/grey.
- **Hover** → highlight + tooltip (code, times targeted, last date, leads, exported).
- **Click** → detail panel (runs, first/last, leads, ignored, reactivation, exports, notes).
- OS Open Roads **motorways + A roads**, labelled with HTML shields (M4, M25, A40, A4, A406,
  **A312**) — no map fonts/glyphs needed, fully self-contained.
- **A-road display** control (default *Motorways + Key feeder routes only*):
  - *Hide A roads* · *Key feeder routes only* · *Primary A roads only* · *All A roads* · *Custom road list*
  - Key feeder routes = commercially useful for Magna routing/territory planning:
    A312, A40, A4, A406, A316, A30, A308, A4020, A404, A4127, A3005 (A312 shown by default).
  - Primary A roads = OS Open Roads Primary Route Network flag only (strategic, less detail).
  - Custom = Owner/Admin type road numbers to keep visible.
- Overlays: current territory set (orange), expansion (purple dashed), delivery boundary (mock).
- Neutral background (Phase 1 — no basemap tiles). OS Open Zoomstack basemap = Phase 2.

Coverage counts are **mock** (`coverage_mock.json`), standing in for the future per-run
territory history. Not real Magna data.

## Validation summary (from `prep/validate.py`)

- **72,420** real postcode points → **6 areas, 107 districts, 456 sectors**.
- All target areas present: UB, HA, TW, W, SW, SL.
- District credibility (target areas): UB=12, HA=10, TW=20, W=26, SW=28, SL=11 districts —
  matches real UK postcode geography.
- **Coverage join: 34/34** mock codes matched to real polygons (shading will render).
- **Key roads present:** A312, A40, A4, A406, M4, M25 — all ✅.
- **Questionable/degenerate boundaries (flagged, expected):** central-London / large-user
  non-geographic codes `W1A–W1W, SW1A–SW1Y, SL95, SW95`. Voronoi cells for these are not
  operationally meaningful — they sit **outside the West London ops scope** and should be
  excluded. Peripheral cells at the extract edge are also less accurate (Voronoi edge effect).

## Acceptance gate status

| # | Gate | Status | Evidence |
|---|---|---|---|
| 1 | Real area/district/sector polygons | ✅ data-verified | Derived from current Code-Point Open; valid WGS84 geometry over West London |
| 2 | A312 visible & labelled | ✅ data-verified · ⏳ eyeball render | In `roads.geojson`; shield marker generated in code |
| 3 | M4/M25/A40/A4/A406 visible & labelled | ✅ data-verified · ⏳ eyeball render | All present; shields generated |
| 4 | Hover highlight | 🧩 implemented · ⏳ eyeball | `feature-state` hover in code |
| 5 | Click detail panel | 🧩 implemented · ⏳ eyeball | click handler → panel |
| 6 | Coverage shading by run count | ✅ join-verified · ⏳ eyeball | 34/34 join; step fill expression |
| 7 | Covered/uncovered filter | 🧩 implemented · ⏳ eyeball | `setFilter` on runs |
| 8 | No Google Maps | ✅ verified | none referenced |
| 9 | No paid hosted tiles | ✅ verified | no tile sources; self-hosted |
| 10 | No billing-enabled service | ✅ verified | OS OpenData plan; all OGL |

⏳ = needs a human to open the map and eyeball (the browser could not be driven in the build
session — the Chrome extension was not connected). Everything else is verified from the data
and code. Open `http://127.0.0.1:8137/index.html` to complete items 2–7 visually.

## Upgrade path (if the free route fails the accuracy gate)

1. **Paid GeoLytix current** — hand-edited area/district/sector, quarterly. Approval-gated.
2. **OS Code-Point with Polygons** — authoritative unit-level. Approval-gated (paid; PSGA-only free).

## Attribution (must be shown wherever the map appears)

See `LICENCE_ATTRIBUTION.md`. Baked into the map's attribution control.
