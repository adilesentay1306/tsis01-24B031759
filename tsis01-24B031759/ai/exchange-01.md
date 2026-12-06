---
id: 1
date: 2026-12-06
tool: claude.ai (web chat)
model: Claude Sonnet 5.5
stage: planning
---
## Prompt summary
The student uploaded the assignment slides, the submission guide and the template, and asked what he must send so that the assistant can help complete the TSIS and the submission.

## Exact prompt
```
<uploaded files: Lesson_14 slides (md), tsis01-template zip, TSIS #01 Submission Guide (md)>

You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.

Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.

это мой tsis по софтвайру помоги сделать, скажи что надо тебе скинуть что бы ты смог все сделать
```

## Complete response
(Copied unchanged from the chat. Interface lines such as "Выполнено команд" are part of the chat export.)

```
Сначала посмотрю файлы задания, чтобы точно знать, что от тебя нужно.

Я прочитал задание и шаблон. Дедлайн сегодня, 6 декабря, 23:59 (UTC+5), так что лучше начать сразу.

Что я могу сделать
Сайт на трёх языках (kk/ru/en) со всеми data-testid и data-section, под InfinityFree (чистый HTML/CSS/JS), с адаптивной вёрсткой и доступностью
Все документы docs/01–08, requirements.csv (8+ FR, 6+ NFR, 6+ US с AC), tests.csv (12+ тестов)
Диаграммы Mermaid (use-case/sequence и component/class), sitemap, wireframes
README, AGENTS.md, LICENSES.md, submission.json, 04_Demo.txt, 02_Source.txt
Шаблон 05_ai_review.md (3 accepted, 1 corrected, 1 rejected) и ai/exchange-NN.md
01_Report.pdf, 03_AI_Evidence.pdf, 05_presentation.pptx
Готовый zip репозитория, плюс команды git для коммитов и тега v1.0
Что мне нужно от тебя
1. Данные о тебе (только то, что ты готов публиковать):

Student ID, ФИО, группа (Tue, 13 - 16, Tue, 16 - 19 или Thu, 14 - 17)
Специальность в KBTU, год обучения, школа, которую закончил(а)
Пройденные предметы (названия и пара слов о каждом)
Хобби, достижения, внеучебная деятельность
Проекты (название, описание, ссылки, если безопасно публиковать)
Планы на будущее
Контакт без лишних данных (например, email или LinkedIn/GitHub/Telegram-ник)
Есть ли фото? Если да, пришли файл и скажи, кто автор. Если нет, сделаю аватар из инициалов
2. Предпочтения по сайту:

Стиль и цвета (минимализм, тёмная тема, что-то своё)
Нужна ли авторизация? Я советую не делать: без реальной защиты кредита нет, а это много лишней работы
Нужны ли дополнительные языки
Нужен ли контактный форм, или достаточно ссылок
3. Технические данные, которые я не могу получить сам:

Твой GitHub-логин
Subdomain на InfinityFree (если уже создан) или скажи, что ещё нет
Какую vibe-coding платформу используешь и её URL (Cursor, Lovable, Claude и т.д.)
4. Честные факты для отчёта:
Правила требуют только реальные данные, поэтому выдумывать такое я не буду.

Кто и когда тестировал сайт вместе с тобой (имя можно инициалами, с разрешения)
Были ли чекпоинты с преподавателем и что на них поменялось. Если не было, так и напишем
Для ai/exchange-NN.md реальными будут только диалоги, которые действительно были. Наш разговор можно использовать как реальный обмен, а для остальных этапов лучше провести их по-настоящему (например, прогнать ревью кода через меня и записать результат)
Чего я сделать не смогу
Заполнить MS Forms: у меня нет доступа к форме. Я подготовлю все значения для копирования, включая SHA после git rev-parse v1.0. Форму отправляешь ты, без этого оценка 0
Создать репозиторий, залить на InfinityFree, сделать скриншоты и протестировать реальный URL. Это твои шаги, я дам пошаговую инструкцию
Выдавать результаты тестов за выполненные, если они не выполнены
План на сегодня
Ты присылаешь пункты 1–3 (хоть в свободной форме)
Я генерирую сайт и документы, и отдаю zip
Ты заливаешь на InfinityFree, тестируешь на телефоне и ПК, делаешь скриншоты и присылаешь результаты (или ошибки, и я исправляю)
Я заполняю реальные результаты в tests.csv и отчёт, собираю PDF/PPTX
Коммиты, тег v1.0, форма
Пришли данные из пункта 1 как есть, остальное я доспрошу по ходу.
```

## Output used
The list of needed inputs (personal data, style preferences, tech data, honest facts for the report) and the working plan.

## Problems found
The assistant could not see the MS Form and cannot submit it; deployment, manual testing with another person and real checkpoints must be done by the student.

## Changes made
None in the repository; this exchange fixed the plan used in `docs/01_requirements.md`.

## Verification sources
Assignment slides and submission guide (file names above); the template zip contents.
