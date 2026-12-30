#!/usr/bin/env python3
"""App Ustaad daily update 2026-12-30: Pawns.app earning, Pluto TV, Locket Widget, Nova Video Downloader."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
data = json.load(open(PATH, encoding='utf-8'))

new_apps = [
    {
        "slug": "pawns-app-earn-money",
        "name": "Pawns.app: Earn Money",
        "package": "com.iproyal.android",
        "developer": "PAWNS.APP LTD",
        "category": "finance",
        "features": [
            "Paid surveys matched to your profile",
            "Reward offers, quick tasks and select games",
            "Daily login bonuses and streak rewards",
            "Cash out to PayPal, Bitcoin or a Visa gift card",
            "Gift cards including PUBG and Free Fire options",
            "Referral bonus on friends' first payouts",
        ],
        "review": (
            "Pawns.app is an established rewards app that pays a balance for paid surveys, reward "
            "offers, quick tasks and selected games, with daily login bonuses and streaks on top. "
            "It is free to join and needs no deposit, which already separates it from the deposit "
            "scams circulating in Pakistan. The Pakistan catch is the payout route: the listed "
            "options are PayPal, Venmo, Bitcoin, Visa gift cards and game gift cards such as PUBG "
            "and Free Fire, and PayPal and Venmo do not work as receiving wallets here, while there "
            "is no direct JazzCash or Easypaisa cash-out. So before spending weeks on surveys, open "
            "the rewards section in your own account and confirm there is a payout you can actually "
            "use. Expect frequent survey disqualifications after screening questions, offers that "
            "sometimes fail to credit, and slow balance growth; recent Play Store reviews also "
            "complain about accounts being disabled, so never keep a large balance sitting in the "
            "app. Pros: a real, long-running company, several ways to earn in one place, and no "
            "entry fee. Cons: no local wallet payout, many screen-outs, and earnings that stay at "
            "pocket-money level. Best for patient users with spare minutes, never as income, and "
            "never pay anyone promising faster Pawns.app payouts."
        ),
        "seo_title": "Pawns.app Earn Money App Pakistan | App Ustaad",
    },
    {
        "slug": "pluto-tv-free-movies-live-tv",
        "name": "Pluto TV: Watch Free Movies/TV",
        "package": "tv.pluto.android",
        "developer": "Pluto Inc.",
        "category": "entertainment",
        "features": [
            "Free movies and shows on demand, with ads",
            "Hundreds of live TV channels in a channel guide",
            "Channels for crime, comedy, anime, news and more",
            "No subscription or card needed to start watching",
            "Content from major studios including Paramount",
            "Works on phones, tablets and supported TVs",
        ],
        "review": (
            "Pluto TV is one of the best-known legitimate free streaming services: instead of a "
            "subscription, you watch movies and shows on demand or flip through hundreds of live "
            "channels in a cable-style guide, and advertisers pay the bill. The catalogue leans "
            "international, with studio films, classic series and themed channels for crime, "
            "comedy, anime and news, so it suits viewers who want English-language content without "
            "paying for Netflix. Two honest limits matter in Pakistan. First, availability and the "
            "exact catalogue vary by country, so check the official Play Store listing on your own "
            "phone before counting on it, and do not install look-alike APKs from random sites if "
            "it is unavailable. Second, it carries no Pakistani dramas and no local cricket "
            "rights, so it complements Tamasha or Tapmad rather than replacing them. Streaming is "
            "data-hungry, so use Wi-Fi where possible and lower the quality on mobile data. Pros: "
            "genuinely free and legal, no card required, and a deep on-demand library. Cons: "
            "ad breaks you cannot skip, region-dependent catalogue, and no local content. Best "
            "for movie lovers who want a free, legal Netflix alternative for international shows."
        ),
        "seo_title": "Pluto TV Free Movies & Live TV App | App Ustaad",
    },
    {
        "slug": "locket-widget-friends-photos",
        "name": "Locket Widget",
        "package": "com.locket.Locket",
        "developer": "Locket Labs, Inc.",
        "category": "social",
        "features": [
            "Home-screen widget showing friends' live photos",
            "Tap the widget to take and send a photo back",
            "Small circle: maximum 20 friends on the app",
            "Photos appear instantly on friends' widgets",
            "Free to use, with optional in-app purchases",
            "Made for close friends, family and besties",
        ],
        "review": (
            "Locket Widget takes the Snapchat idea of quick, unpolished photos and strips away "
            "everything else: you add a widget to your home screen, and whenever a friend sends a "
            "photo it appears there instantly, no app-opening or scrolling required. Tapping the "
            "widget opens the camera so you can send a picture back in seconds. The friend list is "
            "capped at 20 people, which keeps it a close circle of family, a partner or a few "
            "best friends rather than another public feed chasing followers. That small scale is "
            "the appeal for Pakistani users tired of noisy timelines, but it only works if your "
            "circle actually installs it, and the widget refresh depends on your launcher and "
            "battery settings, so photos can occasionally arrive late on aggressive budget-phone "
            "software. Treat it as a private channel, not a safe vault: only add people you "
            "trust, check the data-safety section and location permissions, and never send "
            "anything you would not want screenshotted. Pros: instant home-screen photos, no ads "
            "in your face, and a refreshingly small friend limit. Cons: useless without your "
            "circle on it, limited filters and editing, and widget delays on some phones. Best "
            "for couples and close friend groups who share daily moments."
        ),
        "seo_title": "Locket Widget App for Friends Photos | App Ustaad",
    },
    {
        "slug": "nova-video-downloader-saver",
        "name": "Video Downloader & Video Saver",
        "package": "nova.all.video.downloader",
        "developer": "Video Downloader & Video Player & Photo Downloader",
        "category": "utilities",
        "features": [
            "Auto-detects downloadable videos while you browse",
            "Built-in browser for social and video websites",
            "Multiple simultaneous download tasks supported",
            "Resolution choice where the source offers it",
            "Video cover preview before you download",
            "Saves common formats including MP4 and MP3",
        ],
        "review": (
            "Video Downloader & Video Saver, also known as Nova Video Downloader, is a "
            "browser-based downloader that detects videos on social and video websites and saves "
            "them to your phone for offline viewing. Its useful touches are practical ones: a "
            "cover preview before you commit to a download, a choice of resolution where the "
            "source offers one, several simultaneous tasks, and support for common formats "
            "including MP4 and audio. For Pakistani users on limited data packages, the sensible "
            "use is saving your own uploads, class recordings or other content you have the "
            "right to keep, then watching offline instead of streaming repeatedly. Be clear on "
            "the limits: like every Play Store downloader it does not download YouTube videos, "
            "some sites block detection entirely, and free downloaders of this kind carry ads "
            "and push upgrade prompts. Only save content you own or have permission to download, "
            "respect creators' rights, and never install a mod or premium-unlocked copy from an "
            "APK site. Pros: fast detection, parallel tasks, and resolution control to save "
            "storage. Cons: ads, inconsistent site support, and no YouTube downloads. Best for "
            "users who regularly save permitted videos for offline viewing on the go."
        ),
        "seo_title": "Nova Video Downloader & Saver App | App Ustaad",
    },
]

existing_slugs = {a['slug'] for a in data['apps']}
existing_pkgs = {a['package'] for a in data['apps']}
cats = {c['slug'] for c in data['categories']}
for a in new_apps:
    assert a['slug'] not in existing_slugs, a['slug']
    assert a['package'] not in existing_pkgs, a['package']
    assert a['category'] in cats, a['category']
    assert len(a['features']) >= 5, a['slug']
    words = len(a['review'].split())
    assert words >= 180, (a['slug'], words)
    assert len(a['seo_title']) <= 65, a['seo_title']
    print(a['slug'], words, 'words, seo_title', len(a['seo_title']), 'chars')

data['apps'].extend(new_apps)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('apps now', len(data['apps']), 'guides', len(data['guides']))
