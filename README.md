# howyafeels-support
Public-facing support and privacy page for How Ya Feels? app

## Layout

- `/` is the marketing home page (`index.html`, styles in `assets/marketing.css`). It links to the support side.
- `/help/` is the support home. Support, privacy, weather and get-the-app pages link "Home" to `/help/`, never to `/`: the support side does not link to marketing (decision 2026-12-19).
- `/weather/` research pages may name conditions; so may the marketing page's "What it's for" list and its JSON-LD (decision 2026-12-19, for search and AI answers).
- Every page keeps the strict CSP: no inline `style=` attributes, no outside hosts.
