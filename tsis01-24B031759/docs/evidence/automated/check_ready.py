#!/usr/bin/env python3
"""Checks that the repository is ready for the tag v1.0. Run from anywhere: python3 docs/evidence/automated/check_ready.py"""
import os, re, json, csv, glob, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
bad = []
def need(cond, msg):
    if not cond: bad.append(msg)
skip = {"run_tests.py", "check_ready.py", "finalize.py", "sync_csv.py"}
for dp, dn, fn in os.walk(ROOT):
    if ".git" in dp.split(os.sep): continue
    for f in fn:
        if f in skip or not f.endswith((".md", ".txt", ".json", ".csv", ".html", ".js", ".css")): continue
        t = open(os.path.join(dp, f), encoding="utf-8").read()
        for m in re.findall(r"<<[A-Z_0-9]+", t):
            bad.append(f"unfilled marker {m}... in {os.path.relpath(os.path.join(dp, f), ROOT)}")
sub = json.load(open(os.path.join(ROOT, "submission.json"), encoding="utf-8"))
need(re.fullmatch(r"\d{2}[A-Z]\d{6}", sub["student_id"]), "student_id format")
need(sub["group"] in ("Tue, 13 - 16", "Tue, 16 - 19", "Thu, 14 - 17"), "group value")
need(sub["site_url"].startswith("https://") and len(sub["site_url"]) > 10, "site_url not filled")
need(sub["repo_url"].startswith("https://github.com/") and sub["repo_url"].endswith(sub["student_id"]), "repo_url")
need(sub["vibe_project_url"].startswith("https://") and len(sub["vibe_project_url"]) > 10, "vibe_project_url not filled")
need(sub["release_tag"] == "v1.0" and sub["languages"] == ["kk", "ru", "en"], "release_tag/languages")
refl = open(os.path.join(ROOT, "docs/07_reflection.md"), encoding="utf-8").read()
body = re.sub(r"^#.*$", "", refl, flags=re.M)
n = len(re.findall(r"\w+", body))
need(400 <= n <= 600, f"reflection has {n} words, needs 400-600")
need(len(glob.glob(os.path.join(ROOT, "ai/exchange-*.md"))) >= 6, "fewer than 6 AI exchanges")
rows = list(csv.DictReader(open(os.path.join(ROOT, "docs/tests.csv"), encoding="utf-8")))
need(len(rows) >= 12, "fewer than 12 tests")
fails = [r["test_id"] for r in rows if r["result"] == "FAIL"]
if fails: print("NOTE: tests with FAIL (allowed, but explain them in 04_testing.md):", fails)
for f in ["01_Report.pdf", "02_Source.txt", "03_AI_Evidence.pdf", "04_Demo.txt", "05_presentation.pptx"]:
    need(os.path.exists(os.path.join(ROOT, "submission", f)), f"submission/{f} missing")
rev = open(os.path.join(ROOT, "docs/05_ai_review.md"), encoding="utf-8").read()
for d, k in (("accepted", 3), ("corrected", 1), ("rejected", 1)):
    need(len(re.findall(r"\| " + d + r" \|", rev)) >= k, f"05_ai_review: need {k} {d}")
print("\n".join(bad) if bad else "READY: all checks passed")
sys.exit(1 if bad else 0)
