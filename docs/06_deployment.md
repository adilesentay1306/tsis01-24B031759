# Deployment and launch

## Hosting platforms (all must use HTTPS)

- GitHub (public repository): https://github.com/adilesentay1306/tsis01-24B031759
- InfinityFree: hosting and a free subdomain. The site is opened over HTTPS.
- Vibe-coding platform: Claude (claude.ai).

## Public URL

<<https://adilyessentay.ifree.page>>

## Release tag

`v1.0`. The full 40-character commit SHA is given in the submission form (`git rev-parse v1.0`); it cannot be written inside the commit it identifies.

## Launch date

<<2026-12-06>>

## Screenshots

Hosted site, taken after the upload, in `docs/evidence/`:

- Laptop: `hosted_home_desktop_kk.png`, `hosted_home_desktop_ru.png`, `hosted_home_desktop_en.png`
- Phone: `hosted_home_mobile_kk.jpg`, `hosted_home_mobile_ru.jpg`, `hosted_home_mobile_en.jpg`

## Checks on hosted site

After the upload I opened the live site over HTTPS on a laptop and on a phone and checked all four pages (Home, Study, Beyond class, Contact) in Kazakh, Russian and English. The language buttons switch the text, the menu button works on the phone, there are no broken images and no sideways scrolling. I also opened the three GitHub links on the Study page and the contact links, and all of them opened. The automated script was not run against the hosted site because Python was not installed on my computer, so the hosted checks are manual. The automated results (T-01 to T-19) are from the local run.

## Hosting limitations

InfinityFree is free hosting. On the first visit it can show a short browser check and add `?i=1` to the address; the real address of the site is `https://adilyessentay.ifree.page`. I cannot change the server headers on free hosting, so security is limited to the meta tags in the pages.