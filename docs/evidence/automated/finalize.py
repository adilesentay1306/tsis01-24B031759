#!/usr/bin/env python3
"""Fill the values that only the author knows into the submission files.

Usage: python3 docs/evidence/automated/finalize.py --site-url https://YOUR.freedev.app --vibe-url https://claude.ai/chat/... [--date 2026-12-06]
Writes site_url and vibe_project_url into submission.json, submission/02_Source.txt, submission/04_Demo.txt
and the <<SITE_URL>> / <<LAUNCH_DATE>> markers in docs/06_deployment.md.
"""
import argparse, json, os, re, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
ap = argparse.ArgumentParser()
ap.add_argument("--site-url", required=True)
ap.add_argument("--vibe-url", required=True)
ap.add_argument("--date", default=datetime.date.today().isoformat())
a = ap.parse_args()
for u in (a.site_url, a.vibe_url):
    if not u.startswith("https://"):
        raise SystemExit(f"Not an https URL: {u}")
site = a.site_url.rstrip("/")

def edit(rel, fn):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8", newline="\n").write(fn(s))

def sj(s):
    d = json.loads(s)
    d["site_url"] = site
    d["vibe_project_url"] = a.vibe_url
    return json.dumps(d, indent=2, ensure_ascii=False) + "\n"
edit("submission.json", sj)
edit("submission/02_Source.txt", lambda s: re.sub(r"Vibe platform project: .*", "Vibe platform project: " + a.vibe_url, s))
edit("submission/04_Demo.txt", lambda s: re.sub(r"URL: .*", "URL: " + site, s, count=1))
edit("docs/06_deployment.md", lambda s: s.replace("<<SITE_URL>>", site).replace("<<LAUNCH_DATE>>", a.date).replace("<SITE_URL>", site))
print("done")
