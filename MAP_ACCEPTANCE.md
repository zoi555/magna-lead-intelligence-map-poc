# Map Acceptance Record — Magna Coverage Map POC

**Accepted by:** Zoeb
**Date:** 2026-07-10
**Verdict:** Visually accepted. POC state **frozen**.
**Scope of acceptance:** accepted as the **map direction**, not as a production build and not
yet integrated into the main `lead-intelligence-system` app.

## Hard acceptance gate — result

| # | Criterion | Result |
|---|---|---|
| 1 | Real West London geography (not fake shapes) | ✅ accepted |
| 2 | Area / district / sector polygon usability | ✅ accepted |
| 3 | A312 visible and labelled (default mode) | ✅ accepted |
| 4 | A40, A4, A406, M4, M25 visible where in scope | ✅ accepted |
| 5 | Hover tooltip | ✅ accepted |
| 6 | Click detail panel | ✅ accepted |
| 7 | Transparent coverage shading (blue→purple) | ✅ accepted |
| 8 | Covered / uncovered filter | ✅ accepted |
| 9 | Delivery gaps layer + planning summary | ✅ accepted |
| 10 | A-road display modes (5) | ✅ accepted |
| 11 | No Google Maps | ✅ confirmed |
| 12 | No Mapbox paid tiles | ✅ confirmed |
| 13 | No paid hosted map service | ✅ confirmed |
| 14 | No billing-enabled service | ✅ confirmed |
| 15 | Self-hosted / offline-friendly (no external tiles/glyphs) | ✅ confirmed |

## Explicitly recorded acceptances

- Uses **current OS Code-Point Open derived** postcode boundaries for feasibility.
- Uses **OS Open Roads** for M roads and A roads.
- Uses **MapLibre GL JS locally**.
- No Google Maps, no Mapbox paid tiles, no paid hosted map services, no billing-enabled
  service.
- Coverage shading works. Delivery gaps layer works. A-road display modes work.
- Key feeder routes are **configurable in concept** and **must not be hardcoded permanently**.

## Open items (must be resolved before production)

1. **Final MVP boundary-accuracy standard** — the Code-Point Open derived boundaries are
   accepted **for the POC only**. A formal accuracy review is required before production;
   the paid GeoLytix / OS Code-Point with Polygons upgrades remain **approval-gated**.
2. **Feeder route management** — the seed feeder list must become Owner/Admin-configurable,
   not a hardcoded constant.
3. **Real data wiring** — mock coverage and mock delivery area must be replaced by real
   per-run territory history and the real approved delivery boundary.
4. **Peripheral / non-geographic codes** — central-London & large-user codes
   (`W1x, SW1x, SL95, SW95`) produce degenerate Voronoi cells and should be excluded from
   the operational scope; extract can be clipped tighter to West London.

## Known limitations (POC)

- Coverage counts and delivery area are **mock**, not real Magna data.
- Voronoi-derived boundary **edges** do not follow rivers/roads like the hand-edited (paid)
  product; they enclose the correct postcodes but are geometrically approximate at edges.
- Extract pulls whole postcode areas, so **W and SW extend into central London** beyond the
  West London target.
- **No basemap** — neutral background only.

## Next optional enhancement (only after this frozen state is preserved)

- Add a self-hosted **OS Open Zoomstack** basemap (Phase 2 of the POC). Not to be started
  until this accepted state is preserved.
