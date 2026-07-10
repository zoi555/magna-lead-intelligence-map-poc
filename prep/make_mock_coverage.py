#!/usr/bin/env python3
"""
Mock coverage counts, keyed to REAL postcode codes present in the built layers.
Illustrative only — stands in for the future per-run territory history
(territory_items x pipeline_runs) aggregation. NOT real Magna data.
"""
import json, os
HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "web", "data", "coverage_mock.json")

def rec(runs, leads, exp, ign, react, first, last, boundary=True, cur=False, expansion=False):
    return {"runs": runs, "leads": leads, "exported": exp, "ignored": ign,
            "reactivation": react, "first": first, "last": last,
            "boundary": boundary, "cur": cur, "expansion": expansion}

# District-level mock (real district codes). Absent code => uncovered (runs 0).
coverage = {
    # areas (aggregate)
    "UB": rec(12, 310, 112, 53, 11, "2026-05-02", "2026-07-09", cur=True),
    "HA": rec(6, 140, 50, 27, 6, "2026-05-10", "2026-07-08"),
    "TW": rec(9, 150, 45, 33, 4, "2026-05-28", "2026-07-08", cur=True),
    "W":  rec(5, 78, 27, 16, 2, "2026-06-10", "2026-06-28"),
    "SL": rec(1, 16, 0, 2, 0, "2026-07-07", "2026-07-07", boundary=False, expansion=True),
    "SW": rec(0, 0, 0, 0, 0, "-", "-"),
    # districts
    "UB1": rec(5, 146, 60, 28, 6, "2026-05-02", "2026-07-09", cur=True),
    "UB2": rec(3, 88, 30, 14, 3, "2026-05-20", "2026-07-06", cur=True),
    "UB3": rec(2, 40, 12, 6, 1, "2026-06-05", "2026-07-02", cur=True),
    "UB4": rec(1, 20, 5, 3, 0, "2026-07-01", "2026-07-01"),
    "UB6": rec(0, 0, 0, 0, 0, "-", "-"),
    "UB5": rec(0, 0, 0, 0, 0, "-", "-"),
    "HA0": rec(4, 96, 34, 18, 4, "2026-05-10", "2026-07-08"),
    "HA1": rec(2, 44, 16, 9, 2, "2026-06-02", "2026-06-30"),
    "HA2": rec(0, 0, 0, 0, 0, "-", "-"),
    "TW3": rec(3, 70, 24, 12, 2, "2026-05-28", "2026-07-08", cur=True),
    "TW5": rec(1, 24, 9, 5, 0, "2026-06-22", "2026-06-22"),
    "TW4": rec(1, 20, 6, 4, 1, "2026-07-03", "2026-07-03"),
    "TW7": rec(0, 0, 0, 0, 0, "-", "-"),
    "W3":  rec(2, 38, 14, 7, 1, "2026-06-10", "2026-06-28"),
    "W5":  rec(1, 22, 8, 4, 1, "2026-06-20", "2026-06-20"),
    "W7":  rec(0, 0, 0, 0, 0, "-", "-"),
    "W13": rec(0, 0, 0, 0, 0, "-", "-"),
    "SL1": rec(1, 16, 0, 2, 0, "2026-07-07", "2026-07-07", boundary=False, expansion=True),
    "SL2": rec(0, 0, 0, 0, 0, "-", "-", boundary=False, expansion=True),
    # a few sectors
    "UB1 1": rec(2, 40, 16, 8, 1, "2026-06-01", "2026-07-02", cur=True),
    "UB1 2": rec(5, 96, 40, 20, 4, "2026-05-02", "2026-07-09", cur=True),
    "UB1 3": rec(1, 24, 9, 5, 1, "2026-06-20", "2026-06-20", cur=True),
    "UB2 4": rec(3, 55, 20, 9, 2, "2026-05-20", "2026-07-06", cur=True),
    "UB2 5": rec(2, 33, 12, 6, 1, "2026-06-02", "2026-06-30", cur=True),
    "HA0 1": rec(4, 60, 22, 12, 3, "2026-05-10", "2026-07-08"),
    "HA0 2": rec(2, 36, 12, 6, 1, "2026-06-05", "2026-06-30"),
    "TW3 1": rec(3, 44, 15, 8, 1, "2026-05-28", "2026-07-08", cur=True),
    "TW3 2": rec(1, 26, 9, 4, 1, "2026-06-22", "2026-06-22", cur=True),
}
with open(OUT, "w") as fh:
    json.dump(coverage, fh, indent=0)
print(f"wrote coverage_mock.json: {len(coverage)} coded entries "
      f"({sum(1 for v in coverage.values() if v['runs']>0)} covered)")
