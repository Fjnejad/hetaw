# hetaw.de

Website of HETAW — decision support for earlier endometriosis recognition at the first visit.

Static site, no build step: `index.html`, `impressum.html`, `datenschutz.html`, `assets/` (CSS, self-hosted fonts, logo).

Hosted on Cloudflare Pages; the `main` branch is deployed automatically. DNS zone at Cloudflare, domain registered at INWX.

## Pages

`index.html` (home), `how-it-works.html`, `for-practices.html`, `for-partners.html`, `about.html`, `book.html` (call-request calendar), plus `impressum.html` and `datenschutz.html`.

The six content pages are generated from `tools/build_site.py` (shared header, footer and figures). Edit the script and run `python3 tools/build_site.py .` from the repo root, or edit the HTML directly and stop using the script — don't mix the two.

## Booking page

`book.html` + `assets/book.css` + `assets/book.js`. Runs in the browser only: the visitor picks a slot and the page prepares an email to fahrnaz@hetaw.de. Availability is set in the `C` object at the top of `assets/book.js` (hours, weekdays, `blocked` days, and `booked` for confirmed calls as `'YYYY-MM-DD HH:MM'` Berlin time). Bump the `?v=` stamp for book.js in `tools/build_site.py` after changing it.
