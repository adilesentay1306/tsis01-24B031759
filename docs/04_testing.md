# Testing, security and quality

## Automated checks

Script: `docs/evidence/automated/run_tests.py` (Python, Playwright, Chromium). It serves `src/` locally (or tests a URL passed as an argument) and writes `evidence/automated/results.json` (local run) or `results_hosted.json` (hosted run, numbered T-20 and up). `docs/evidence/automated/sync_csv.py` builds `tests.csv` from these files, so the table is never typed by hand.

Run on 2026-12-06 against the local copy. The first 16 tests were written with the first version and re-run after the minimalist redesign (16 of 16 PASS). The agentic review (`05_ai_review.md`) added T-17 to T-19; they failed first and passed after the fixes. Last local run: **18 of 19 PASS**. T-06 failed only because the sandbox where the agent ran the tests blocks every request to github.com (HTTP 403 for any client, also for a plain page request); it has to be re-run on the author's computer (see `06_deployment.md`). Every acceptance criterion AC-01 to AC-09 has at least one test.

| Test | AC | What it checks |
| --- | --- | --- |
| T-01, T-02 | AC-01 | 12 language switches, html lang, dictionary completeness |
| T-03 | AC-02 | Language kept after navigation and reload |
| T-04 | AC-03 | Intro, photo alt text in 3 languages, education |
| T-05 | AC-04 | 13 subjects, no grade-like text |
| T-06 | AC-05 | Project links attributes and HTTP 200 from the test machine |
| T-07 | AC-06 | Contact links, privacy section, no form fields |
| T-08 | AC-07 | Mobile menu opens and closes |
| T-09 | AC-08 | No horizontal scroll at 375 px (4 pages x 3 languages) |
| T-10 | AC-09 | Title and description per language, charset, viewport |
| T-11 | none | Alt text, one h1, landmarks, skip link |
| T-12 | none | No external requests, no http:// assets, no password field |
| T-13 | none | Privacy scan, photo EXIF |
| T-14 | none | Console errors and internal links |
| T-15, T-16 | none | Desktop layout, language buttons visible |
| T-17 | AC-02 | Language stays when `localStorage` is blocked (found by review) |
| T-18 | none | CSP meta tag on every page, no console errors (found by review) |
| T-19 | AC-07 | Escape closes the menu and focus returns to the menu button (found by review) |

To make sure the checks can fail, the site was deliberately broken twice (alt attribute removed, one translation emptied); T-04, T-11 and T-02 reported FAIL, and PASS returned after restoring the files.

Colour contrast was calculated with the WCAG formula: body text #111111 on white 18.9:1, muted text #5a5a5a 6.9:1, links #1a35ff 7.0:1, muted text on the light grey button hover 6.2:1. All are above the 4.5:1 AA minimum.

Limits: tests run only in Chromium, so browser compatibility (Firefox, Safari) is not covered automatically; it is covered only by whatever the manual tester used (see below).

## Manual user testing

Tester: the author (Adil Yessentay). Devices: a laptop and a phone. Languages tried: kk, ru, en.

Tasks done: find the education information, switch the language, open a project link, find the contact, open the menu on the phone.

Result: all tasks worked on the hosted site in all three languages. All four pages opened, the language was kept when moving between pages, the three GitHub links on the Study page and the contact links opened.

Problems found: none on the hosted site. Changes made afterwards: none.

Limit: this manual testing was done by the author only. A test with a second person has not been done yet, so the picture of how a new visitor uses the site is incomplete.

## Defects and corrections

| ID | Found by | Defect | Fix |
| --- | --- | --- | --- |
| DF-01 | Screenshot review during development, 2026-12-06 | In the first (night-sky) design the moon behind the portrait was cut off at the right edge of the hero block | Moved the moon inward in `src/css/style.css`. Superseded later the same day: the minimalist redesign removed the moon |

| DF-02 | Test T-17 (written from review finding R-01), 2026-12-06 | With `localStorage` blocked (private mode) the chosen language was lost on every page change and the site fell back to English | `app.js` now adds `?lang=` to internal links; T-17 passes |
| DF-03 | Test T-18 (review finding R-02) | No Content-Security-Policy on any page | Added a CSP meta tag (`default-src 'self'`) to the 4 pages; T-18 passes |
| DF-04 | Test T-19 (review finding R-03) | Escape closed the menu, but keyboard focus was left inside the hidden menu | `app.js` returns focus to the menu button; T-19 passes |
| DF-05 | Writing the tests, 2026-12-06 | The contact test had the author's email address typed into the script | Test now checks the link types (`t.me`, `mailto:`, `github.com`), not the address; fewer personal data in the test code |

More entries come from manual and deployed-site testing (see above).

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** the site uses only relative paths and `https://` external links (T-12). The hosted site must be opened through the HTTPS address of the InfinityFree subdomain; this is checked again in `06_deployment.md`.
- **Input validation:** the site has no inputs or forms. The only query parameter is `?lang=`, accepted only if it equals `kk`, `ru` or `en`; text is written with `textContent`, never `innerHTML`, so a crafted value cannot inject markup.
- **CSP:** every page has a Content-Security-Policy meta tag (`default-src 'self'`, images from the same origin only, no forms). Meta CSP cannot set `frame-ancestors`; InfinityFree headers are not under our control.
- **Secrets:** none in the repository; no API keys; FTP and hosting passwords are never saved in files.
- **Authentication:** not used (`has_auth: false`); a login without real access control would give no credit and is intentionally left out.
- **Graceful failure:** if JavaScript is off, English text is shown; if `localStorage` is blocked, the language is carried in the `?lang=` part of internal links (T-17); unknown keys leave the English fallback.
- **Backup:** source is in the public GitHub repository and also kept as a local copy / zip.
