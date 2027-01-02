#!/usr/bin/env python3
"""App Ustaad daily update 2027-01-02: Halo Mini earning, Crunchyroll streaming, Abtali kids habits, Loop Habit Tracker. No guide (guide added 2027-01-01)."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
data = json.load(open(PATH, encoding='utf-8'))

new_apps = [
    {
        "slug": "halo-mini-play-earn-cash",
        "name": "Halo Mini: Play to Earn Cash",
        "package": "world.humanlabs.rewarded",
        "developer": "Human Labs",
        "category": "finance",
        "features": [
            "Tap, scratch-card and lucky-spin mini games under a minute each",
            "Reward boxes opened by playing and watching short ads",
            "Coins redeemable for mobile airtime topped up to your number",
            "Gift cards and virtual prepaid cards in the reward catalogue",
            "Game credits such as Free Fire and PUBG in some regions",
            "Free to play, no entry fee, purchase or ID check stated",
        ],
        "review": (
            "Halo Mini is a new play-to-earn rewards app built around very short games: tap a "
            "character to crack reward boxes, scratch cards, or spin a wheel, watching a short "
            "ad for most of the coins. Rounds take under a minute, so it fits bus rides and "
            "queues, and there is no entry fee, opponent or money at risk. For Pakistani users "
            "the realistic reward is mobile load: the app lists airtime top-ups for local "
            "networks alongside gift cards and virtual prepaid cards, while its headline PayPal "
            "cash-out is useless here because PayPal cannot receive money in Pakistan. Check the "
            "reward catalogue inside your own account before playing seriously, because rewards "
            "vary by region and the app does not publish Pakistan load amounts upfront. Be "
            "honest about the maths too: the coins are paid for by the ads you watch, so on a "
            "small data bundle the data can cost more than the load you earn, and points can "
            "expire if the account sits unused. Treat it as free load for spare minutes, never "
            "income, redeem the smallest reward first to prove it pays, and delete any copy "
            "that asks for a deposit. Pros: no fee or ID check, quick rounds, and airtime "
            "rewards that suit Pakistan. Cons: ad-heavy, slow coin build-up, and regional "
            "rewards that may not match the store screenshots. Best for patient users on Wi-Fi "
            "who want occasional free load."
        ),
        "seo_title": "Halo Mini Play to Earn App Pakistan | App Ustaad",
    },
    {
        "slug": "crunchyroll-anime-streaming",
        "name": "Crunchyroll: Anime Streaming",
        "package": "com.crunchyroll.crunchyroid",
        "developer": "Crunchyroll, LLC",
        "category": "entertainment",
        "features": [
            "Huge anime library: One Piece, Solo Leveling, Frieren and more",
            "New episodes shortly after they air in Japan for members",
            "Subbed and dubbed options, availability varies by title",
            "Crunchylists to save favourites and build episode playlists",
            "Offline downloads on Mega Fan and Ultimate Fan plans",
            "Free to install, with premium membership for ad-free viewing",
        ],
        "review": (
            "Crunchyroll is the world's biggest dedicated anime streaming service, and for "
            "Pakistani anime fans it is the legal alternative to the pirate sites that fill "
            "search results. The catalogue runs to thousands of titles, from One Piece and "
            "Attack on Titan to newer hits like Solo Leveling and Frieren, with episodes "
            "subbed and, for many series, dubbed. Members get new episodes shortly after they "
            "air in Japan, ad-free playback, and on the higher Mega Fan and Ultimate Fan plans "
            "offline downloads for bus journeys and load-shedding hours. Be clear-eyed about "
            "the free side, though: Crunchyroll is mainly a paid membership service, the free "
            "selection is limited and carries ads, and exactly which titles and subtitle "
            "languages are licensed for Pakistan can differ from screenshots taken in other "
            "countries, so browse the catalogue in your own account before paying. Check the "
            "rupee price and renewal terms on the Google Play payment screen, and remember "
            "memberships auto-renew unless cancelled in Play subscriptions. Streaming in high "
            "quality also uses serious mobile data, so downloads on Wi-Fi are the budget "
            "option. Pros: the largest legal anime library, fast simulcast episodes, and "
            "offline viewing on higher plans. Cons: best content needs a paid plan, regional "
            "catalogue gaps, and heavy data use. Best for serious anime fans who want new "
            "episodes legally instead of risky streaming sites."
        ),
        "seo_title": "Crunchyroll Anime Streaming App | App Ustaad",
    },
    {
        "slug": "abtali-kids-habits-chores",
        "name": "Abtali: Kids Habits & Chores",
        "package": "com.abtali.app",
        "developer": "Abtali",
        "category": "lifestyle",
        "features": [
            "Daily routine turned into hero missions for children aged 3+",
            "Stars for completed tasks, saved toward parent-set rewards",
            "Kid Mode with big buttons, no ads, prices or stranger chat",
            "Parent Mode behind a PIN to approve missions and edit rewards",
            "Prayer, recitation and politeness included in the task list",
            "Fajr challenge, streaks, stickers and a daily surprise box",
        ],
        "review": (
            "Abtali is a new parenting app that spread quickly among Pakistani mothers in late "
            "December 2026, climbing the local Parenting chart within days of launch. It turns "
            "a child's day into a road of missions — brush teeth, pack the school bag, finish "
            "homework, sleep on time — guided by a cartoon hero the child picks or builds, "
            "complete with cape, thobe or headscarf. Each finished mission earns stars after a "
            "parent approves it, and stars are saved toward real rewards the parents set, like "
            "ice cream, a park trip or extra play time. What makes it different for Pakistani "
            "families is that prayer, recitation and good manners sit on the same task list, "
            "and there is even a Fajr wake-up challenge with milestone rewards. Kid Mode has no "
            "ads, prices or chat, and parent settings sit behind a PIN. The catches: the app is "
            "only in English and Arabic so far, with no Urdu yet, the free plan covers one "
            "child, and extra children, a second parent and unlimited missions need the Premium "
            "subscription after a 30-day free trial with no card required. Check the rupee "
            "price on the Play payment screen before subscribing. Pros: calm visual routines, "
            "Islamic habits built in, and a safe ad-free child side. Cons: no Urdu, and "
            "multi-child families must pay. Best for parents of 3-to-10-year-olds building "
            "morning and prayer routines."
        ),
        "seo_title": "Abtali Kids Habits & Chores App | App Ustaad",
    },
    {
        "slug": "loop-habit-tracker",
        "name": "Loop Habit Tracker",
        "package": "org.isoron.uhabits",
        "developer": "Alinson Santos Xavier",
        "category": "lifestyle",
        "features": [
            "Unlimited habits with no paywall or in-app purchases",
            "Flexible schedules: daily, every other day, three times a week",
            "Habit score formula that rewards consistency over perfection",
            "Detailed charts, streaks and statistics for every habit",
            "Completely ad-free, open source and works fully offline",
            "No account needed; export data to CSV or SQLite anytime",
        ],
        "review": (
            "Loop Habit Tracker is the habit app to install if your New Year resolution list is "
            "longer than your patience for subscriptions. It is completely free, open source "
            "and ad-free, with no account, no in-app purchases and no limit on how many habits "
            "you track — a rare combination when most habit apps lock the useful parts behind "
            "a monthly fee. Habits can follow flexible schedules, such as three times a week or "
            "every other day, and measurable goals like glasses of water or pages read are "
            "supported alongside simple yes-or-no habits. Its habit score is the clever part: "
            "instead of breaking a streak and making you quit after one missed day, the score "
            "rises with consistency and only dips slightly when you slip, which suits real "
            "Pakistani routines where load-shedding, guests and family duties interrupt plans. "
            "Everything works offline and stays on your phone, and you can export your data to "
            "a spreadsheet whenever you like. The trade-offs are plain: there is no cloud sync "
            "or iPhone version, the design is minimal rather than gamified, and reminders are "
            "simple. Back up your export before changing phones. Pros: truly free with "
            "unlimited habits, forgiving scoring, and full privacy offline. Cons: Android only, "
            "no sync, and a plain interface. Best for anyone starting 2027 habits without "
            "paying a subscription."
        ),
        "seo_title": "Loop Habit Tracker Free App | App Ustaad",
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
