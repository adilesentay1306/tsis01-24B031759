---
id: 4
date: 2026-12-06
tool: claude.ai (web chat)
model: Claude Sonnet 5.5
stage: testing
---
## Prompt summary
In a new session the student attached the teacher's materials, the template and the repository zip from the earlier chats and asked the agent to help finish the assignment. As part of that work the agent extended and re-ran the automated tests.

## Exact prompt
```
помоги закончить задание по софтвейру
я тебе скинул то что скинул мой препод
```
followed by the attached files (repository zip `tsis01-24B031759`). The student also answered: "вот сайт что уже есть у меня надо его дополнять или нет? Что надо сделат что бы выполнить задание по софту?"

## Complete response
The agent worked with tools and wrote a summary at the end of the session. The relevant parts for this stage:

1. Ran the existing 16 tests on the local copy: 15 PASS, 1 FAIL (T-06: HTTP status 403 for the three GitHub links). The agent checked the cause: `curl` to github.com from the same sandbox also returns 403 for any request, so the failure comes from the sandbox network, not from the site.
2. Made the contact test (T-07) independent of the exact personal data (it checks `t.me`, `mailto:` and `github.com` links instead of the exact address).
3. Wrote three new tests before changing any code (T-17 language survives with blocked `localStorage`; T-18 CSP meta tag and no console errors; T-19 Escape returns focus to the menu button). T-17 and T-18 failed as expected. T-19 first passed by accident (focus never left the menu button), so the agent made it stricter (Tab into the menu, then Escape) and it failed as it should.
4. Added a hosted-run mode (`results_hosted.json`, T-20 and up) and `sync_csv.py`, which builds `tests.csv` from the result files.

## Output used
The tests T-17 to T-19, the hosted-run mode and `sync_csv.py` in `docs/evidence/automated/`; the T-06 note in `docs/evidence/automated/fixes.json`.

## Problems found
- T-06 cannot be verified from the agent's sandbox (see above).
- T-19 was too weak at first; strengthened after it passed on unfixed code.
- The first `run_tests.py` contained the author's email address in code.

## Changes made
`docs/evidence/automated/run_tests.py`, `sync_csv.py`, `fixes.json`.

## Verification sources
Test output of the runs described above; the student re-runs T-06 on his own computer.
