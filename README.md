# Yash Jaiswal · Portfolio

Static, multi-page site. Plain HTML, CSS and JavaScript, generated from Python content modules.

## Structure

```
content/           Words and facts. Edit these.
  site.py          Site-wide details, navigation, resume links
  home.py          Home page: hero tabs, impact band, six-stage loop
  experience.py    Experience stories and education
  about.py         Principles, AI as a capability, background
  cases.py         The eight case studies, plus SpendOps sample requests
build/
  build.py         Entry point. Writes every page, sitemap.xml and robots.txt
  render.py        HTML templates for each page
assets/
  css/             tokens, base, components, pages (in that order)
  js/main.js       Progressive enhancement: nav, tabs, filter, counters, reveals
*.html             Generated pages. Do not edit by hand
projects/*.html    Generated case studies
```

## Build

```sh
PORTFOLIO_EMAIL="you@example.com" python3 build/build.py
```

`PORTFOLIO_EMAIL` is read at build time and is never stored in the repository. Leave it unset and the email links are omitted; LinkedIn and the resume remain.

## Deploy

GitHub Pages serves the repository root from `main`. In repository settings, choose Pages → Deploy from a branch → `main`, folder `/ (root)`.
