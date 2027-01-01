#!/usr/bin/env python3
"""App Ustaad daily update 2027-01-01: Prime Opinion earning, A Sports streaming, SODA camera, All Video Downloader + January guide."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
data = json.load(open(PATH, encoding='utf-8'))

new_apps = [
    {
        "slug": "prime-opinion-paid-surveys",
        "name": "Prime Opinion: Earn Money App",
        "package": "com.primeopinion.appname",
        "developer": "Prime Opinion AB",
        "category": "finance",
        "features": [
            "Paid surveys with time and reward shown upfront",
            "Points balance: 1,000 points equals $1 on its site",
            "First cash-out from $5, later rewards from $1",
            "Game goals and app offers alongside surveys",
            "Referral earnings from friends' survey points",
            "Free to join for adults, no deposit required",
        ],
        "review": (
            "Prime Opinion is a Swedish-run paid survey app from Prime Opinion AB, part of the "
            "Prime Insights group, and Pakistan is among the countries its panel serves. You "
            "answer surveys matched to your profile, and each one shows its estimated length and "
            "reward before you start, which makes it easier to skip poor-value surveys than on "
            "apps that hide the pay. Points build into one balance, with game goals and app "
            "offers as extra ways to earn, and the first cash-out opens at $5. The honest "
            "Pakistan warning is the payout menu: the headline routes are PayPal, gift cards and "
            "similar international rewards, and PayPal cannot receive money in Pakistan, so "
            "before investing weeks of evenings, sign up free and check exactly which rewards "
            "your own Pakistani account can actually claim. Expect the usual survey reality too: "
            "screening questions can reject you partway, invitations arrive in bursts, game "
            "offers sometimes fail to track, and an identity check may be required before "
            "payout. Treat it as pocket money, never income, and delete any look-alike app that "
            "asks for a deposit or activation fee. Pros: a real company, rewards shown upfront, "
            "and no joining fee. Cons: payout options are awkward from Pakistan, screen-outs "
            "waste time, and earnings build slowly. Best for patient users with spare minutes "
            "who check the reward catalogue first."
        ),
        "seo_title": "Prime Opinion Paid Survey App Pakistan | App Ustaad",
    },
    {
        "slug": "a-sports-live-cricket-pakistan",
        "name": "A Sports",
        "package": "com.aryservicesltd.arysports",
        "developer": "ARY SERVICES LIMITED",
        "category": "entertainment",
        "features": [
            "Official app of ARY's A Sports HD channel",
            "Live scores from cricket and other sports",
            "Exclusive interviews with players and experts",
            "Latest sports news and happenings in one feed",
            "Free on Google Play from ARY Services",
            "Companion to ARY Plus for drama viewers",
        ],
        "review": (
            "A Sports is the official app of ARY's sports channel, billed as Pakistan's first HD "
            "sports channel, and it is the legal companion to the ARY Plus drama app rather than "
            "another unofficial streaming copy. Inside you get live scores, exclusive interviews "
            "and the latest sports happenings, which makes it handy on match days when you are "
            "away from a TV and want the score and the story around the game in one place. Be "
            "clear about what it is not: it is not a guaranteed free live-match stream for "
            "every series. Broadcast rights change from tournament to tournament, and Play "
            "Store reviews include plenty of complaints from users who expected live video and "
            "found scores and news instead, plus registration prompts they did not want. For "
            "actual live cricket on your phone in Pakistan, Tamasha and Tapmad remain the "
            "streaming apps to check first, while A Sports works best alongside the TV channel "
            "itself. Install only the listing by ARY SERVICES LIMITED and never a mod or "
            "premium-unlocked copy from an APK site. Pros: official ARY source, live scores and "
            "interviews together, and free to install. Cons: live streaming is inconsistent, "
            "registration prompts annoy, and rights decide what you can watch. Best for Pakistan "
            "cricket fans who follow A Sports coverage and want scores fast."
        ),
        "seo_title": "A Sports App Live Scores Pakistan | App Ustaad",
    },
    {
        "slug": "soda-natural-beauty-camera",
        "name": "SODA - Natural Beauty Camera",
        "package": "com.snowcorp.soda.android",
        "developer": "SNOW Corporation",
        "category": "photography",
        "features": [
            "Real-time beauty effects while you shoot",
            "Filters combined with makeup in one tap",
            "Blemish-free skin touch-ups in the preview",
            "Portrait effect with tap-to-focus control",
            "High-resolution mode for sharper selfies",
            "Face shaping tools including contour and smile",
        ],
        "review": (
            "SODA is the quiet, natural-looking member of SNOW Corporation's camera family, "
            "sitting alongside B612 and SNOW for users who want a Snapchat-style selfie without "
            "the heavy cartoon look. Its whole idea is getting the shot right in the camera: "
            "skin touch-ups, makeup and colour filters are applied in real time in the preview, "
            "so what you see is close to what you post, with a portrait effect and a "
            "high-resolution mode when you want a sharper result. That suits Pakistani users "
            "who share selfies on WhatsApp, Instagram and TikTok and are tired of editing every "
            "photo afterwards in a second app. The catches are familiar ones. Some filters and "
            "face tools sit behind the paid VIP upgrade, and reviewers complain the app can "
            "open on a pro filter by default, so check which filter is selected before your "
            "first shot. Beauty cameras also process your face, so read the data-safety section, "
            "keep location tagging off unless you need it, and never upload sensitive photos to "
            "unknown AI editors. Pros: natural results straight from the camera, fast one-tap "
            "makeup and filters, and a high-resolution mode. Cons: paid filters, a large app "
            "size, and face-processing privacy trade-offs. Best for selfie lovers who want a "
            "clean, natural look with no editing step."
        ),
        "seo_title": "SODA Natural Beauty Camera App | App Ustaad",
    },
    {
        "slug": "all-video-downloader-colour-sky",
        "name": "All Video Downloader",
        "package": "com.video.download.videodownloader.storydownloader.savevideos",
        "developer": "Colour Sky Studio",
        "category": "utilities",
        "features": [
            "Downloads videos in HD, Full HD and 4K where offered",
            "Fast download engine for social media videos",
            "Simple interface built around pasting a link",
            "Saves videos for offline viewing on your phone",
            "Free on Google Play with ads",
            "Does not support YouTube downloads, per Play policy",
        ],
        "review": (
            "All Video Downloader by Colour Sky Studio is one of the long-running downloader "
            "apps Pakistani users keep installed for saving social media videos to watch "
            "offline. The pitch is straightforward: paste or open a video link, pick the "
            "quality the source offers, including HD, Full HD and up to 4K, and save it to your "
            "phone instead of streaming it again and again on a limited data package. That "
            "makes sense for your own uploads, class recordings and other content you have the "
            "right to keep, especially on journeys where mobile signals drop. Keep expectations "
            "honest, though. Like every downloader allowed on Google Play, it does not "
            "download YouTube videos, some websites and private accounts block downloading "
            "entirely, and free downloaders of this kind carry ads and upgrade prompts. High "
            "quality also means large files, so check your free storage before saving 4K "
            "clips. Only download content you own or have permission to save, respect "
            "creators' rights, and never install a mod or premium-unlocked copy from an APK "
            "site. Pros: quality choices up to 4K, a simple link-based flow, and offline "
            "viewing that saves repeat data use. Cons: ads, no YouTube support, and site "
            "support that varies. Best for users who regularly save permitted videos for "
            "offline viewing."
        ),
        "seo_title": "All Video Downloader App HD Saver | App Ustaad",
    },
]

new_guide = {
    "slug": "best-new-apps-pakistan-january-2027",
    "title": "Best New Apps to Try in Pakistan January 2027",
    "excerpt": "Start 2027 with four verified picks: a survey earner, ARY's sports app, a natural selfie camera and an HD video downloader.",
    "content": (
        "A new year is a good time to clean up your home screen and try only apps that are "
        "verified on Google Play, free to install and actually useful in Pakistan. These four "
        "January picks cover earning, sports, selfies and offline video, with the honest "
        "catches stated before you install. 1. Prime Opinion — best for spare-minute surveys: "
        "a Swedish survey panel that accepts Pakistan and shows each survey's reward upfront, "
        "but check the reward catalogue in your own account first because PayPal cannot "
        "receive money here. Our review: /apps/prime-opinion-paid-surveys/. 2. A Sports — best "
        "for cricket scores: ARY's official sports app with live scores and exclusive "
        "interviews; treat it as a scores and news companion, not a guaranteed free live "
        "stream for every series. Our review: /apps/a-sports-live-cricket-pakistan/. 3. SODA "
        "— best natural selfie camera: SNOW Corporation's beauty camera applies makeup, "
        "filters and skin touch-ups in real time, so selfies need no second editing app; some "
        "filters are paid. Our review: /apps/soda-natural-beauty-camera/. 4. All Video "
        "Downloader — best for offline saving: saves permitted social videos in HD up to 4K "
        "where the source offers it, which saves repeat streaming on limited data packages; "
        "like all Play Store downloaders it does not do YouTube. Our review: "
        "/apps/all-video-downloader-colour-sky/. Two rules for every new app this year: "
        "install only the official Google Play listing by the real developer, never an APK or "
        "mod copy, and delete any earning app that asks for a deposit before withdrawal."
    ),
}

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

assert new_guide['slug'] not in {g['slug'] for g in data['guides']}
gwords = len(new_guide['content'].split())
assert gwords >= 150, gwords
print(new_guide['slug'], gwords, 'words')

data['apps'].extend(new_apps)
data['guides'].append(new_guide)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('apps now', len(data['apps']), 'guides', len(data['guides']))
