# Licence & attribution

All data used in this POC is open, under the Open Government Licence (OGL) or an
open-source software licence. No paid or billing-enabled service is used.

## Required attribution string (shown on the map)

> Contains OS data © Crown copyright and database right 2026
> Royal Mail data © Royal Mail copyright and database right 2026
> National Statistics data © Crown copyright and database right 2026
> Postcode polygons derived from current OS Code-Point Open (feasibility layer)

## Sources

- **OS Code-Point Open** — Open Government Licence. © Crown copyright and database right;
  © Royal Mail copyright and database right; © National Statistics.
  https://www.ordnancesurvey.co.uk/products/code-point-open
- **OS Open Roads** — Open Government Licence. © Crown copyright and database right.
  https://www.ordnancesurvey.co.uk/products/os-open-roads
- **MapLibre GL JS** — BSD-3-Clause (open source). https://github.com/maplibre/maplibre-gl-js

## Not used (deliberately)

- GeoLytix 2012 open boundaries — reference/benchmark only (stale; not the MVP dataset).
- GeoLytix current (paid) — approval-gated upgrade.
- OS Code-Point with Polygons (paid) — approval-gated upgrade.
- Google Maps / Mapbox / any paid hosted tiles — **excluded**.

## Derived-data note

Boundaries generated from Code-Point Open are derived data and remain under the same OGL
terms and attribution. This is fine for commercial use provided the attribution above is shown.
When this moves into the main product, log the data dependency + licence obligation in
`docs/09_DECISIONS.md`.
