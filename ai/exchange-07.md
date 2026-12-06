---
id: 7
date: 2026-12-06
tool: claude.ai (web chat)
model: Claude Sonnet 5.5
stage: deployment
---
## Prompt summary
The student asked how to run the site locally and how to put it online.

## Exact prompt
```
а как запустить его?
```

## Complete response
(Copied unchanged from the chat.)

```
Есть два варианта: запустить у себя на компьютере (проверить) и выложить в интернет на InfinityFree.

Локально
Распакуй tsis01-24B031759.zip.
Самое простое: открой src/index.html двойным кликом, и сайт откроется в браузере.
Лучше через маленький сервер, так он ведёт себя как на хостинге. Нужен Python. В папке репозитория выполни:
python3 -m http.server 8000 --directory src
(на Windows может быть python или py вместо python3). Потом открой в браузере http://localhost:8000. Остановить сервер: Ctrl+C.

Проверь: кнопки KK / RU / EN переключают язык, на телефоне (или при узком окне браузера) появляется кнопка «Menu».

Автотесты (по желанию)
pip install playwright
playwright install chromium
python3 docs/evidence/automated/run_tests.py
Должно быть 16 PASS. После деплоя то же самое можно запустить на живом сайте, добавив адрес: python3 docs/evidence/automated/run_tests.py https://твой-сайт.

Выложить на InfinityFree
Зайди на dash.infinityfree.com, открой свой аккаунт, затем File Manager (или FTP).
Открой папку htdocs. Если там есть стандартный файл index2.html или заглушка, удали его.
Загрузи содержимое папки src/, а не саму папку: index.html, study.html, life.html, contact.html и папки css, js, assets должны лежать прямо в htdocs. Проще всего: упакуй содержимое src в zip и загрузи через Upload & Unzip.
Открой сайт по https://-адресу твоего поддомена. Если HTTPS не работает, в InfinityFree в разделе SSL Certificates можно выпустить бесплатный сертификат, это может занять немного времени.
Проверь все три языка на компьютере и на телефоне.
Репозиторий и сдача
cd tsis01-24B031759
git init
git add .
git commit -m "Initial site and docs"
git branch -M main
git remote add origin https://github.com/adilesentay1306/tsis01-24B031759.git
git push -u origin main
Репозиторий на GitHub надо сначала создать пустым и публичным. Лучше делать несколько коммитов с осмысленными сообщениями, а не один. Тег v1.0 ставят в самом конце, после заполнения всех файлов.

Когда сайт будет на InfinityFree, пришли мне адрес, и я скажу, что проверить и как закончить остальное.
```

## Output used
The local-run command (`python3 -m http.server`) and the InfinityFree upload steps.

## Problems found
The answer assumed the InfinityFree dashboard layout from memory; the student has to confirm the real screens. The commit advice (several meaningful commits) is followed in `README.md`.

## Changes made
None in the repository.

## Verification sources
The assignment slides (File Manager screens in the "Project brief" part).
