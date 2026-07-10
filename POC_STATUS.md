# POC Status — Magna Coverage Map (West London)

**State: FROZEN — visually accepted.**
Do not change styling, do not add Zoomstack, do not integrate into the main app
without a new decision. This POC lives only in `~/Projects/magna/lead-intelligence-map-poc/`.

## Acceptance

- **Visually accepted by Zoeb** on 2026-07-10.
- Accepted as the **map direction** for the Magna Lead Intelligence System — **not yet
  integrated** into the main `lead-intelligence-system` app.

## What this POC proves

- Real **West London geography** rendered from open data, self-hosted.
- **Current OS Code-Point Open derived** postcode boundaries (area / district / sector).
- **OS Open Roads** motorways and A roads, labelled (incl. A312).
- **MapLibre GL JS** running fully locally.
- **No** Google Maps · **no** Mapbox paid tiles · **no** paid hosted map service ·
  **no** billing-enabled service · no external tile/glyph dependency.

## What works (accepted)

- Transparent blue→purple **coverage shading** (run count / leads / exported).
- **Covered / uncovered** filtering.
- **Delivery gaps layer** — in-delivery-but-not-targeted sectors highlighted on toggle.
- **Delivery area boundary** — blue outline + light-blue fill (dissolved mock boundary).
- **Planning summary** — in-boundary / targeted / gaps / expansion / over-targeted counts.
- **A-road display modes** — Hide / Key feeder routes / Primary A roads / All A roads / Custom.
- Hover tooltip, click detail panel, area/district/sector granularity switch.

## Accepted with caveats (must be reviewed before production)

- **Boundary method:** "Current Code-Point Open derived postcode boundary layer for
  feasibility testing" (Voronoi over real postcode points, dissolved). Accepted **for the
  POC**. **The final MVP accuracy standard still needs formal review before production** —
  paid GeoLytix (hand-edited) or OS Code-Point with Polygons (unit-level) remain
  approval-gated upgrades if this free route is judged not accurate enough.
- **Key feeder routes** (`A312, A40, A4, A406, A316, A30, A308, A4020, A404, A4127, A3005`)
  are a POC seed list. They are **configurable in concept** and **must not be hardcoded
  permanently** — the real product should let Owner/Admin manage the feeder list.
- **Coverage counts are mock** (`coverage_mock.json`) — placeholder for the future per-run
  territory history. Not real Magna data.
- **Delivery area is mock** (`delivery_area.json`) — illustrative West London footprint.

## Not done (deliberately)

- No OS Open Zoomstack basemap (neutral background only) — optional next enhancement,
  only after this frozen state is preserved.
- No integration with the main app, no database, no auth, no APIs.

## Related docs

- `DATA_SOURCES.md` — datasets, versions, licences, attribution.
- `BUILD_AND_RUN.md` — how to generate data and run the map.
- `MAP_ACCEPTANCE.md` — acceptance record against the hard gate.
