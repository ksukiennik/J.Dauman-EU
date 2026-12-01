# dauman.co — J. Dauman & Co website

Static site implementing the structure in *Architektura strony dauman.co* (Dec 2026).

## Build

```bash
python3 tools/build.py
```

Content lives in `tools/content_services.py`, `tools/content_sectors.py` and `tools/content_blog.py`.
The script regenerates every page (`<path>/index.html`), `sitemap.xml`, `robots.txt`,
`_redirects` (Netlify/Cloudflare format) and `redirects.csv` (full old→new URL map).
Do not edit generated HTML by hand. `eu-expansion/` is a standalone page and is not generated.

## Before go-live

- `assets/js/site.js` → `CONFIG.leadEmail`: forms currently open the visitor's email app; connect a CRM/form back end.
- Blog posts: migrate article bodies from WordPress, then drop `noindex=True` for posts in `build_blog()`.
- Team page: add accountants and qualifications (`build_about_team()`).
- Legal pages: review Privacy, Cookie and Complaints text with compliance.
- Reviews: add more client reviews.
- Configure 301s on the host from `_redirects`; meta-refresh fallbacks are generated too.
- Set `STAGING = False` in `tools/build.py` and rebuild when moving to the dauman.co domain (removes the noindex header).
