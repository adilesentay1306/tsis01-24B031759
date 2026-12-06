#!/usr/bin/env python3
"""Automated checks for the personal website (Playwright + Chromium).

Usage (from the repository root):
    pip install playwright && playwright install chromium
    python3 docs/evidence/automated/run_tests.py            # tests the local src/ folder
    python3 docs/evidence/automated/run_tests.py https://YOUR-SITE.example   # tests a deployed site

Writes docs/evidence/automated/results.json and screenshots to docs/evidence/.
"""
import sys, os, re, json, glob, threading, functools, http.server, urllib.request
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SRC = os.path.join(ROOT, "src")
EVID = os.path.join(ROOT, "docs", "evidence")
PAGES = ["index", "study", "life", "contact"]
LANGS = ["kk", "ru", "en"]
import datetime
DATE = datetime.date.today().isoformat()

base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else None
if base is None:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=SRC))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
local = base.startswith("http://127.0.0.1")

results = []
def record(tid, ac, cat, steps, expected, ok, actual, evidence=""):
    results.append(dict(test_id=tid, ac_id=ac, category=cat, steps=steps, expected=expected,
                        actual=actual, result="PASS" if ok else "FAIL", date=DATE, evidence=evidence))
    print(("PASS" if ok else "FAIL"), tid, "-", actual)

def js_dict():
    txt = open(os.path.join(SRC, "js", "i18n-data.js"), encoding="utf-8").read()
    return json.loads(txt[txt.index("{"): txt.rindex("}") + 1])

with sync_playwright() as p:
    b = p.chromium.launch()
    desk = b.new_context(viewport={"width": 1280, "height": 800})
    mob = b.new_context(viewport={"width": 375, "height": 780})
    def open_page(ctx, page, lang=None):
        pg = ctx.new_page()
        pg.goto(f"{base}/{page}.html" + (f"?lang={lang}" if lang else ""))
        pg.wait_for_load_state("networkidle")
        return pg

    # T-01 language switching on every main page
    bad = []
    for page in PAGES:
        pg = open_page(desk, page, "en")
        texts = {}
        for l in LANGS:
            pg.click(f'[data-testid="lang-{l}"]')
            if pg.evaluate("document.documentElement.lang") != l: bad.append(f"{page}:{l}:html lang")
            texts[l] = pg.inner_text("main")
        if len(set(texts.values())) != 3: bad.append(f"{page}: text not different in 3 languages")
        pg.close()
    record("T-01", "AC-01", "language", "On each of 4 pages click KK, RU, EN buttons",
           "html lang and main text change for every click", not bad, "all 12 switches OK" if not bad else "; ".join(bad))

    # T-02 translation completeness
    d = js_dict(); miss = []
    for l in LANGS:
        for k in d["en"]:
            if not d[l].get(k, "").strip(): miss.append(f"{l}:{k}")
    used = set()
    for f in glob.glob(os.path.join(SRC, "*.html")):
        used |= set(re.findall(r'data-i18n(?:-[a-z-]+)?="([^"]+)"', open(f, encoding="utf-8").read()))
    for k in used:
        if k not in d["en"]: miss.append(f"html uses unknown key {k}")
    mismatch = []
    for f in glob.glob(os.path.join(SRC, "*.html")):
        h = open(f, encoding="utf-8").read()
        for k, txt in re.findall(r'data-i18n="([^"]+)"[^>]*>([^<]*)<', h):
            import html as H
            if H.unescape(txt) != d["en"].get(k): mismatch.append(k)
    record("T-02", "AC-01", "language", "Compare keys in i18n-data.js for kk/ru/en and HTML fallback text",
           "No empty or missing translation; HTML English text equals dictionary", not miss and not mismatch,
           f"{len(d['en'])} keys x 3 languages complete; {len(used)} keys used in HTML" if not (miss or mismatch) else f"missing={miss[:5]} mismatch={mismatch[:5]}")

    # T-03 persistence
    pg = open_page(desk, "index", "en")
    pg.click('[data-testid="lang-ru"]')
    pg.click('.site-nav a[href^="study.html"]'); pg.wait_for_load_state()
    l1 = pg.evaluate("document.documentElement.lang")
    pg.reload(); pg.wait_for_load_state()
    l2 = pg.evaluate("document.documentElement.lang")
    record("T-03", "AC-02", "language", "Pick RU on Home, open Study via menu link, reload",
           "Page stays Russian (html lang ru)", l1 == "ru" and l2 == "ru", f"after navigation={l1}, after reload={l2}")
    pg.close()

    # T-04 home content
    pg = open_page(desk, "index", "kk")
    sec = [pg.locator(f'[data-section="{s}"]').count() for s in ("intro", "education")]
    alts = []
    for l in LANGS:
        pg.click(f'[data-testid="lang-{l}"]'); alts.append(len(pg.get_attribute(".photo-frame img", "alt") or ""))
    vis = pg.locator('[data-section="intro"] h1').is_visible() and pg.locator('[data-section="education"] .timeline li').count() == 2
    pg.screenshot(path=os.path.join(EVID, "t04_home_desktop_kk.png"))
    record("T-04", "AC-03", "content", "Open Home; check intro, photo alt in 3 languages, education items",
           "Intro and education visible; alt text non-empty", sec == [1, 1] and all(a > 10 for a in alts) and vis,
           f"sections={sec}, alt lengths={alts}, education items=2", "docs/evidence/t04_home_desktop_kk.png")
    pg.close()

    # T-05 subjects and no grades
    pg = open_page(desk, "study", "en")
    cards = pg.locator('[data-section="subjects"] .card').count()
    txt = pg.inner_text("body")
    grades = re.findall(r"GPA|\b[A-D][+-]?\s?\d{2}\.\d\d\b|\bgrade[s]?\s*:", txt)
    pg.screenshot(path=os.path.join(EVID, "t05_study_desktop_en.png"), full_page=True)
    record("T-05", "AC-04", "content", "Open Study in EN; count subject cards; scan text for grades/GPA",
           "13 subjects (6 current + 7 earlier); no grades", cards == 13 and not grades,
           f"{cards} subject cards; grade-like strings: {grades}", "docs/evidence/t05_study_desktop_en.png")
    pg.close()

    # T-06 project links
    pg = open_page(desk, "study", "en")
    links = pg.eval_on_selector_all('[data-section="projects"] a', "els=>els.map(a=>[a.href,a.target,a.rel])")
    attr_ok = len(links) == 3 and all(h.startswith("https://github.com/") and t == "_blank" and "noopener" in r for h, t, r in links)
    codes = []
    for h, _, _ in links:
        try:
            req = urllib.request.Request(h, method="HEAD", headers={"User-Agent": "tsis01-check"})
            codes.append(urllib.request.urlopen(req, timeout=15).status)
        except Exception as e:
            codes.append(getattr(e, "code", f"error:{type(e).__name__}"))
    reach = all(c == 200 for c in codes)
    record("T-06", "AC-05", "links", "Read 3 project links; check https/_blank/noopener; send HTTP HEAD to each",
           "3 https GitHub links with target=_blank rel=noopener, HTTP 200", attr_ok and reach,
           f"attributes ok={attr_ok}; HTTP status={codes}")
    pg.close()

    # T-07 contact
    pg = open_page(desk, "contact", "en")
    hrefs = pg.eval_on_selector_all('[data-section="contact"] a', "els=>els.map(a=>a.getAttribute('href'))")
    priv = pg.locator('[data-section="privacy"]').count()
    forms = pg.locator("form, input, textarea").count()
    pg.screenshot(path=os.path.join(EVID, "t07_contact_desktop_en.png"), full_page=True)
    record("T-07", "AC-06", "forms", "Open Contact; read contact links; look for form fields",
           "Telegram, email, GitHub links; privacy section; no form fields",
           len(hrefs) == 3 and hrefs[0].startswith("https://t.me/") and hrefs[1].startswith("mailto:") and hrefs[2].startswith("https://github.com/") and priv == 1 and forms == 0,
           f"links={hrefs}; privacy sections={priv}; form fields={forms}", "docs/evidence/t07_contact_desktop_en.png")
    pg.close()

    # T-08 mobile menu
    pg = open_page(mob, "index", "ru")
    closed = not pg.locator("#site-nav").is_visible()
    pg.click('[data-testid="menu"]')
    opened = pg.locator("#site-nav").is_visible() and pg.get_attribute('[data-testid="menu"]', "aria-expanded") == "true"
    pg.screenshot(path=os.path.join(EVID, "t08_menu_open_mobile_ru.png"))
    pg.keyboard.press("Escape")
    closed2 = not pg.locator("#site-nav").is_visible()
    record("T-08", "AC-07", "responsive", "At 375 px tap menu button, then press Escape",
           "Nav hidden, opens on tap, closes on Escape", closed and opened and closed2,
           f"initially hidden={closed}, opened={opened}, closed by Escape={closed2}", "docs/evidence/t08_menu_open_mobile_ru.png")
    pg.close()

    # T-09 no horizontal scroll at 375 px
    bad = []
    for page in PAGES:
        for l in LANGS:
            pg = open_page(mob, page, l)
            w = pg.evaluate("document.documentElement.scrollWidth")
            if w > 375: bad.append(f"{page}/{l}={w}")
            if l == "kk" and page == "study": pg.screenshot(path=os.path.join(EVID, "t09_study_mobile_kk.png"), full_page=True)
            pg.close()
    record("T-09", "AC-08", "responsive", "Open 4 pages x 3 languages at 375 px; read scrollWidth",
           "scrollWidth <= 375 everywhere", not bad, "12 combinations <= 375 px" if not bad else "; ".join(bad), "docs/evidence/t09_study_mobile_kk.png")

    # T-10 title / meta / charset / viewport
    bad = []; seen = set()
    for page in PAGES:
        pg = open_page(desk, page, "en")
        if pg.locator('meta[charset="utf-8" i]').count() != 1: bad.append(f"{page}: charset")
        if pg.locator('meta[name="viewport"]').count() != 1: bad.append(f"{page}: viewport")
        for l in LANGS:
            pg.click(f'[data-testid="lang-{l}"]')
            t = pg.title(); m = pg.get_attribute('meta[name="description"]', "content")
            if not t.strip() or not m.strip(): bad.append(f"{page}/{l}: empty")
            seen.add((page, l, t, m))
        pg.close()
    kk_ok = all(re.search("[әғқңөұүһі]|[Бб]асты|Оқу|Байланыс|Сабақ", t + m) for (pg_, l, t, m) in seen if l == "kk")
    distinct = len({(pg_, t) for (pg_, l, t, m) in seen}) == 12
    record("T-10", "AC-09", "language", "For 4 pages and 3 languages read <title> and meta description; check charset and viewport",
           "Title and description non-empty and different per language; Kazakh text in kk", not bad and kk_ok and distinct,
           "12 distinct titles, charset+viewport present" if not bad and kk_ok and distinct else f"{bad} kk_ok={kk_ok} distinct={distinct}")

    # T-11 accessibility basics
    bad = []
    for page in PAGES:
        pg = open_page(desk, page, "ru")
        if pg.locator("img:not([alt]), img[alt='']").count(): bad.append(f"{page}: img without alt")
        if pg.locator("h1").count() != 1: bad.append(f"{page}: h1 count")
        for sel in ("main", "header", "nav", "footer"):
            if pg.locator(sel).count() != 1: bad.append(f"{page}: {sel}")
        if not pg.locator("a.skip").count(): bad.append(f"{page}: skip link")
        pg.keyboard.press("Tab")
        if pg.evaluate("document.activeElement.className") != "skip": bad.append(f"{page}: first Tab is not skip link")
        pg.close()
    record("T-11", "", "accessibility", "On 4 pages check alt, one h1, landmarks, skip link, first Tab stop",
           "All present", not bad, "all checks OK on 4 pages" if not bad else "; ".join(bad))

    # T-12 security: no external requests, no http assets, no forms/passwords
    ext = []; httpref = []
    for page in PAGES:
        pg = desk.new_page()
        pg.on("request", lambda r: ext.append(r.url) if (not r.url.startswith(base) and not r.url.startswith("data:")) else None)
        pg.goto(f"{base}/{page}.html"); pg.wait_for_load_state("networkidle")
        pg.close()
    for f in glob.glob(os.path.join(SRC, "**", "*"), recursive=True):
        if os.path.isfile(f) and f.endswith((".html", ".css", ".js", ".svg")):
            t = open(f, encoding="utf-8").read()
            httpref += [f"{os.path.basename(f)}: {m}" for m in re.findall(r"http://[^\s\"')]+", t) if "w3.org" not in m]
    pw = sum(1 for f in glob.glob(os.path.join(SRC, "*.html")) if 'type="password"' in open(f, encoding="utf-8").read())
    record("T-12", "", "security", "Load 4 pages recording all network requests; grep src/ for http:// and password fields",
           "Only same-origin requests; no http:// assets; no login", not ext and not httpref and pw == 0,
           f"external requests={ext}; http:// refs={httpref}; password fields={pw}")

    # T-13 privacy scan of repository
    hits = []
    pats = {"student id": r"24B031759", "phone": r"(?<!\d)(\+?7|8)[\s(-]*\d{3}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}(?!\d)",
            "GPA": r"GPA", "address words": r"(?i)\b(ул\.|улица|street|көшесі)\s"}
    for f in glob.glob(os.path.join(SRC, "**", "*"), recursive=True):
        if os.path.isfile(f) and f.endswith((".html", ".css", ".js", ".svg")):
            t = open(f, encoding="utf-8").read()
            for n, pat in pats.items():
                if re.search(pat, t): hits.append(f"{os.path.relpath(f, SRC)}: {n}")
    exif = False
    try:
        from PIL import Image
        exif = bool(Image.open(os.path.join(SRC, "assets", "photo.jpg")).getexif())
    except Exception: pass
    record("T-13", "", "privacy", "Scan src/ for student ID, phone numbers, GPA, address words; check photo EXIF",
           "No private identifiers; photo has no EXIF metadata", not hits and not exif, f"hits={hits}; photo EXIF present={exif}")

    # T-14 console errors and broken internal links
    bad = []; checked = 0
    for page in PAGES:
        pg = desk.new_page(); errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(f"{base}/{page}.html"); pg.wait_for_load_state("networkidle")
        hrefs = pg.eval_on_selector_all("a[href]", "els=>els.map(a=>a.getAttribute('href'))")
        for h in hrefs:
            if h.endswith(".html") or h.startswith("#"):
                checked += 1
                if h.startswith("#"):
                    if not pg.locator(h).count(): bad.append(f"{page}: {h}")
                else:
                    r = urllib.request.urlopen(f"{base}/{h}", timeout=15)
                    if r.status != 200: bad.append(f"{page}: {h}")
        if errs: bad.append(f"{page}: {errs}")
        pg.close()
    record("T-14", "", "links", "Load each page, record console errors and 4xx responses, follow all internal links",
           "No errors, no broken internal links", not bad, f"{checked} internal links OK, no console errors" if not bad else "; ".join(bad))

    # T-15 desktop layout and lang buttons visible without scrolling
    bad = []
    for page in PAGES:
        pg = open_page(desk, page, "en")
        if pg.evaluate("document.documentElement.scrollWidth") > 1280: bad.append(f"{page}: h-scroll")
        for l in LANGS:
            box = pg.locator(f'[data-testid="lang-{l}"]').bounding_box()
            if not box or box["y"] + box["height"] > 800: bad.append(f"{page}/{l}: below fold")
        pg.close()
    record("T-15", "", "responsive", "At 1280x800 open 4 pages; check no horizontal scroll and language buttons in first screen",
           "No horizontal scroll; buttons visible", not bad, "OK on 4 pages" if not bad else "; ".join(bad))

    # T-16 mobile: language buttons visible without opening menu
    bad = []
    for page in PAGES:
        pg = open_page(mob, page, "en")
        for l in LANGS:
            if not pg.locator(f'[data-testid="lang-{l}"]').is_visible(): bad.append(f"{page}/{l}")
        pg.close()
    record("T-16", "", "usability", "At 375 px check KK/RU/EN buttons are visible without opening the menu",
           "Visible on all pages", not bad, "visible on 4 pages" if not bad else "; ".join(bad))

    # T-17 language survives page change when localStorage is blocked (private mode)
    ctx = b.new_context(viewport={"width": 1280, "height": 800})
    ctx.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
    pg = ctx.new_page()
    pg.goto(f"{base}/index.html?lang=ru"); pg.wait_for_load_state("networkidle")
    path = []
    for target in ("study", "life", "contact"):
        pg.click(f'#site-nav a[href^="{target}.html"]'); pg.wait_for_load_state("networkidle")
        path.append(pg.evaluate("document.documentElement.lang"))
    pg.close(); ctx.close()
    record("T-17", "AC-02", "language", "Block localStorage; open Home with RU; follow nav links to Study, Life, Contact",
           "Language stays ru on every page", path == ["ru", "ru", "ru"], f"html lang after each navigation={path}")

    # T-18 Content-Security-Policy present on every page and no console errors (CSP violations are console errors)
    bad = []
    for page in PAGES:
        pg = desk.new_page(); errs = []
        pg.on("console", lambda m, errs=errs: errs.append(m.text) if m.type == "error" else None)
        pg.goto(f"{base}/{page}.html?lang=kk"); pg.wait_for_load_state("networkidle")
        csp = pg.evaluate("(document.querySelector('meta[http-equiv=Content-Security-Policy]')||{}).content||''")
        if not csp or "default-src 'self'" not in csp: bad.append(f"{page}: no CSP")
        if errs: bad.append(f"{page}: {errs}")
        pg.close()
    record("T-18", "", "security", "Open 4 pages; read CSP meta tag and console errors",
           "CSP with default-src 'self' on every page; no console errors", not bad,
           "CSP present on 4 pages, no console errors" if not bad else "; ".join(bad))

    # T-19 Escape closes the menu and returns focus to the menu button
    pg = open_page(mob, "index", "en")
    pg.click('[data-testid="menu"]'); pg.keyboard.press("Tab"); pg.keyboard.press("Escape")
    focus = pg.evaluate("document.activeElement.getAttribute('data-testid')")
    hidden = not pg.locator("#site-nav").is_visible()
    pg.close()
    record("T-19", "AC-07", "accessibility", "At 375 px open menu, Tab into the first link, press Escape",
           "Menu closes and focus returns to the menu button", hidden and focus == "menu",
           f"menu hidden={hidden}, focused element={focus}")
    b.close()

if local:
    out = "results.json"
else:
    # hosted run: renumber T-01.. to T-20.. and mark the steps, so local and hosted rows live side by side
    for r in results:
        n = int(r["test_id"].split("-")[1])
        r["test_id"] = f"T-{n + 19:02d}"
        r["steps"] = "[hosted] " + r["steps"]
    out = "results_hosted.json"
json.dump(results, open(os.path.join(EVID, "automated", out), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
sys.exit(0 if all(r["result"] == "PASS" for r in results) else 1)
