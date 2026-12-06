# Content, privacy and ethics

## Content inventory (kk, ru, en)

All texts exist in the three languages in `src/js/i18n-data.js` (87 keys per language; checked by test T-02).

| Item | Page | Languages | Source / owner |
| --- | --- | --- | --- |
| Introduction text | Home | kk, ru, en | Written by AI from the author's facts, reviewed by the author |
| Portrait photo (+ alt text) | Home | alt in kk, ru, en | Photo of the author, supplied by him; photographer: <<PHOTOGRAPHER>> (see `LICENSES.md`) |
| Education: Daryn School (Karaganda), KBTU, Information Systems year 3 | Home | kk, ru, en | Author |
| 13 subject names and one-line descriptions | Study | kk, ru, en | Course names taken from the author's own course list; descriptions written generically |
| 3 project links | Study | kk, ru, en | Public GitHub repositories |
| Hobbies (sport, football, drawing), ICPC 2025 result, plans | Beyond class | kk, ru, en | Author |
| Telegram, email, GitHub links, privacy statement | Contact | kk, ru, en | Author |
| Favicon | all | n/a | Original SVG |

No certificates, third-party icons or external images are used.

## Public / private / omitted

| Detail | Class | Note |
| --- | --- | --- |
| Name, university, major, year | public | |
| High school (name and city) | public | Author agreed to show it |
| Portrait photo | public | Author's own photo, metadata removed |
| Course names (current and earlier) | public | Selection only |
| ICPC 2025 1/4 final, team WAIKA | public | |
| Hobbies and plans | public | |
| Telegram @aqecdl, KBTU email, GitHub profile | public | Chosen by the author as contact method |
| Grades, GPA, credits, transcript | omitted | Seen only as source for course names, never published |
| Student ID | omitted from the website | Appears only in repository name and submission files |
| Phone number, home address, documents, private photos | omitted | |
| Names of teammates | omitted | Only repository links are shown |

## Permissions

- Photo: the author is the person shown. The photographer is <<PHOTOGRAPHER>> and agreed to the publication.
- Teammates: no names or photos published. Linking to their public repositories only. The author should tell them about the link.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Area | Risk | Control |
| --- | --- | --- |
| Oversharing | Too much personal data on a public site | Classification above; test T-13 scans for ID, phone, GPA, address words and photo EXIF |
| Copyright | Reused photos or code | Only own photo, own SVG and own code; no libraries (see `LICENSES.md`) |
| False claims | Overstating achievements or course content | Achievement written exactly as given by the author ("1/4 final, team WAIKA"); course descriptions are short and generic; no skill levels or percentages |
| Bias in generated text | AI may add flattering or stereotyped wording, or awkward Kazakh/Russian | Neutral factual tone; author reviews each language; no invented details |
| Account security | Weak hosting or GitHub account | Use a unique password and two-step verification on InfinityFree and GitHub; no credentials in the repository; no login on the site |

## Contact method

Telegram handle, KBTU email and GitHub profile as plain links. There is no form, so the site collects and stores nothing.
