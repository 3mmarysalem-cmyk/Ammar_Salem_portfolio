# Ammar Salem — portfolio site

Static site, no build step needed to deploy: Vercel serves the files as they are.

- `/index.html` — English page
- `/ar/index.html` — Arabic (RTL) page
- `/assets/style.css`, `/assets/app.js` — styles and lightbox/menu behaviour
- `/images/` — the ten Ads Manager / GA4 screenshots
- `/og.jpg`, `/og-ar.jpg` — social preview cards (1200x630)
- `/cv/Ammar-Salem-CV.pdf` — CV download

`build.py` generates both pages from one template plus the English/Arabic copy
(`python3 build.py`). Edit the copy there and re-run, or edit the HTML directly.
