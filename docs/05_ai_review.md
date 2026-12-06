# AI workflow and agentic review

## Context given to the agent

For generation (exchange 02) the agent received: the assignment slides, the submission guide with the required repository structure, the course template, the student's facts and contacts, a screenshot of his course list (names only), his photo and his style and privacy preferences (`evidence/initial_prompt.md`). `AGENTS.md` holds the standing instructions for later sessions.

For the review (exchange 06) the agent received the requirements (`requirements.csv`), `AGENTS.md`, `03_design.md` and every file in `src/`. It reviewed against four topics: requirements, security, accessibility, maintainability. The full findings are in `ai/exchange-06.md`.

## Review findings

Each finding was checked by a test or by reading the code before a decision was made. Six findings led to seven decisions: 3 accepted, 1 corrected, 3 rejected.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | F1: keep the language in internal links, not only in `localStorage` | accepted | Real defect: with storage blocked (private mode) the site went back to English on every page, which breaks AC-02 | `src/js/app.js` (`applyLang`), test T-17 failed before and passed after |
| R-02 | F2: add a Content-Security-Policy meta tag | accepted | The site has no inline scripts or styles and no third-party requests, so a strict policy costs nothing and limits damage if a script is ever injected | 4 HTML pages, test T-18 failed before and passed after |
| R-03 | F3: return focus when the menu closes with Escape | accepted | Keyboard users lost their place: focus stayed on a link inside the hidden menu | `src/js/app.js`, test T-19 failed before and passed after |
| R-04 | F4: throw an error when a translation key is missing | corrected | An exception in `applyLang()` would stop the script and leave the page half-translated for every visitor. Changed to `console.warn` and the English text stays; completeness is checked at development time by test T-02 (87 keys x 3 languages) | `src/js/app.js`, tests T-02 and T-14 (no console errors in normal use) |
| R-05 | F3 (second half): full focus trap inside the open menu | rejected | The menu has only four links and closes on Escape; a trap adds code and can trap keyboard users if it has a bug. Returning focus (R-03) solves the real problem | Tested T-19; no code added |
| R-06 | F5: replace the dictionary with i18next and a build step | rejected | Three languages and 87 keys do not justify a dependency, build tooling and more files to explain at the demonstration; D-02 in `03_design.md` (no libraries) | `03_design.md` D-02; no code added |
| R-07 | F6: add a contact form with validation | rejected | A form needs a server script, spam protection and storage of visitors' personal data; Telegram and email links are enough and the privacy statement stays simple | `03_design.md` D-03, `02_content_privacy.md`; no code added |

## Remaining open points

- Translation quality (Kazakh and Russian were drafted with AI assistance) has to be read by the author; this is listed in `known_limitations`.
- Firefox and Safari were not tested automatically.
