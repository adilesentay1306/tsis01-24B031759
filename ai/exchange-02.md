---
id: 2
date: 2026-12-06
tool: claude.ai (web chat) with code execution
model: Claude Sonnet 5.5
stage: implementation
---
## Prompt summary
The student gave his facts, contacts, projects, a screenshot of his current course list, a photo and style preferences (dark but bright night colours, no characters, no text or references from the anime, no login, three languages, neutral tone). He asked the assistant to do the tests too.

## Exact prompt
See `docs/evidence/initial_prompt.md` (the exact text).

## Complete response
(Copied unchanged from the chat. Interface lines such as "Выполнено команд" are part of the chat export.)

```
Всё получил, приступаю: сначала смотрю шаблон и инструменты в песочнице.

Репозиторий собран, лежит в tsis01-24B031759.zip. Сайт и документы 01–04 готовы, но отчёт, презентацию и ряд файлов нельзя закончить без твоих реальных данных: ниже список.

Что готово
Сайт (src/): 4 страницы на kk/ru/en, ночная палитра (индиго, лунно-жёлтый, розовый, фиолетовый) без персонажей, надписей и отсылок. Анимация: луна «восходит» за портретом, звёзды мерцают, при prefers-reduced-motion всё выключается. Мобильное меню, все data-testid/data-section, <html lang>, title и meta меняются с языком. Авторизации и формы нет, внешних скриптов тоже.
Приватность: оценки и GPA со скриншотов я использовал только чтобы взять названия предметов, на сайт они не попали. Студенческий ID на сайте тоже нет. EXIF из фото удалён.
Документы: README, AGENTS, LICENSES, submission.json, docs/01–04, requirements.csv (10 FR, 7 NFR, 8 US, 9 AC), tests.csv, диаграммы (sequence, component в Mermaid и PlantUML, sitemap, wireframes), evidence/initial_prompt.md.
Тесты: я прогнал их сам в Chromium, 16 из 16 PASS. Они покрывают все AC: переключение языков, сохранение языка, отсутствие горизонтального скролла на 375px, alt, ссылки (GitHub отвечает 200), приватность, отсутствие внешних запросов. Я нарочно ломал сайт, и нужные тесты падали, значит они проверяют по-настоящему.
Что должен сделать ты
Я здесь честно оставил пустые места, потому что правила требуют только реальные данные:

Проверь тексты: особенно казахский и русский, я их писал сам. Пункт «Планы» (практика с алгоритмами, данными, GitHub) я домыслил нейтрально. Подпись ICPC написал как «1/4 final, team WAIKA»: поправь, если формулировка другая.
Фотограф: в LICENSES.md указать, кто снимал фото.
Ссылки на репозитории zhanibek11 и zrazhd: проверь, что они публичные, и предупреди владельцев.
Ручное тестирование с другим человеком: дай ему сайт, попроси найти образование, сменить язык, открыть проект и контакт. Результаты внеси в tests.csv как T-17 и далее.
Деплой: загрузи содержимое src/ в htdocs на InfinityFree. Затем запусти python3 docs/evidence/automated/run_tests.py https://твой-сайт и открой сайт на телефоне. Сделай скриншоты в docs/evidence/ и заполни 06_deployment.md.
08_checkpoints.md и 07_reflection.md: пиши только то, что реально было. Если чекпоинта не было, так и напиши. Рефлексию 400–600 слов лучше своими словами, после запуска.
В ai/exchange-01 и -02: вставь полный текст моих ответов из чата, я не могу их воспроизвести дословно.
В submission.json, 02_Source.txt, 04_Demo.txt: впиши site_url и ссылку на этот чат как vibe_project_url.
Чтобы закрыть остальное, напиши мне по очереди
Каждый такой обмен будет настоящим, и я запишу его в ai/:

Ревью: «Проведи ревью кода по требованиям, безопасности, доступности и поддерживаемости». Из результата ты сам выберешь 3 accepted, 1 corrected, 1 rejected для 05_ai_review.md.
Рефакторинг и отладка: например, «упрости app.js» и «исправь проблему на InfinityFree», когда она появится.
Финал: когда пришлёшь URL сайта, результаты ручного теста, рефлексию и чекпоинты, я соберу 01_Report.pdf, 03_AI_Evidence.pdf, 05_presentation.pptx и скажу, какие команды git ввести.
Дедлайн сегодня в 23:59 (UTC+5), так что лучше сначала залить сайт на InfinityFree и прислать мне ссылку, остальное пойдёт быстро. MS Form я заполнить не могу: в конце дам готовые значения для копирования, включая SHA после git rev-parse v1.0.
```

## Output used
The generated site in `src/` (4 pages, CSS, `app.js`, `i18n-data.js`, photo, favicon), documents `docs/01` to `docs/04`, diagrams, `requirements.csv`, `tests.csv` and the Playwright script `docs/evidence/automated/run_tests.py`.

## Problems found
- The moon behind the portrait was cut off at the edge (DF-01) in the first, dark design.
- Course descriptions had to be kept generic because only course names were known.
- Facts not given by the student (for example the next steps in "Plans") were written as a neutral guess and must be checked by him.

## Changes made
Moon position changed in `style.css`. The screenshots of the course list were used only for course names; grades and GPA were not copied.

## Verification sources
Own run of `run_tests.py` (16 of 16 PASS), screenshots in `docs/evidence/`, two deliberate-breakage runs to confirm the tests can fail.
