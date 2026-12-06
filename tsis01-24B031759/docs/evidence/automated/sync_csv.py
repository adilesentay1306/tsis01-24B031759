#!/usr/bin/env python3
"""Build docs/tests.csv from the automated results (local run + optional hosted run)
and from docs/evidence/manual_tests.json (manual tests with another person, if the file exists).

Usage: python3 docs/evidence/automated/sync_csv.py
"""
import csv, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
A = os.path.join(ROOT, "docs", "evidence", "automated")
FIELDS = ["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "evidence", "fix"]
FIX = {}
fixfile = os.path.join(A, "fixes.json")
if os.path.exists(fixfile):
    FIX = json.load(open(fixfile, encoding="utf-8"))
rows = []
for name in ("results.json", "results_hosted.json", os.path.join("..", "manual_tests.json")):
    path = os.path.join(A, name)
    if os.path.exists(path):
        rows += json.load(open(path, encoding="utf-8"))
with open(os.path.join(ROOT, "docs", "tests.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for r in rows:
        r = {k: r.get(k, "") for k in FIELDS}
        r["fix"] = r["fix"] or FIX.get(r["test_id"], "")
        w.writerow(r)
print(f"{len(rows)} rows written, {sum(r['result'] == 'FAIL' for r in rows)} FAIL")
