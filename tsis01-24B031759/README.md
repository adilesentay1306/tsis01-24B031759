# TSIS #01 personal website: Adil Yessentay

## Student

- Name: Adil Yessentay, Student ID: 24B031759, group: Tue, 13 - 16
- Information Systems, year 3, KBTU
- Built through a documented vibe-coding workflow with **Claude (claude.ai)**; every file was reviewed by the author.

## Links

- Website (HTTPS): see `submission.json` (`site_url`)
- Repository: https://github.com/adilesentay1306/tsis01-24B031759
- Release tag: `v1.0`

## Scope

A static personal website in Kazakh, Russian and English with four pages: Home (intro, education), Study (subjects, projects), Beyond class (hobbies, achievements, plans) and Contact (links, privacy). Works on desktop and mobile. No login, no forms, no cookies, no analytics, no third-party code.

Not included: authentication, contact form, grades, phone number, address, documents.

## How to run

The site is plain HTML, CSS and JavaScript. No build step.

```
# open locally
python3 -m http.server 8000 --directory src      # then visit http://localhost:8000

# automated checks (needs: pip install playwright && playwright install chromium)
python3 docs/evidence/automated/run_tests.py
python3 docs/evidence/automated/run_tests.py https://YOUR-SITE      # test the deployed site (rows T-20 and up)
python3 docs/evidence/automated/sync_csv.py                         # rebuild docs/tests.csv from the results
python3 docs/evidence/automated/check_ready.py                      # check the repository before tagging v1.0
```

Deploy: upload the **contents** of `src/` into `htdocs/` of the InfinityFree account (File Manager or FTP) and open the HTTPS address.

## Repository map

| Path | Content |
| --- | --- |
| `src/` | Website files (as uploaded to htdocs). `js/i18n-data.js` holds all texts in kk/ru/en |
| `docs/` | 01 to 08 documents, `requirements.csv`, `tests.csv`, diagrams, evidence |
| `ai/` | Saved AI exchanges |
| `submission/` | Files for the submission package |
| `AGENTS.md` | Instructions for AI coding agents |
| `LICENSES.md` | Sources and licenses |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
