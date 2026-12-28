#!/usr/bin/env python3
"""App Ustaad daily update 2026-12-28: MOBROG, Harpal Geo, VSCO, Pure Video Downloader."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
data = json.load(open(PATH, encoding='utf-8'))

new_apps = [
    {
        "slug": "mobrog-paid-surveys",
        "name": "MOBROG - Paid Surveys",
        "package": "com.mobrog.surveys.app01",
        "developer": "SPLENDID RESEARCH GmbH",
        "category": "finance",
        "features": [
            "Paid market-research surveys with reward shown upfront",
            "Pakistan panel with local-topic surveys",
            "Survey invitations by app, email and push notification",
            "MOBROG Arcade games that add to your balance",
            "Cash balance instead of confusing points",
            "Withdraw from around $5 via Skrill, bank or vouchers",
        ],
        "review": (
            "MOBROG is a paid survey panel run by Splendid Research, a market research company based in "
            "Hamburg, Germany, and unlike many earning apps shared on WhatsApp it has a real company, "
            "published terms and a Pakistan panel with surveys on local topics. Each invitation shows the "
            "topic, the estimated time and the cash reward before you start, and the Play Store listing "
            "puts short surveys at roughly $0.50 to $3 each, with withdrawal possible from around $5. "
            "The Pakistan catch is the payout route: PayPal does not offer receiving accounts here, so "
            "plan around Skrill, a bank transfer or vouchers, and check which options your own account "
            "actually shows before spending hours. Survey supply is irregular, screening questions can "
            "reject you partway through with no reward, and the balance builds slowly, so treat this as "
            "pocket money for spare minutes, never as income. Pros: a legitimate research firm rather "
            "than a deposit scheme, rewards stated in cash before each survey, and no investment or fee "
            "to join. Cons: screen-outs waste time, invitations come in bursts with quiet weeks between, "
            "and the useful payout methods for Pakistan are limited. Best for students who will answer "
            "surveys in dead time and cash out small amounts patiently. Never pay anyone who promises "
            "MOBROG accounts, referrals or faster payouts for a fee; the real app never asks for money."
        ),
        "seo_title": "MOBROG Paid Surveys App Pakistan | App Ustaad",
    },
    {
        "slug": "harpal-geo-live-dramas",
        "name": "Harpal Geo - Live TV & Dramas",
        "package": "com.snr.ent",
        "developer": "Interlink Multi Media - Jang Media Group",
        "category": "entertainment",
        "features": [
            "Geo Entertainment live stream, 24x7",
            "Latest drama episodes in full length",
            "Catch-up for episodes you missed on TV",
            "High-quality playback on phone and tablet",
            "Official app from Jang Media Group",
            "Free to watch, no subscription for basic viewing",
        ],
        "review": (
            "Harpal Geo is the official app of Geo Entertainment, published by Interlink Multi Media of "
            "the Jang Media Group, and it does the two things Pakistani drama viewers actually want: the "
            "channel streaming live around the clock, and full-length episodes of current serials to "
            "catch up on after the TV broadcast. That makes it the legal, free alternative to hunting "
            "drama episodes on random upload sites, especially now that networks are moving their "
            "catalogues off YouTube and into their own apps. Playback quality depends heavily on your "
            "connection, and reviewers regularly mention slow live video and a basic interface with weak "
            "search and categories, so finding an older serial can take patience. Some titles also carry "
            "region limits set by content rights, which matters for overseas Pakistanis. On mobile data "
            "the live stream eats bundles quickly, so Wi-Fi or a large data package is the sensible way "
            "to watch. Pros: official and free, live channel plus catch-up in one place, and new "
            "episodes without waiting for re-uploads. Cons: the app feels dated next to ARY Plus or "
            "Tamasha, live streaming can buffer on weaker networks, and browsing older dramas is clumsy. "
            "Best for Geo drama households who want the 8pm serial on a phone without cable. Install "
            "only from this official listing; lookalike Geo TV apps on APK sites are not from Jang."
        ),
        "seo_title": "Harpal Geo Live TV & Drama App | App Ustaad",
    },
    {
        "slug": "vsco-photo-editor-filters",
        "name": "VSCO: Photo Editor & Filters",
        "package": "com.vsco.cam",
        "developer": "VSCO",
        "category": "photography",
        "features": [
            "Film-style presets, 16 popular filters free",
            "200+ curated presets with membership",
            "HSL colour, grain and dodge-and-burn tools",
            "In-app camera with Burst, Retro, Prism and DSCO modes",
            "Collage maker with preset templates",
            "Photography community, Spaces and profile galleries",
        ],
        "review": (
            "VSCO is the filter app for people who want their photos to look like film rather than like "
            "a Snapchat lens: quiet, muted presets that give an Instagram feed a consistent look instead "
            "of a different effect on every post. Sixteen popular filters are free with no purchase "
            "needed, and the editing tools go deeper than one-tap effects, with HSL colour control, a "
            "grain tool for real film texture and dodge-and-burn for shaping light on a face. The "
            "built-in camera adds Burst, Retro, Prism and DSCO modes, and the community side lets you "
            "post to a profile and join Spaces for feedback. The catch is the membership push: the full "
            "library of 200-plus presets and advanced tools sits behind a subscription that starts with "
            "a 7-day trial and then renews automatically, so cancel immediately if you only wanted the "
            "trial. On budget Pakistani phones the app is heavier than Snapseed and edits can feel "
            "slow with large photos. Pros: the most tasteful film presets on Android, genuinely useful "
            "free filters, and precise colour tools once you learn them. Cons: the best presets are "
            "paywalled, the interface takes time to learn, and there are no fun face lenses. Best for "
            "creators building a consistent feed aesthetic. Set a calendar reminder before any trial "
            "ends so the annual charge never surprises you."
        ),
        "seo_title": "VSCO Photo Editor & Filters App | App Ustaad",
    },
    {
        "slug": "pure-video-downloader-saver",
        "name": "Pure: Video Downloader & Saver",
        "package": "com.puredownload.app",
        "developer": "Codex_Solutions",
        "category": "utilities",
        "features": [
            "Paste a supported link and preview before downloading",
            "Quality choice such as 1080p or 720p with file size shown",
            "Audio-only option saved as M4A",
            "Up to three downloads at once with pause and cancel",
            "Progress in notifications while you use other apps",
            "Saved to gallery folders, no account or sign-up",
        ],
        "review": (
            "Pure is a straightforward video downloader with an unusually honest listing: paste a "
            "supported link, check the preview, pick the quality the link actually offers and tap "
            "Download, with no account and no sign-up. It shows file sizes before saving, which helps "
            "when mobile data and storage are tight, offers an audio-only M4A option for talks and "
            "lessons, and runs up to three downloads at once with pause, cancel and notification "
            "progress. Finished videos land in a gallery folder as normal files you can play offline or "
            "share. The limits are stated plainly too: supported sites and qualities vary by source, "
            "private or protected videos may not work, and quality above 720p is open on the first day "
            "and afterwards unlocked for 24 hours with a rewarded ad, unless you buy the one-time "
            "purchase that removes ads. Like every downloader it shows ads, and it only makes sense for "
            "content you own or have permission to keep, such as your own posted clips, family videos "
            "or lessons. Pros: clean flow with preview and sizes, audio extraction, and no fake "
            "promises about every site. Cons: HD is gated behind ads after day one, and some links "
            "simply will not resolve. Best for saving your own content for offline viewing on weak "
            "signal. Respect copyright and each source's terms when you download."
        ),
        "seo_title": "Pure Video Downloader & Saver App | App Ustaad",
    },
]

existing_slugs = {a['slug'] for a in data['apps']}
existing_pkgs = {a['package'] for a in data['apps']}
cats = {c['slug'] for c in data['categories']}
for a in new_apps:
    assert a['slug'] not in existing_slugs, a['slug']
    assert a['package'] not in existing_pkgs, a['package']
    assert a['category'] in cats, a['category']
    words = len(a['review'].split())
    assert words >= 180, (a['slug'], words)
    assert 5 <= len(a['features']) <= 6
    assert len(a['seo_title']) <= 65, a['seo_title']
    print(a['slug'], 'review words:', words)

data['apps'].extend(new_apps)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('totals:', len(data['apps']), 'apps /', len(data['guides']), 'guides')
