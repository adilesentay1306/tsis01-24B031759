# Agent instructions

## Scope

Personal website of Adil Yessentay (KBTU, Information Systems). Static site in `src/`, three languages: `kk`, `ru`, `en`. Pages: `index.html`, `study.html`, `life.html`, `contact.html`. Requirements are in `docs/requirements.csv`.

## Commands

- Serve locally: `python3 -m http.server 8000 --directory src`
- Run checks: `python3 docs/evidence/automated/run_tests.py` (needs Playwright with Chromium; all tests must pass)
- After a test run: `python3 docs/evidence/automated/sync_csv.py` rebuilds `docs/tests.csv` (never edit it by hand).
- Before tagging: `python3 docs/evidence/automated/check_ready.py`.
- No build step, no package manager for the site itself.

## Conventions

- Plain HTML, CSS and JavaScript only. No frameworks, no CDN scripts, no external fonts, no tracking.
- All visible text lives in `src/js/i18n-data.js` under the keys `en`, `ru`, `kk`. HTML elements use `data-i18n="key"` and keep the English text as fallback; the two must stay identical.
- Every page needs: `<meta charset="utf-8">`, viewport meta, a title, `<html lang>`, KK/RU/EN buttons (`data-testid="lang-kk|ru|en"`), a menu button (`data-testid="menu"`) and `data-section` blocks: `intro`, `education`, `subjects`, `projects`, `activities`, `plans`, `contact`, `privacy`.
- Every image has `alt` text in all languages. Keep the minimalist style: white background, one accent colour, thin lines, no decorative animation. Colours are CSS variables in `:root`. Keep the 720 px breakpoint behaviour.
- Never publish: phone number, home address, grades, documents, student ID. Never commit secrets or logins.
- Every page keeps the Content-Security-Policy meta tag (`default-src 'self'`); do not add inline scripts, inline styles or external resources. Internal links get `?lang=` from `app.js`, so keep them as plain `page.html` in the HTML.
- Only `https://` URLs. External links use `target="_blank" rel="noopener noreferrer"`.
- Commit messages: short and meaningful, one topic per commit.

## Acceptance criteria

See `AC-01` to `AC-09` in `docs/requirements.csv`. In short: language switching works on every page and updates `html lang`, title and description; language is remembered; no horizontal scroll at 375 px; images have alt text; no grades or private data; project links are safe; automated checks pass.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
