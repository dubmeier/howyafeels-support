# howyafeels-support
Public-facing support and privacy page for How Ya Feels? app

## Layout

- `/` is the marketing home page (`index.html`, styles in `assets/marketing-5.css`). It links to the support side.
- `/tour/` shows short clips of the real app (`assets/clips/`, played by `assets/clips.js`). It belongs to the marketing side. The clips are cut from screen recordings, with sound and file details removed. This repo is public, so never add a raw recording. Per Apple's marketing rules: a plain screen with no drawn phone around it, and the words "Sequences shortened".
- `/videos/` is the promo videos page, on the marketing side. It isn't linked from any page yet, on purpose (Dave, 2026-12-29): it is marked `noindex` and left out of `sitemap.xml` and `llms.txt`. To go live with it, remove the `noindex` line, then add the links and the two list entries. A new video goes in as one more `tour-step` section at the top.
- `assets/ads/` holds finished video ads for social posts, each with a still picture. `/videos/` shows them. `barometer-brooklyn-2.mp4` (46 s, upright, 1080 x 1920, with sound) is an animated rap. Its song was made with AI (ACE-Step 1.5), and its app screens are cut from real recordings (a plain screen, "Sequences shortened", Apple's Maps logo and Legal link left uncovered). Only its heads-up card is drawn. Every app scene carries a readable "Weather data by Open-Meteo.com, CC BY 4.0" line, which the data license asks for: keep it in any new cut. A changed video gets a new file name, because www saves one copy per name. It ends with "Coming soon to iPhone and iPad", so it needs a new ending once the app is out.
- `/science/` is the customer-facing selection of weather and pain research. It belongs to the marketing side. Its sources come from the private library in dubmeier/howyafeels (`docs/research/library/`), which has a check that the two match.
- `/story/` is how the app came to be, from Dave and Jess. It belongs to the marketing side. Its approved wording and rules are in `AGENTS.md`.
- `/help/` is the support home. Support, privacy, weather and get-the-app pages link "Home" to `/help/`, never to `/`: the support side does not link to marketing (decision 2026-12-19).
- `/weather/` research pages may name conditions; so may the marketing page's "What it's for" list and its JSON-LD (decision 2026-12-19, for search and AI answers).
- Internal research (influencer lists, market sizing) is NOT kept here: this repo is public. It lives in the private app repo under `docs/research/` (decision 2026-12-20).
- Browsers keep style sheets for a week, and www saves one copy per file name and ignores `?v=N`. So after changing `assets/marketing-5.css`, rename it to the next number (and the one in `assets/marketing.css`) and update every page that links it. Otherwise a visitor can get a new page with old styles for up to a week.
- Every page keeps the strict CSP: no inline `style=` attributes, no outside hosts.

## Hosting

- Served at **https://www.howyafeels.com/** by a Cloudflare Worker that fetches these pages from GitHub Pages (`dubmeier.github.io/howyafeels-support/`) and caches them. There is no custom domain on GitHub Pages on purpose: GitHub's certificate renewal for a custom domain is fragile behind Cloudflare. Don't add a `CNAME` file.
- Edits go live on www within about 5 minutes of the Pages deploy (the Worker re-checks each page after 5 minutes). If GitHub is down, the Worker serves its last good copy.
- The github.io address keeps working too; every page's canonical tag names www.
- Worker code, deploy and rollback: `site-proxy/` in dubmeier/howyafeels.
- Absolute URLs (canonical, Open Graph, JSON-LD, `sitemap.xml`, `robots.txt`, `llms.txt`) use `https://www.howyafeels.com/`. Links between pages stay relative.
