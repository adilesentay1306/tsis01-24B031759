# Design

## Sitemap and wireframes

![Sitemap](diagrams/sitemap.png)

Source: `diagrams/sitemap.mmd`.

Desktop (1280 px) and mobile (375 px) wireframes of the Home page (editable SVG sources next to the PNGs):

![Desktop wireframe](diagrams/wireframe_desktop.png)
![Mobile wireframe](diagrams/wireframe_mobile.png)

## UML diagrams

Sequence diagram of language switching (`diagrams/sequence_language_switch.mmd`):

![Sequence](diagrams/sequence_language_switch.png)

Component diagram (`diagrams/component.mmd`, also as PlantUML in `diagrams/component.puml`):

![Components](diagrams/component.png)

## Architecture and page structure

A static multi-page site. Each of the four HTML pages has the same header (brand, KK/RU/EN buttons, menu button, navigation), a `main` area with `data-section` blocks and a footer. Shared files: `css/style.css`, `js/app.js`, `js/i18n-data.js`. No server code, no database.

| Page | Sections |
| --- | --- |
| index.html | `intro`, `education` |
| study.html | `subjects`, `projects` |
| life.html | `activities`, `plans` |
| contact.html | `contact`, `privacy` |

Visual design: minimalist. White page, near-black text, one blue accent, thin divider lines instead of boxes, a small section title on the left and content on the right (single column on phones), one portrait with rounded corners, no decorative animation. Colours are CSS variables in `:root`. Content is separated from presentation: texts in `i18n-data.js`, layout in CSS.

The first version of the site used a dark night-sky theme; at the student's request it was replaced by this minimalist theme on 2026-12-06 (the wireframes below still describe the layout of the Home page).

## Navigation

Top navigation with four links; the current page has `aria-current="page"`. Below 720 px it collapses behind a menu button (`data-testid="menu"`); Escape closes it. The language buttons stay outside the menu, so they are visible on every page and screen size. A skip link jumps to the main content.

## Language switching

HTML keeps English text and `data-i18n` keys. On load `app.js` picks the language from `?lang=`, then from `localStorage`, otherwise English, and replaces text, `alt`, `aria-label`, `<title>` and meta description from `window.I18N`. It also sets `<html lang>` and `aria-pressed` on the buttons. Clicking KK, RU or EN repeats this and saves the choice. Internal links get `?lang=<current>` appended, so the language also survives navigation when `localStorage` is blocked. A missing translation key leaves the English text and writes a `console.warn`.

## Storage

Only `localStorage` key `lang` (value `kk`, `ru` or `en`) in the visitor's browser. If storage is blocked, the language travels in the `?lang=` part of internal links.

## Design decisions and trade-offs

**D-01: one HTML file per page with client-side translation instead of separate files per language (/kk, /ru, /en).**
Pros: one copy of the layout, translations in one data file, easy to keep terminology consistent, language switch keeps the user on the same page. Cons: the text is injected by JavaScript, so search engines and visitors with JavaScript disabled see English only; a short flash of English text is possible before the script runs. Accepted because the audience is people who open the site directly and maintainability matters more than SEO here.

**D-02: system fonts and no external libraries or CDN.**
Pros: no third-party requests (privacy, HTTPS and security are simpler), fast loading, no licenses to track. Cons: typography looks slightly different on each operating system and there is no icon or font library. Accepted; the style relies on whitespace, a strong headline and the portrait.

**D-03: no login and no contact form.**
Pros: nothing to secure, no personal data collected, no fake login. Cons: visitors cannot send a message directly from the site. Accepted; Telegram and email links are enough.

**D-04: remember the language in `localStorage` rather than in the URL path or a cookie.**
Pros: no cookies, no server logic. Cons: the choice is per browser, and the `?lang=` parameter added to internal links makes URLs slightly longer. Accepted. This decision was revised after review finding R-01: the first version used `localStorage` only and lost the language in private mode.

## Reused components

None. No frameworks, icons or fonts are reused. The photo and favicon are listed in `../LICENSES.md`.
