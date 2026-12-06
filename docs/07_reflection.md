# Reflection (400-600 words)

## From first prompt to launch

My first prompt gave the assistant my facts, my contacts, the privacy limits and a style wish: a dark, bright "night" palette with no characters or references. The first output followed it, with a dark page and a moon behind my portrait. While checking screenshots I found that the moon was cut off at the edge of the hero block. I then asked for a more minimalist style instead. The result is a white page with near-black text, one blue accent and thin lines instead of cards. The page structure, the test markers and the three languages did not change, so the tests written for the first version still applied. The first prompt and the first usable output are saved in `docs/evidence/`.

The largest change was not visual. At the start I only had pages; by the end every requirement had an acceptance criterion, every criterion had a test, and the documents, diagrams and tests agreed with each other.

## What I verified

I ran 19 automated tests in Chromium: language switching on four pages, completeness of the 87 translation keys in three languages, no horizontal scroll at 375 px, alt text, title and description per language, no external requests, no private data in the files, and no console errors. I broke the site on purpose twice (removed an alt attribute, emptied a translation) to confirm that the tests really fail.

The agentic review gave six findings and seven decisions: three accepted, one corrected and three rejected. The accepted ones were real defects: with `localStorage` blocked the language was lost on every page, there was no Content-Security-Policy, and keyboard focus was lost after closing the menu. I wrote a failing test for each before the fix. One of my own tests (the menu focus test) passed on the unfixed code by accident, so I made it stricter. I rejected a full focus trap, an i18n library and a contact form because they cost more than they give for a four-page site.

<<HOSTED_RESULT: what you checked on the live InfinityFree site, on which devices, in which languages, and what you found>>

<<MANUAL_RESULT: who tested with you, what they were asked to do, and what you changed afterwards>>

## Remaining limitations

The Kazakh and Russian texts were drafted with AI assistance, and a native reader may find wording that sounds unnatural. Automated tests ran only in Chromium, so Firefox and Safari are not covered. The page text is inserted by JavaScript, so a visitor without JavaScript sees English only. A meta tag cannot set every security header, and I cannot change the server headers on free hosting. GitHub link checks could not run in the agent's sandbox, so I ran them myself. <<HOSTING_LIMITS: anything you observed about InfinityFree, or delete this>>

## Next improvement

The next step is to ask a Kazakh-speaking classmate to proofread the Kazakh text and to record the corrections in `ai/` as a new exchange. After that I would add a short project description page with real screenshots of my own projects.
