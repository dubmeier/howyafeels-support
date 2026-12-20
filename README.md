# howyafeels-support
Public-facing support and privacy page for How Ya Feels? app

## Layout

- `/` is the marketing home page (`index.html`, styles in `assets/marketing.css`). It links to the support side.
- `/help/` is the support home. Support, privacy, weather and get-the-app pages link "Home" to `/help/`, never to `/`: the support side does not link to marketing (decision 2026-12-19).
- `/weather/` research pages may name conditions; so may the marketing page's "What it's for" list and its JSON-LD (decision 2026-12-19, for search and AI answers).
- Every page keeps the strict CSP: no inline `style=` attributes, no outside hosts.

## Hosting

- Served at **https://www.howyafeels.com/** through Cloudflare, with GitHub Pages as the origin (`CNAME` file). The old `dubmeier.github.io/howyafeels-support/` addresses redirect there, so keep the custom domain set: share cards already sent depend on it.
- Cloudflare keeps pages for 30 days and `.github/workflows/purge-cache.yml` empties that copy after every Pages build, so edits show up within about 3 minutes.
- `.github/workflows/origin-certificate.yml` checks GitHub's certificate weekly.
- Cloudflare setup, rollback and certificate troubleshooting: `infra/site-edge/README.md` in dubmeier/howyafeels.
- Absolute URLs (canonical, Open Graph, JSON-LD, `sitemap.xml`, `robots.txt`, `llms.txt`) use `https://www.howyafeels.com/`. Links between pages stay relative.
