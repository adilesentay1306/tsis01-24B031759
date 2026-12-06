# Reflection (400-600 words)

## From first prompt to launch

My first prompt gave the assistant my facts, my contacts, the privacy limits and a style wish: a dark, bright "night" palette with no characters or references. The first output followed it, with a dark page and a moon behind my portrait. While checking screenshots I found that the moon was cut off at the edge of the hero block. I then asked for a more minimalist style instead. The result is a white page with near-black text, one blue accent and thin lines instead of cards. The page structure, the test markers and the three languages did not change, so the tests written for the first version still applied. The first prompt and the first usable output are saved in `docs/evidence/`.

The largest change was not visual. At the start I only had pages; by the end every requirement had an acceptance criterion, every criterion had a test, and the documents, diagrams and tests agreed with each other.

## What I verified

The AI assistant ran 19 automated tests in Chromium on a local copy of the site: language switching on four pages, completeness of the translation keys in three languages, no horizontal scroll at 375 px, alt text, title and description per language, no external requests and no console errors. To check that the tests can fail, it broke the site on purpose twice (removed an alt attribute, emptied a translation), and the tests reported FAIL until the files were restored.

The agentic review gave three accepted suggestions, one corrected and three rejected. The accepted ones were real defects: with `localStorage` blocked the language was lost on every page, there was no Content-Security-Policy, and keyboard focus was lost after closing the menu. A failing test was written for each before the fix. A full focus trap, an i18n library and a contact form were rejected because they cost more than they give for a four-page site.

After the upload I opened the live site on InfinityFree over HTTPS on a laptop and on a phone, in Kazakh, Russian and English, and checked all four pages, the language buttons, the menu and the links to GitHub. Everything worked. I did not run the automated script on the hosted site because Python was not installed on my computer, so the hosted checks were done by hand. The GitHub link test could not run in the assistant's sandbox, so I opened those links myself.

I did the manual testing alone and did not find problems, so I did not change anything afterwards. I did not have time to test with a second person, so I cannot say how a new visitor would use the site.

## Remaining limitations

The Kazakh and Russian texts were drafted with AI assistance, and a native reader may find wording that sounds unnatural. Automated tests ran only in Chromium, so Firefox and Safari are not covered. The page text is inserted by JavaScript, so a visitor without JavaScript sees English only. On the free hosting I cannot set server headers, and the first visit may show a browser check page.

## Next improvement

The next step is to ask a Kazakh-speaking classmate to proofread the Kazakh text and to record the corrections in `ai/` as a new exchange.