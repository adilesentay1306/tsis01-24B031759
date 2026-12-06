---
id: 6
date: 2026-12-06
tool: claude.ai (web chat)
model: Claude Sonnet 5.5
stage: review
---
## Prompt summary
Agentic code review of `src/` against the requirements, security, accessibility and maintainability, as Task #07 requires. Same session as exchanges 04 and 05.

## Exact prompt
Same request as in exchange 04 (finish the assignment). The student did not type a separate review prompt; the agent did the review because the assignment requires one. Context available to the agent: the requirements (`docs/requirements.csv`), `AGENTS.md`, `docs/03_design.md`, and all files in `src/` (4 HTML pages, `css/style.css`, `js/app.js`, `js/i18n-data.js`).

## Complete response
Findings of the review (written by the agent):

**F1, medium, requirements (AC-02).** The language is kept only in `localStorage`. With storage blocked, every page change resets the site to English. Suggestion: add the language to internal links.

**F2, medium, security.** No Content-Security-Policy. The site has no inline code, so a strict CSP is cheap. Suggestion: add a CSP meta tag.

**F3, low, accessibility.** Escape closes the mobile menu but focus is not returned. Suggestion: add a full focus trap inside the open menu and return focus on close.

**F4, low, maintainability.** A missing translation key is silently ignored in `applyLang()`. Suggestion: throw an error when a key is missing.

**F5, low, maintainability.** The hand-written dictionary could be replaced with an i18n library (i18next) and a build step.

**F6, low, requirements.** A contact form with validation would give a more direct contact method.

Checked and found fine: all images have `alt`; one `<h1>` per page; landmarks and skip link; colour contrast (calculated 6.9:1 to 18.9:1); no external requests; no `innerHTML` (text set with `textContent`); no secrets in files; `target="_blank"` links have `rel="noopener noreferrer"`.

Not covered by this review: Firefox and Safari behaviour, translation quality (needs a native reader), the hosted site.

## Output used
F1, F2 and F3 (F3 only partly), F4 (changed), see `docs/05_ai_review.md` for decisions and reasons.

## Problems found
The review text is the agent's own; every finding was checked against the code and with a test (T-17, T-18, T-19). F3's focus trap and F4's `throw` were judged too much for this site.

## Changes made
See `docs/05_ai_review.md` and exchange 05.

## Verification sources
Tests T-17 to T-19 failing before and passing after the fixes; WCAG contrast calculation; reading `src/js/app.js` and the HTML files.
