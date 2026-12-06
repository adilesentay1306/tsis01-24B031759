# Deployment and launch

## Hosting platforms (all must use HTTPS)

- GitHub (public repository): https://github.com/adilesentay1306/tsis01-24B031759
- InfinityFree: hosting and a free subdomain. The site is opened over HTTPS.
- Vibe-coding platform: Claude (claude.ai).

## Public URL

<<SITE_URL>>

## Release tag

`v1.0`. The full 40-character commit SHA is given in the submission form (`git rev-parse v1.0`); it cannot be written inside the commit it identifies.

## Launch date

<<LAUNCH_DATE>>

## Screenshots

<<SCREENSHOTS: list the files in docs/evidence/ with the hosted site, for example hosted_home_desktop_kk.png, hosted_home_mobile_ru.png, hosted_study_mobile_en.png>>

## Checks on hosted site

Run on the author's computer: `python3 docs/evidence/automated/run_tests.py <SITE_URL>`, then `python3 docs/evidence/automated/sync_csv.py`. The hosted results are stored as T-20 to T-38 in `tests.csv`. Manual check on a phone and a computer in all three languages: <<HOSTED_MANUAL_CHECK>>

## Hosting limitations

<<HOSTING_LIMITS>>
