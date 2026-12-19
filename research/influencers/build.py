#!/usr/bin/env python3
"""Builds index.html and influencers.csv from influencers.json.

Update over time: edit influencers.json (add people, refresh counts, bump
"updated"), then run:  python3 -I research/influencers/build.py
The page is static (site CSP has script-src 'none'), noindex, and must stay
unlinked from the rest of the support site.
"""
import csv
import html
import json
import pathlib
from urllib.parse import urlparse

HERE = pathlib.Path(__file__).resolve().parent
TARGET = 20


def esc(v):
    return html.escape("" if v is None else str(v), quote=True)


def safe_url(u):
    """Only http(s) links reach the page."""
    if not u or not isinstance(u, str):
        return None
    p = urlparse(u.strip())
    return u.strip() if p.scheme in ("http", "https") and p.netloc else None


def fmt(n):
    if not n:
        return "n/a"
    n = int(n)
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.0f}K" if n >= 10_000 else f"{n / 1_000:.1f}K"
    return str(n)


def link(text, url):
    u = safe_url(url)
    return f'<a href="{esc(u)}" rel="noopener noreferrer">{esc(text)}</a>' if u else esc(text)


def platforms_cell(p):
    bits = []
    for pl in p.get("platforms", []):
        label = f'{pl.get("platform", "")} {pl.get("handle") or ""}'.strip()
        count = fmt(pl.get("followers"))
        src = safe_url(pl.get("source_url"))
        src_html = f' <a class="src" href="{esc(src)}" rel="noopener noreferrer">source</a>' if src else ""
        asof = f' <span class="asof">{esc(pl.get("as_of"))}</span>' if pl.get("as_of") else ""
        bits.append(f"<li>{link(label, pl.get('url'))}: <b>{esc(count)}</b>{asof}{src_html}</li>")
    return f'<ul class="plats">{"".join(bits)}</ul>'


def row(p, ranked=True):
    rank = f'<td class="num">{esc(p.get("rank"))}</td>' if ranked else ""
    conf = esc(p.get("confidence") or "low")
    note = f'<small>{esc(p["note"])}</small>' if p.get("note") else ""
    return (
        f"<tr>{rank}<th scope=row>{esc(p.get('name'))}<small>{esc(p.get('kind'))}"
        f"{' · ' + esc(p.get('country')) if p.get('country') else ''}</small></th>"
        f'<td class="num"><b>{esc(fmt(p.get("total_reach")))}</b></td>'
        f"<td>{esc(p.get('focus'))}{note}</td>"
        f"<td>{platforms_cell(p)}</td>"
        f'<td><span class="conf {conf}">{conf}</span></td></tr>'
    )


def table(rows, ranked=True):
    head = '<th scope=col class="num">#</th>' if ranked else ""
    return (
        '<div class="scroll"><table class="infl"><thead><tr>'
        f"{head}<th scope=col>Name</th><th scope=col class=num>Reach</th>"
        "<th scope=col>What they post</th><th scope=col>Platforms</th><th scope=col>Confidence</th>"
        f"</tr></thead><tbody>{''.join(rows)}</tbody></table></div>"
    )


def build():
    data = json.loads((HERE / "influencers.json").read_text())
    conds = data["conditions"]

    toc, sections, stats = [], [], []
    total_people = sum(len(c["people"]) for c in conds)
    full = sum(1 for c in conds if len(c["people"]) >= TARGET)
    for c in conds:
        n = len(c["people"])
        status = "Top 20 complete" if n >= TARGET else f"{n} of 20 found"
        top = c["people"][0] if c["people"] else None
        toc.append(
            f'<li><a href="#{esc(c["slug"])}">{esc(c["condition"])}</a> '
            f'<span class="muted">{esc(status)}</span></li>'
        )
        orgs = ""
        if c.get("orgs"):
            orgs = f'<h3>Organizations</h3>{table([row(o, ranked=False) for o in c["orgs"]], ranked=False)}'
        lead = (
            f"Biggest: <b>{esc(top['name'])}</b>, {esc(fmt(top.get('total_reach')))}."
            if top else "No individuals found yet."
        )
        sections.append(
            f'<section id="{esc(c["slug"])}"><h2>{esc(c["condition"])}</h2>'
            f'<p><span class="pill {"ok" if n >= TARGET else "part"}">{esc(status)}</span> {lead} '
            f'<span class="muted">Searched {esc(c.get("searched"))}.</span></p>'
            f'{table([row(p) for p in c["people"]])}{orgs}'
            f'<details class="method"><summary>Method notes and gaps</summary><p>{esc(c.get("notes"))}</p></details>'
            "</section>"
        )
    stats = (
        f'<div class="stat"><b>{total_people}</b><span>people listed across {len(conds)} conditions</span></div>'
        f'<div class="stat"><b>{full} of {len(conds)}</b><span>conditions with a full top 20</span></div>'
        f'<div class="stat"><b>{esc(data["updated"])}</b><span>last updated</span></div>'
    )

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; script-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<link rel="stylesheet" href="../../assets/site.css">
<link rel="stylesheet" href="../research.css">
<link rel="icon" type="image/png" sizes="32x32" href="../../assets/favicon-32.png">
<meta name="theme-color" content="#05050D">
<title>{esc(data["title"])}</title>
</head>
<body>
<header class="sky">
<img class="wordmark" src="../../assets/wordmark.svg" alt="How Ya Feels?" width="220" height="37">
</header>
<main class="wide">
<p class="muted draft">Research draft, updated {esc(data["updated"])}. Not linked from the app or the support pages.</p>
<h1>{esc(data["title"])}</h1>
<p class="lede">The individual creators with the biggest audiences for each condition How Ya Feels? lists: people living with it and clinicians whose content centres on it. Reach is the sum of followers we could find across Instagram, TikTok, YouTube, X, Facebook and other platforms, so most totals run low. Organizations are listed separately under each condition.</p>
<div class="stats">{stats}</div>
<h2>Conditions</h2>
<ul class="toc">{"".join(toc)}</ul>
<h2>How to read this</h2>
<ul class="recs">
<li><b>Counts are not live.</b> Instagram, TikTok, Facebook and X block automated reading, so most numbers come from Social Blade, HypeAuditor, vidIQ, CreatorDB, Feedspot lists and press pieces, dated per platform. Each count links to its source.</li>
<li><b>Confidence</b>: high means the profile and count were confirmed from a dated source; medium means one source or a partial platform set; low means the identity, the handle or a stale count still needs a human check.</li>
<li><b>Fit varies.</b> The biggest joint, back and injury accounts are physical therapists and chiropractors with broad pain content; heat sensitivity is led by multiple sclerosis voices. Check each person's recent posts before outreach.</li>
<li><b>Short lists are short on purpose.</b> Where a niche has fewer than 20 real creators (Raynaud's, Ménière's) we did not pad it. Other short lists still need a second search pass, noted under each condition.</li>
<li>Download the data: <a href="influencers.csv">influencers.csv</a> (one row per platform) or <a href="influencers.json">influencers.json</a> (source of this page).</li>
</ul>
{"".join(sections)}
</main>
<footer>
<div class="horizon" aria-hidden="true"></div>
<p>Research for planning only. Follower counts change daily. Listing someone is not an endorsement by them or of them.</p>
<p>&copy; 2026 TXNMST LLC</p>
</footer>
</body>
</html>
"""
    (HERE / "index.html").write_text(page)

    with (HERE / "influencers.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "group", "rank", "name", "kind", "country", "total_reach",
                    "confidence", "platform", "handle", "url", "followers", "as_of", "source_url"])
        for c in conds:
            for group, items in (("person", c["people"]), ("org", c.get("orgs", []))):
                for p in items:
                    plats = p.get("platforms") or [{}]
                    for pl in plats:
                        w.writerow([c["condition"], group, p.get("rank", ""), p.get("name"), p.get("kind"),
                                    p.get("country"), p.get("total_reach"), p.get("confidence"),
                                    pl.get("platform"), pl.get("handle"), pl.get("url"),
                                    pl.get("followers"), pl.get("as_of"), pl.get("source_url")])


if __name__ == "__main__":
    build()
