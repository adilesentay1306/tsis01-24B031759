# Requirements baseline

Working source for the full list: `requirements.csv` (10 FR, 7 NFR, 8 US, 9 AC).

## Target audience

- Recruiters and internship teams who want a quick picture of Adil: studies, skills, projects, contacts.
- KBTU classmates and teachers who want to see his courses and projects.
- Visitors who read Kazakh, Russian or English.

## User goals

- Understand in one screen who Adil is and what he studies.
- Read everything in the language they prefer and keep it when moving between pages.
- Open the code of his projects and contact him easily, on a phone or a laptop.

## Scope

Four pages (Home, Study, Beyond class, Contact), three languages, responsive layout, accessible navigation, photo, project links, short privacy statement, a minimalist visual style (white page, one accent colour, no decorative animation).

## Constraints

- Free hosting only (InfinityFree, free subdomain, HTTPS). No purchases.
- Static files: HTML, CSS, JavaScript. No server code is needed.
- Work is individual and deadline is 6 December 2026, 23:59 (UTC+5).
- Only truthful information that the author is comfortable publishing.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Private data published by mistake (grades, ID) | medium | high | Privacy scan test T-13; classification in `02_content_privacy.md` |
| RK-02 | Wrong or awkward Kazakh/Russian text from AI | medium | medium | Author reviews all texts; same keys in all languages checked by T-02 |
| RK-03 | Hosting problems (HTTPS, file paths, case-sensitive names) | medium | high | Relative paths only; test the deployed site with the same script |
| RK-04 | Another site looks very similar | low | high | Own palette, own layout, own copy |
| RK-05 | Linked GitHub repositories become private or move | low | low | Link check T-06 repeated after deployment |

## Exclusions

Login and private area, contact form, database, blog, comments, analytics, cookies banner, additional languages, any publication of grades or documents.

## Backlog and iterations

| Priority | Item | Requirement | Iteration |
| --- | --- | --- | --- |
| 1 | Page skeleton, header, footer, three-language switching | FR-01, FR-02, NFR-07 | 1 |
| 2 | Home page with intro, photo, education | FR-03, FR-04 | 1 |
| 3 | Subjects and projects | FR-05, FR-06 | 1 |
| 4 | Responsive layout and privacy rules | NFR-01, NFR-03, NFR-04 | 1 |
| 5 | Hobbies, achievements, plans | FR-07 | 2 |
| 6 | Contact page and privacy statement | FR-08 | 2 |
| 7 | Title/meta per language, mobile menu | FR-09, FR-10 | 2 |
| 8 | Accessibility, performance, maintainability checks | NFR-02, NFR-05, NFR-06 | 2 |
| 9 | Review, manual testing, deployment | all | 2 |

**Iteration 1:** structure, content and language switching. **Iteration 2:** remaining pages, accessibility, tests, review and launch.

### Changes after supervision checkpoints

Recorded in `08_checkpoints.md` by the student after each real checkpoint.
