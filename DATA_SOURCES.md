# Data Sources — Magna Coverage Map POC

All data is open (Open Government Licence) or open-source software. **No paid, hosted, or
billing-enabled service is used.** No Google Maps. No Mapbox paid tiles.

## Datasets

| Dataset | Version used | Role | Licence |
|---|---|---|---|
| **OS Code-Point Open** | 2026-05 (current quarterly) | Real postcode-unit points → derived area/district/sector polygons; validation | OGL |
| **OS Open Roads** | 2026-04 (current) | Motorways + A roads (incl. A312), with `roadNumber`, `roadClass`, `primary` | OGL |
| **MapLibre GL JS** | 4.7.1 (vendored locally) | Rendering — self-hosted, no tiles | BSD-3 (open source) |

Mock/illustrative (not real Magna data): `coverage_mock.json` (per-area run counts),
`delivery_area.json` + `delivery_boundary.geojson` (delivery footprint).

## Source URLs

- Code-Point Open: `https://osdatahub.os.uk/downloads/open/CodePointOpen`
  (API: `https://api.os.uk/downloads/v1/products/CodePointOpen/downloads?area=GB&format=CSV&redirect`)
- OS Open Roads: `https://osdatahub.os.uk/downloads/open/OpenRoads`
  (API: `.../products/OpenRoads/downloads?area=GB&format=ESRI%C2%AE+Shapefile&redirect`)
- MapLibre GL JS: `https://unpkg.com/maplibre-gl@4.7.1/dist/` (downloaded once, then vendored)

Obtained via the **OS Data Hub OpenData plan (no card required)** / public download API.

## Boundary method (important)

Postcode polygons are a **"Current Code-Point Open derived postcode boundary layer for
feasibility testing":** Voronoi tessellation over real postcode-unit centroids (British
National Grid), dissolved to sector → district → area, reprojected to WGS84.

- These are **derived** boundaries (Voronoi edges), current, and correctly **enclose the
  real postcodes** — not invented shapes.
- They are **not** the hand-edited paid GeoLytix product, and **not** OS Code-Point with
  Polygons (paid, unit-level).
- **The final MVP accuracy standard still needs formal review before production.**

### Not used (deliberately)

- GeoLytix 2012 open boundaries — benchmark/reference only (stale); **not the dataset**.
- GeoLytix current (paid) — approval-gated upgrade.
- OS Code-Point with Polygons (paid; PSGA-only free) — approval-gated upgrade.
- Google Maps / Mapbox / any paid hosted tiles — **excluded**.

## Required attribution (shown on the map)

> Contains OS data © Crown copyright and database right 2026 · Royal Mail data © Royal Mail
> copyright and database right 2026 · National Statistics data © Crown copyright and database
> right 2026 · postcode polygons derived from current Code-Point Open (feasibility layer)

Derived data from Code-Point Open remains under OGL with the attribution above. When this
moves into the main product, log the data dependency + licence obligation in the main repo's
`docs/09_DECISIONS.md` (not done here — POC only).

## Update cadence (for future reference)

- Code-Point Open: quarterly (Feb / May / Aug / Nov).
- OS Open Roads: twice a year (Apr / Oct).
