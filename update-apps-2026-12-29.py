#!/usr/bin/env python3
"""App Ustaad daily update 2026-12-29: YouGov, mjunoon, SHOQ, Perfect365 SoReal AI + survey guide."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
data = json.load(open(PATH, encoding='utf-8'))

new_apps = [
    {
        "slug": "yougov-surveys-rewards",
        "name": "YouGov - Surveys & Rewards",
        "package": "com.yougov.mobile.online",
        "developer": "YouGov PLC",
        "category": "finance",
        "features": [
            "Opinion surveys on brands, politics and daily life",
            "Points for every completed survey, tracked in the app",
            "Rewards claimed inside the app at the local threshold",
            "Pakistan is an official YouGov panel market",
            "Optional YouGov Pulse study, only with your consent",
            "Free to join, no deposit or activation fee",
        ],
        "review": (
            "YouGov is the official app of the British market research company YouGov PLC, and Pakistan "
            "is one of its panel markets, which already puts it ahead of the many earning apps circulating "
            "on WhatsApp that have no real company behind them. The idea is simple: you complete your "
            "profile, wait for survey invitations matched to you, answer questions about brands, shopping, "
            "entertainment and public issues, and collect points that you exchange for rewards once you "
            "reach the threshold shown in your account. The honest catch for Pakistan is the payout route. "
            "Points are not cash, the local reward catalogue is only visible inside your own account, and "
            "PayPal does not offer receiving accounts here, so check exactly which gift cards or vouchers "
            "your account offers before investing weeks of spare minutes. Survey supply is irregular, "
            "points build slowly, and the optional Pulse study asks for accessibility and VPN access, "
            "which you should only grant if you fully understand it. Pros: a genuine research firm, free "
            "to join with no deposit, and surveys that are usually more interesting than tap-to-earn "
            "tasks. Cons: slow points, an unclear local reward list, and long gaps between invitations. "
            "Best for patient students treating it as pocket money, never as income. Never pay anyone "
            "promising YouGov accounts or faster payouts; the real app never asks for money."
        ),
        "seo_title": "YouGov Surveys & Rewards App Pakistan | App Ustaad",
    },
    {
        "slug": "mjunoon-live-tv-news",
        "name": "mjunoon: Live TV, News",
        "package": "com.convex.mjunoon.TV",
        "developer": "Convex Interactive Pvt Limited",
        "category": "entertainment",
        "features": [
            "Licensed live Pakistani TV and radio channels, free",
            "News, entertainment, regional and religious channels",
            "Turkish dramas dubbed in Urdu on channels like TV One",
            "Kids, music and movie channels in one guide",
            "Optional Plus tier: ad-free with 7-day rewind",
            "Plus listed at Rs 25/week, Rs 99/month, Rs 999/year",
        ],
        "review": (
            "mjunoon is a Pakistani live TV app from Convex Interactive that bundles licensed channels "
            "into one free guide, which makes it a sensible legal alternative to the random live-TV APKs "
            "shared in Facebook groups. The line-up leans local: news channels such as Samaa, Abb Takk "
            "and GNN, entertainment like TV One and Urdu 1 with Turkish serials dubbed in Urdu, regional "
            "Sindhi, Pashto and Punjabi stations, religious channels including Madani Channel, plus kids "
            "and music options and a few international news feeds. Watching is free with ads, and the "
            "optional Plus tier, listed on the Play Store at Rs 25 a week, Rs 99 a month or Rs 999 a "
            "year with a short free trial, removes in-app ads and adds seven-day rewind, though ads "
            "inside the channel feed itself remain. Most content is restricted to Pakistan, channel "
            "availability changes with licensing, and live streams will buffer on weak mobile data, so "
            "Wi-Fi or a good 4G signal matters. Pros: genuinely free legal channels, a strong regional "
            "mix other apps skip, and a cheap Plus tier in rupees. Cons: ads on the free plan, a dated "
            "interface, and sports rights that come and go by season. Best for households replacing a "
            "second TV with a phone, especially for news and Urdu-dubbed dramas."
        ),
        "seo_title": "mjunoon Live TV App Pakistan Free | App Ustaad",
    },
    {
        "slug": "shoq-live-tv-ptcl",
        "name": "SHOQ - Live TV, News, Sports",
        "package": "com.parsifal.shoq",
        "developer": "Pakistan Telecommunication Company Limited",
        "category": "entertainment",
        "features": [
            "PTCL streaming: live TV, news, sports and dramas",
            "Pakistani favourites plus movies and K-dramas",
            "Download and watch offline",
            "Full HD streaming at no extra cost",
            "Parental controls for younger viewers",
            "Register up to 5 devices, stream on multiple screens",
        ],
        "review": (
            "SHOQ is PTCL's own streaming app, and it makes the most sense for people who already have a "
            "PTCL connection, because Shoq TV is bundled with many Flash Fiber and broadband packages at "
            "no extra cost. Inside you get live Pakistani channels, news and sports, local dramas, "
            "movies, series and Korean dramas, with downloads for offline viewing, full HD playback and "
            "parental controls, and you can register several devices for the family. If you are not a "
            "PTCL customer you can still subscribe on its own, with app plans reported around Rs 300 a "
            "month for Premium before tax, payable through a PTCL bill, Ufone balance or an MDN account "
            "number paid via Easypaisa or JazzCash, plus cheaper Lite, weekly and daily options. Check "
            "the current price inside the app before paying, because PTCL's own pages have shown "
            "different figures. The app line-up is smaller than the Shoq TV box channel list, and users "
            "have reported some sports channels missing or not playing at times. Pros: one legal app for "
            "live TV and on-demand shows, offline downloads, and no extra cost on many PTCL packages. "
            "Cons: it is a paid service rather than free, and the channel bouquet changes. Best for "
            "PTCL households who want TV on phones and tablets around the home."
        ),
        "seo_title": "SHOQ PTCL Live TV App Pakistan | App Ustaad",
    },
    {
        "slug": "perfect365-soreal-ai",
        "name": "Perfect365 SoReal AI",
        "package": "com.perfect365.ai",
        "developer": "Perfect365, Inc.",
        "category": "photography",
        "features": [
            "One-tap AI selfie enhancement with face detection",
            "AI avatars in glam, night-out, warrior and more styles",
            "AI effects: magazine, movie poster, neon, golden hour",
            "Virtual makeup with accurate feature placement",
            "Copy a filter look from another photo",
            "Made for Instagram, TikTok, Facebook and Snapchat posts",
        ],
        "review": (
            "Perfect365 SoReal AI is the AI selfie and avatar maker from the team behind the long-running "
            "Perfect365 makeup app, aimed squarely at the Snapchat and TikTok look. One tap enhances a "
            "selfie using face detection, and the AI avatar styles turn a single photo into glam, "
            "night-out, fresh or warrior portraits, while effects such as magazine covers, movie "
            "posters, neon lights and golden hour give ready-made posts for Instagram, WhatsApp status "
            "and Facebook. The virtual makeup placement is the strongest part, because the original app "
            "was built for exactly that, and you can copy a filter style from a photo you like instead "
            "of hunting through menus. The catches are familiar for this category: the best avatar packs "
            "and effects sit behind a subscription, so read every payment screen and cancel trials in "
            "the Play Store if you do not want to pay, and your photos are processed online, so avoid "
            "uploading sensitive family pictures. Results also depend on a clear, front-facing photo; "
            "blurry group shots produce strange faces. Pros: polished makeup and avatar results, fast "
            "one-tap flow, and effects matched to current social trends. Cons: subscription pressure "
            "and online photo processing. Best for profile pictures and status posts when you want the "
            "Snapchat style without a Snapchat account."
        ),
        "seo_title": "Perfect365 SoReal AI Selfie App | App Ustaad",
    },
]

new_guide = {
    "slug": "best-paid-survey-apps-pakistan-2026",
    "title": "Best Paid Survey Apps in Pakistan 2026",
    "excerpt": "Real survey panels that accept Pakistanis, how each one actually pays, and the deposit scams to delete on sight.",
    "content": (
        "Paid surveys will never replace a salary, but a few genuine research panels do accept Pakistan "
        "and pay small amounts for spare minutes. These are the ones with a real company, a Play Store "
        "listing and no deposit. 1. MOBROG — best overall: a German research firm with a Pakistan panel, "
        "the reward shown in cash before each survey and withdrawal from around $5 via Skrill, bank or "
        "vouchers; PayPal does not receive money in Pakistan, so plan your payout route first. Our "
        "review: /apps/mobrog-paid-surveys/. 2. YouGov — best for interesting questions: the British "
        "research company's app pays points for opinion surveys on brands and public issues; check the "
        "reward catalogue inside your own account before counting on any payout. Our review: "
        "/apps/yougov-surveys-rewards/. 3. AttaPoll — best for short phone surveys: quick surveys and "
        "offers in one app, though whether Pakistani accounts can cash out smoothly should be tested "
        "with a small first withdrawal. Our review: /apps/attapoll-surveys/. 4. Premise — best if you "
        "are already out of the house: paid field tasks such as price checks and photos, but confirm "
        "live paid tasks exist in your city before travelling for one. Our review: "
        "/apps/premise-earn-money-tasks/. Honest rules for all of them: screening questions can reject "
        "you partway with no reward, invitations come in bursts, and balances build slowly, so treat "
        "this as pocket money. Delete any app that asks for a deposit, activation fee or upgrade payment "
        "before withdrawal, never pay anyone selling survey accounts or referrals, and use a separate "
        "email for panels so invitations do not bury your main inbox."
    ),
}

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
assert new_guide['slug'] not in {g['slug'] for g in data['guides']}
assert len(new_guide['content'].split()) >= 150, len(new_guide['content'].split())
print('guide words:', len(new_guide['content'].split()))

data['apps'].extend(new_apps)
data['guides'].append(new_guide)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('totals:', len(data['apps']), 'apps /', len(data['guides']), 'guides')
