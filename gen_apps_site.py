#!/usr/bin/env python3
"""Generate the apps.mobileustaad.com static site.

Reads assets/data/apps.json, writes index.html, categories/, apps/, guides/,
robots.txt and sitemap.xml. Official Play Store links only — never APKs.
"""
import json, os, re, html as h, hashlib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(BASE_DIR, 'site')
def _clean(o):
    # Fix double-escaped literals in data (\\n, \\u2014) durably at load time.
    if isinstance(o, str):
        o = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), o)
        return o.replace('\\n', '\n').replace('\\t', ' ')
    if isinstance(o, list): return [_clean(x) for x in o]
    if isinstance(o, dict): return {k: _clean(v) for k, v in o.items()}
    return o

DATA = _clean(json.load(open(os.path.join(BASE_DIR, 'assets/data/apps.json'), encoding='utf-8')))
BASE = 'https://apps.mobileustaad.com'
MAIN = 'https://mobileustaad.com'

STYLE = """<style>
*{box-sizing:border-box}body{font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif;margin:0;background:#0b1020;color:#e8ecf5;line-height:1.6}
.wrap{max-width:860px;margin:0 auto;padding:20px 16px 60px}
a{color:#7dd3fc}.back{display:inline-block;margin:18px 0;color:#a5b4fc;text-decoration:none}
h1{font-size:1.6rem;margin:.4em 0}h2{font-size:1.25rem;margin:1.2em 0 .5em}
.hero{text-align:center;padding:30px 10px}
.hero h1{font-size:2rem}.tag{color:#9aa3b2;max-width:560px;margin:0 auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:16px 0}
.card{background:#141b31;border:1px solid #1e2742;border-radius:12px;padding:16px 12px;text-decoration:none;color:#e8ecf5;display:block;text-align:center}
.card:hover{border-color:#7dd3fc}.card .ic{font-size:2.2rem}.card b{display:block;margin-top:8px;font-size:.92rem}
.card .d{color:#9aa3b2;font-size:.78rem;margin-top:4px}
.appic{width:72px;height:72px;border-radius:18px;background:linear-gradient(135deg,#1e3a8a,#7c3aed);display:flex;align-items:center;justify-content:center;font-size:2rem;font-weight:700;color:#fff;margin:10px 0}
img.appic{width:72px;height:72px;border-radius:18px;margin:10px 0;object-fit:cover;display:block;background:none}
.card img.icimg{width:44px;height:44px;border-radius:11px;object-fit:cover;display:block;margin:0 auto}
.btn{display:inline-block;background:#16a34a;color:#fff;font-weight:700;padding:12px 26px;border-radius:10px;text-decoration:none;margin:14px 0}
.btn:hover{background:#15803d}
.feat{background:#141b31;border:1px solid #1e2742;border-radius:10px;padding:4px 18px;margin:16px 0}
.feat li{margin:.5em 0}
.warn{background:#3a2b12;border:1px solid #b45309;border-radius:10px;padding:12px 14px;margin:16px 0;font-size:.9rem}
.meta{color:#9aa3b2;font-size:.85rem}
footer{margin-top:36px;color:#6b7280;font-size:.8rem;border-top:1px solid #1e2742;padding-top:16px}
.cathead{display:flex;align-items:center;gap:12px}.cathead .ic{font-size:2.4rem}
ol.steps li{margin:.7em 0}
@media(max-width:560px){.grid{grid-template-columns:repeat(2,1fr)}}
</style>"""

def head(title, desc, canon, og_img=None):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{h.escape(title)}</title>
<meta name="description" content="{h.escape(desc)}" />
<link rel="canonical" href="{canon}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{h.escape(title)}" />
<meta property="og:description" content="{h.escape(desc)}" />
<meta property="og:url" content="{canon}" />
<meta property="og:image" content="{og_img or MAIN + '/assets/logo.png'}" />
{STYLE}
</head>
<body>
<div class="wrap">
<nav style="display:flex;flex-wrap:wrap;gap:14px;align-items:center">
<a class="back" href="{BASE}/" style="margin:12px 0">📱 App Ustaad</a>
<a href="{BASE}/categories/gaming/">Games</a>
<a href="{BASE}/categories/finance/">Finance</a>
<a href="{BASE}/categories/utilities/">Utilities</a>
<a href="{BASE}/guides/best-earning-apps-pakistan/">Guides</a>
<span class="meta">by <a href="{MAIN}/">Mobile Ustaad</a></span>
</nav>
"""

FOOT = f"""<footer><p>App Ustaad · Safe Android apps for Pakistan · All downloads via official Google Play Store links only. We never host APK files.</p>
<p><a href="{BASE}/about/">About</a> · <a href="{BASE}/contact/">Contact</a> · <a href="{BASE}/privacy-policy/">Privacy Policy</a> · <a href="{BASE}/terms/">Terms &amp; Disclaimer</a> · <a href="{MAIN}/">Mobile Ustaad</a></p></footer>
</div>
</body>
</html>"""

def _icon_file(slug):
    return os.path.join(SITE, 'assets', 'app-icons', slug + '.png')

def app_icon(name, slug):
    # Official app icon when available (user feedback 2026-10-13: no fake-looking tiles)
    if os.path.exists(_icon_file(slug)):
        return f'<img class="appic" src="/assets/app-icons/{h.escape(slug)}.png" alt="{h.escape(name)} icon" width="72" height="72" loading="lazy" />'
    return f'<div class="appic">{h.escape(name[0].upper())}</div>'

def card_icon(a, fallback_emoji):
    # Official app icon on cards when available, else the emoji fallback
    if os.path.exists(_icon_file(a['slug'])):
        return f'<img class="icimg" src="/assets/app-icons/{h.escape(a["slug"])}.png" alt="{h.escape(a["name"])}" width="44" height="44" loading="lazy" />'
    return h.escape(fallback_emoji)

def play_url(pkg):
    return f'https://play.google.com/store/apps/details?id={pkg}'

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(content)

def home(apps, cats, guides):
    cat_by_slug = {c['slug']: c for c in cats}
    cards = ''.join(
        f'<a class="card" href="{BASE}/apps/{a["slug"]}/"><div class="ic">{card_icon(a, cat_by_slug[a["category"]]["icon"])}</div><b>{h.escape(a["name"])}</b><div class="d">{h.escape(a["developer"])}</div></a>'
        for a in apps)
    catcards = ''.join(
        f'<a class="card" href="{BASE}/categories/{c["slug"]}/"><div class="ic">{c["icon"]}</div><b>{h.escape(c["name"])}</b><div class="d">{h.escape(c["description"][:60])}…</div></a>'
        for c in cats)
    gcards = ''.join(
        f'<a class="card" href="{BASE}/guides/{g["slug"]}/"><div class="ic">📖</div><b>{h.escape(g["title"])}</b><div class="d">{h.escape(g["excerpt"])}</div></a>'
        for g in guides)
    ld = {"@context": "https://schema.org", "@type": "WebSite",
          "name": "App Ustaad", "url": BASE + '/',
          "publisher": {"@type": "Organization", "name": "Mobile Ustaad"}}
    return (head('Best Android Apps in Pakistan 2026 | App Ustaad',
                 'Safe, reviewed Android apps for Pakistan — games, video editors, finance apps and more. Official Play Store links only.',
                 BASE + '/')
            .replace('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>') +
        f'<div class="hero"><h1>📱 App Ustaad</h1><p class="tag">Hand-picked Android apps for Pakistan — reviewed, safe, and linked only to the official Google Play Store. No APKs, ever.</p></div>'
        f'<h2>Categories</h2><div class="grid">{catcards}</div>'
        f'<h2>Featured Apps</h2><div class="grid">{cards}</div>'
        f'<h2>Guides</h2><div class="grid">{gcards}</div>' + FOOT)

def category_page(c, apps):
    members = [a for a in apps if a['category'] == c['slug']]
    cards = ''.join(
        f'<a class="card" href="{BASE}/apps/{a["slug"]}/"><div class="ic">{card_icon(a, "📲")}</div><b>{h.escape(a["name"])}</b><div class="d">{h.escape(a["developer"])}</div></a>'
        for a in members)
    names = ', '.join(a['name'] for a in members[:6])
    intro = (f'<p>We currently review {len(members)} {h.escape(c["name"].lower())} apps for Pakistani users'
             + (f', including {h.escape(names)}' if names else '') +
             '. Each review explains what the app does, who it suits, its honest pros and cons, '
             'and any safety warning that matters in Pakistan — such as stranger contact, unrealistic '
             'earning claims, or heavy data and storage use on budget phones. Ratings and install counts '
             'in reviews are as listed on Google Play when reviewed, so check the current listing before '
             'deciding. Every download button on App Ustaad goes to the official Google Play Store '
             'listing only; we never host APK files, because sideloaded files are the most common route '
             'for Android malware in Pakistan. Before installing, check the developer name, permissions '
             'and Data safety section on the Play Store page, and be wary of clone apps with similar '
             'names and very few reviews.</p>')
    ld = {"@context": "https://schema.org", "@type": "ItemList",
          "name": f'{c["name"]} Apps in Pakistan',
          "itemListElement": [{"@type": "ListItem", "position": i + 1,
                               "url": f'{BASE}/apps/{a["slug"]}/', "name": a['name']}
                              for i, a in enumerate(members)]}
    return (head(c.get('seo_title') or f'{c["name"]} Apps in Pakistan | App Ustaad',
                 c.get('seo_description') or c['description'], f'{BASE}/categories/{c["slug"]}/')
            .replace('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>') +
        f'<div class="cathead"><div class="ic">{c["icon"]}</div><h1>{h.escape(c["name"])} Apps</h1></div><p class="tag">{h.escape(c["description"])}</p>'
        + intro + f'<div class="grid">{cards}</div>' + FOOT)

CONTACT_EMAIL = 'shoaibhashmi263@gmail.com'  # already public on mobileustaad.com/contact

def _pick(slug, options):
    return options[int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(options)]

def app_title(a):
    if a.get('seo_title'):
        return a['seo_title']
    return _pick(a['slug'], [
        f'{a["name"]} App Review in Pakistan | App Ustaad',
        f'{a["name"]} Download in Pakistan | App Ustaad',
        f'{a["name"]} Android App Review | App Ustaad',
        f'{a["name"]} for Android: Pros & Cons | App Ustaad',
        f'{a["name"]} App — Safe Download | App Ustaad',
    ])

def app_desc(a, c):
    if a.get('seo_description'):
        return a['seo_description']
    feat = a['features'][0].rstrip('.') if a['features'] else 'key features'
    feat = feat[0].lower() + feat[1:]
    if len(feat) > 70:
        feat = feat[:67].rsplit(' ', 1)[0] + '…'
    return _pick(a['slug'] + 'd', [
        f'{a["name"]} by {a["developer"]}: {c["name"].lower()} app review for Pakistan — {feat}. Pros, cons and official Google Play link.',
        f'Review of {a["name"]} ({c["name"]}) for Android in Pakistan: {feat}, honest pros and cons, plus the official Play Store download link.',
        f'{a["name"]} Android app: {feat}. Read our Pakistan-focused review and get it safely from the official Google Play Store.',
        f'Is {a["name"]} worth installing? Our {c["name"].lower()} review covers {feat}, pros and cons, with the official Google Play link for Pakistan.',
        f'{a["name"]} for Android in Pakistan — {feat}. Features, pros, cons and the safe official Google Play Store download link.',
    ])[:165]

CLAIM_RE = re.compile(
    r'(\d(\.\d)?\s*(★|-star|stars?\b)|\d+(\.\d+)?\s*[MK]?\s*\+?\s*(installs|downloads)'
    r'|top\s+(free|new|grossing)|#\s?\d+\s+(in|on|among)|number one|chart)', re.I)
CLAIM_NOTE = ('<p class="meta">Note: ratings, install counts and chart positions mentioned above are '
              'as listed on Google Play when reviewed; figures change — check the current listing before deciding.</p>')

def app_page(a, cats, apps):
    c = next(x for x in cats if x['slug'] == a['category'])
    feats = ''.join(f'<li>{h.escape(f)}</li>' for f in a['features'])
    ld = {"@context": "https://schema.org", "@type": "MobileApplication",
          "name": a['name'], "operatingSystem": "Android",
          "applicationCategory": c['name'], "author": {"@type": "Organization", "name": a['developer']},
          "url": f'{BASE}/apps/{a["slug"]}/',
          "installUrl": play_url(a['package'])}
    og = f'{BASE}/assets/app-icons/{a["slug"]}.png' if os.path.exists(_icon_file(a['slug'])) else None
    note = CLAIM_NOTE if CLAIM_RE.search(a['review'] + ' ' + ' '.join(a['features'])) else ''
    related = [x for x in apps if x['category'] == a['category'] and x['slug'] != a['slug']][:4]
    rel = ''
    if related:
        cards = ''.join(
            f'<a class="card" href="{BASE}/apps/{x["slug"]}/"><div class="ic">{card_icon(x, c["icon"])}</div><b>{h.escape(x["name"])}</b><div class="d">{h.escape(x["developer"])}</div></a>'
            for x in related)
        rel = f'<h2>More {h.escape(c["name"])} Apps</h2><div class="grid">{cards}</div>'
    return (head(app_title(a), app_desc(a, c), f'{BASE}/apps/{a["slug"]}/', og_img=og)
        .replace('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>') +
        f'{app_icon(a["name"], a["slug"])}<h1>{h.escape(a["name"])}</h1>'
        f'<p class="meta">By {h.escape(a["developer"])} · Category: <a href="{BASE}/categories/{c["slug"]}/">{h.escape(c["name"])}</a></p>'
        f'<p>{h.escape(a["review"])}</p>{note}'
        f'<div class="feat"><ul>{feats}</ul></div>'
        f'<a class="btn" href="{play_url(a["package"])}" rel="noopener">⬇ Get it on Google Play</a>'
        f'<div class="warn">Always download from the official Play Store link above. Never install APK files from random websites.</div>'
        + rel + FOOT)

def _linkify(text, apps_by_slug):
    # Turn plain-text "/apps/{slug}/" references into clickable internal links.
    esc = h.escape(text)
    def sub(m):
        slug = m.group(1)
        name = apps_by_slug.get(slug, {}).get('name')
        label = f'{h.escape(name)} review' if name else f'/apps/{slug}/'
        return f'<a href="{BASE}/apps/{slug}/">{label}</a>'
    return re.sub(r'/apps/([a-z0-9-]+)/', sub, esc)

def guide_page(g, apps_by_slug):
    steps = ''.join(f'<li>{_linkify(x.strip(), apps_by_slug)}</li>'
                    for x in g['content'].split('\n') if x.strip())
    ld = {"@context": "https://schema.org", "@type": "Article",
          "headline": g['title'], "description": g['excerpt'],
          "url": f'{BASE}/guides/{g["slug"]}/',
          "author": {"@type": "Organization", "name": "App Ustaad"},
          "publisher": {"@type": "Organization", "name": "Mobile Ustaad"}}
    return (head(g.get('seo_title') or f'{g["title"]} | App Ustaad',
                 g.get('seo_description') or g['excerpt'], f'{BASE}/guides/{g["slug"]}/')
            .replace('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>') +
        f'<h1>{h.escape(g["title"])}</h1><p class="tag">{h.escape(g["excerpt"])}</p>'
        f'<ol class="steps">{steps}</ol>' + FOOT)

TRUST_PAGES = [
 ('privacy-policy', 'Privacy Policy — App Ustaad | App Ustaad',
  'How App Ustaad (apps.mobileustaad.com) handles privacy, cookies and Google advertising, and why we only link to official Google Play Store listings.',
  'Privacy Policy', f'''
<p class="meta">Last updated: 20 December 2026 · Applies to apps.mobileustaad.com (App Ustaad), operated by Mobile Ustaad.</p>
<h2>What this site is</h2>
<p>App Ustaad publishes reviews and guides about Android apps for users in Pakistan. We do not host, distribute or sell apps or APK files. Every download button links to the app's official listing on the Google Play Store, where Google and the app developer handle the download and installation.</p>
<h2>Information we collect</h2>
<p>You can read this site without creating an account. We do not ask for your name, phone number or payment details. Like most websites, our hosting provider may record standard server logs (IP address, browser type, pages visited, time of visit) for security and performance purposes.</p>
<h2>Cookies and Google advertising</h2>
<p>This site may display advertising served by Google AdSense. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and other sites on the internet.</p>
<p>You may opt out of personalised advertising by visiting <a href="https://adssettings.google.com" rel="noopener">Google Ads Settings</a>. You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>. For details of how Google uses data, see <a href="https://policies.google.com/technologies/ads" rel="noopener">Google's advertising policies</a> and the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>.</p>
<p>Third-party ad networks may also place cookies or use web beacons to measure ad performance. We do not control those cookies; please check the relevant vendor's privacy policy for how to opt out.</p>
<h2>External links: Google Play and app developers</h2>
<p>When you tap a download button you leave this site for the Google Play Store. Apps you install are provided by their developers, and each app's own privacy policy governs the data it collects. Always review an app's Data safety section and permissions on its Play Store listing before installing, and only install from the official listing.</p>
<h2>Children's privacy</h2>
<p>This site is intended for a general audience and is not directed at children under 13. We do not knowingly collect personal information from children. Some apps reviewed here (for example live-streaming and social apps) carry their own age ratings on Google Play; parents should check those ratings and supervise younger users.</p>
<h2>Your choices</h2>
<p>You can block or delete cookies in your browser settings, opt out of personalised ads using the links above, and contact us about any privacy question at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>
<h2>Changes to this policy</h2>
<p>We may update this policy when our practices or advertising arrangements change. The date at the top shows the latest version.</p>'''),
 ('about', 'About App Ustaad — Safe Android App Reviews for Pakistan | App Ustaad',
  'About App Ustaad: how we review Android apps for Pakistan, our official Play Store-only download policy, and how ratings and claims are checked.',
  'About App Ustaad', f'''
<p>App Ustaad is the apps companion of <a href="{MAIN}/">Mobile Ustaad</a>, Pakistan's mobile phone price and review site. We review Android apps that Pakistani users actually install — games, video editors, finance and wallet apps, education, social and utility apps — and explain in plain language what each app does, who it suits, and what its drawbacks are.</p>
<h2>How we review</h2>
<p>Each app page is written by the App Ustaad team from the app's official Google Play Store listing and our knowledge of how the app behaves on the phones and networks common in Pakistan: budget devices, limited storage and mobile data costs all factor into our verdicts. We list honest pros and cons, flag safety issues such as stranger contact in live-chat apps or unrealistic earning claims, and say plainly when an app is new or unproven.</p>
<p>Ratings, install counts and chart positions mentioned in a review are as listed on Google Play when the review was written. Those figures change over time, so always check the current listing before deciding.</p>
<h2>Our download policy</h2>
<p>We only link to official Google Play Store listings. We never host APK files and never link to APK mirror or mod sites, because sideloaded files are the most common route for Android malware in Pakistan. If an app is not on Google Play, we do not offer it for download.</p>
<h2>Corrections</h2>
<p>Apps change quickly. If you spot an outdated feature, a wrong developer name or a broken link, tell us via our <a href="{BASE}/contact/">contact page</a> and we will check and correct it.</p>'''),
 ('contact', 'Contact App Ustaad — Corrections, App Suggestions & Copyright | App Ustaad',
  'Contact App Ustaad for corrections, app suggestions, broken links or copyright concerns about apps.mobileustaad.com.',
  'Contact App Ustaad', f'''
<p>Questions, corrections or an app you want us to review? Email us at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>, or use the contact page of our main site, <a href="{MAIN}/contact/">Mobile Ustaad — Contact</a>.</p>
<h2>What to include</h2>
<ul>
<li><strong>Corrections:</strong> the page link and what is wrong (feature, developer, category or link).</li>
<li><strong>App suggestions:</strong> the app name and its official Google Play Store link. We only review apps listed on Google Play.</li>
<li><strong>Copyright concerns:</strong> the page link, what material you own, and how to reach you. App names, icons and trademarks belong to their respective owners and are used here only to identify the apps reviewed.</li>
<li><strong>Privacy questions:</strong> see our <a href="{BASE}/privacy-policy/">Privacy Policy</a> first; email us if anything is unclear.</li>
</ul>
<p>We read every message, but as a small team we cannot guarantee a reply to every email. We never ask for passwords, PINs or one-time codes — anyone asking for those in our name is a scammer.</p>'''),
 ('terms', 'Terms & Disclaimer — App Ustaad | App Ustaad',
  'Terms of use and disclaimer for App Ustaad: informational reviews, no affiliation with Google or app developers, earning and finance cautions, and legal-use-only download guidance.',
  'Terms & Disclaimer', f'''
<p class="meta">Last updated: 20 December 2026</p>
<h2>Informational content only</h2>
<p>App Ustaad provides reviews and guides for general information. App features, prices, ratings and availability change frequently and may differ from what a review describes; the official Google Play Store listing is the authoritative source at the time you install. Ratings, install counts and chart positions in reviews are as listed on Google Play when reviewed.</p>
<h2>No affiliation</h2>
<p>App Ustaad is not affiliated with, endorsed by or sponsored by Google, the Google Play Store, or any app developer reviewed here. Google Play and the Google Play logo are trademarks of Google LLC. All app names, icons and trademarks belong to their respective owners and are used only to identify the apps under review.</p>
<h2>Downloads and your responsibility</h2>
<p>We link only to official Google Play Store listings and never host APK files. Installing and using any app is your decision and responsibility: check the developer name, permissions and Data safety section on the listing before installing. Downloader and file-transfer apps must only be used for content you own or have permission to save; downloading or sharing copyrighted material without rights may violate the law and platform rules, and we do not support piracy.</p>
<h2>Earning and finance apps</h2>
<p>Reviews of earning, survey, wallet and finance apps are not financial advice and never guarantee income. Earning apps typically pay small amounts; never pay a deposit or "activation fee" to unlock earnings, and never share your PIN, OTP or CNIC images with anyone.</p>
<h2>External links and liability</h2>
<p>Links to Google Play and other sites are provided for convenience; we are not responsible for their content, policies or the apps they offer. To the extent permitted by law, App Ustaad is not liable for losses arising from reliance on review content or from apps installed via external links.</p>
<h2>Contact</h2>
<p>Questions about these terms: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> or our <a href="{BASE}/contact/">contact page</a>.</p>'''),
]

def trust_page(slug, title, desc, h1, body):
    ld = {"@context": "https://schema.org", "@type": "WebPage",
          "name": h1, "description": desc, "url": f'{BASE}/{slug}/'}
    return (head(title, desc, f'{BASE}/{slug}/')
            .replace('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>') +
            f'<h1>{h.escape(h1)}</h1>{body}' + FOOT)

def main():
    apps, cats, guides = DATA['apps'], DATA['categories'], DATA['guides']
    apps_by_slug = {a['slug']: a for a in apps}
    write(f'{SITE}/index.html', home(apps, cats, guides))
    for c in cats:
        write(f'{SITE}/categories/{c["slug"]}/index.html', category_page(c, apps))
    for a in apps:
        write(f'{SITE}/apps/{a["slug"]}/index.html', app_page(a, cats, apps))
    for g in guides:
        write(f'{SITE}/guides/{g["slug"]}/index.html', guide_page(g, apps_by_slug))
    for slug, title, desc, h1, body in TRUST_PAGES:
        write(f'{SITE}/{slug}/index.html', trust_page(slug, title, desc, h1, body))
    urls = [BASE + '/'] + [f'{BASE}/categories/{c["slug"]}/' for c in cats] + \
           [f'{BASE}/apps/{a["slug"]}/' for a in apps] + [f'{BASE}/guides/{g["slug"]}/' for g in guides] + \
           [f'{BASE}/{slug}/' for slug, *_ in TRUST_PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         ''.join(f'  <url><loc>{u}</loc><changefreq>weekly</changefreq></url>\n' for u in urls) + '</urlset>'
    write(f'{SITE}/sitemap.xml', sm)
    write(f'{SITE}/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    print(f'wrote {len(urls)} pages')

if __name__ == '__main__':
    main()
