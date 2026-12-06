---
id: 5
date: 2026-12-06
tool: claude.ai (web chat)
model: Claude Sonnet 5.5
stage: debugging
---
## Prompt summary
Same session as exchange 04: the three failing tests (T-17, T-18, T-19) had to be fixed.

## Exact prompt
Same request as in exchange 04 (finish the assignment). No separate debugging prompt was typed by the student; the agent debugged the failures it had just produced.

## Complete response
Summary written by the agent:

- T-17 failed because `app.js` took the language from `?lang=` or `localStorage`, but the navigation links had no `?lang=`. When storage is blocked the language was lost on the next page. Fix: `applyLang()` appends `?lang=<current>` to internal `*.html` links.
- T-18 failed because no page had a Content-Security-Policy. Fix: one meta tag on each of the four pages: `default-src 'self'; img-src 'self'; base-uri 'self'; form-action 'none'`. The site has no inline scripts or styles, so nothing broke.
- T-19 failed because after Escape the focus stayed on a link inside the hidden menu. Fix: Escape closes the menu only if open and calls `menuBtn.focus()`.
- After the first fix the old test T-03 timed out because it looked for `a[href="study.html"]`, but the link now ends with `?lang=ru`. The test selector was changed to `a[href^="study.html"]` (the test was too strict, not the code wrong).
- Result of the re-run: 18 of 19 PASS; only T-06 (GitHub 403 in the sandbox) is open.

## Output used
Changes in `src/js/app.js` and the four HTML files.

## Problems found
The `?lang=` fix changes every internal link, which also touched an old test (T-03).

## Changes made
`src/js/app.js`, `src/index.html`, `study.html`, `life.html`, `contact.html`, `docs/evidence/automated/run_tests.py`.

## Verification sources
Test results before (3 FAIL) and after (all PASS except T-06).
