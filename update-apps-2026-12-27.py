#!/usr/bin/env python3
"""App Ustaad daily update 2026-12-27: Premise, Reface, Video Downloader & Saver Lite + face-swap guide."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
data = json.load(open(PATH, encoding='utf-8'))

new_apps = [
    {
        "slug": "premise-earn-money-tasks",
        "name": "Premise - Earn Money for Tasks",
        "package": "com.premise.android.prod",
        "developer": "Premise Data Corp.",
        "category": "finance",
        "features": [
            "Paid surveys about your city and daily life",
            "Photo tasks: shop shelves, signs and local prices",
            "Location tasks that send you to nearby places",
            "Choose tasks by the time you have available",
            "Rewards added after each task is approved",
            "Cash-out options vary by country",
        ],
        "review": (
            "Premise is one of the few earning apps with a real business behind it: research firms and "
            "organisations pay ordinary people, called contributors, to collect ground-level information "
            "they cannot gather themselves. In practice that means short surveys from home, photo tasks "
            "such as a shop shelf or a price board, and location tasks that ask what is happening on a "
            "particular street in your city. For Pakistan the honest picture is mixed. Task availability "
            "depends entirely on whether a research project is running in your area, so weeks can pass "
            "with almost nothing to do, and cash-out methods differ by country, which matters because "
            "PayPal does not operate for Pakistani users. Check the payout options shown inside the app "
            "for your account before investing hours. Pros: a genuine company rather than a deposit "
            "scheme, tasks are simple and need no skill or investment, and you pick only the work that "
            "fits your day. Cons: earnings are pocket money at best, task supply in Pakistani cities is "
            "unpredictable, and location tasks cost mobile data and travel time. Best for students who "
            "want a legitimate side option and will treat it as a bonus, never as income to depend on. "
            "Never pay anyone who promises to unlock Premise tasks for a fee; real tasks never ask for money."
        ),
        "seo_title": "Premise Earn Money App Pakistan | App Ustaad",
    },
    {
        "slug": "reface-face-swap-editor",
        "name": "Reface: Face Swap, Face Editor",
        "package": "video.reface.app",
        "developer": "NEOCORTEXT, INC.",
        "category": "photography",
        "features": [
            "Face swap into trending videos and scenes",
            "Photo face swap and face changer tools",
            "AI hairstyle try-on and hair colour changer",
            "AI headshot and profile photo generator",
            "Gender swap and face morph effects",
            "AI dance video and meme templates",
        ],
        "review": (
            "Reface is the face-swap app behind many of the viral clips Pakistani users share on TikTok "
            "and WhatsApp: one clear selfie is enough to drop your face into a trending video scene, a "
            "movie moment or a dance template. The December 2026 version leans harder into AI tools, "
            "adding hairstyle try-on, hair colour changes, AI headshots for profile photos, gender swap "
            "and face morphs, so it now competes with Snapchat-style filter apps as much as with editors. "
            "Results look best with a front-facing, well-lit selfie, and processing happens online, so "
            "each swap uses mobile data. Read the subscription screen very carefully before tapping "
            "anything: the paid plan is billed weekly, reviewers repeatedly warn that the price jumps "
            "after the first week, and much of the library sits behind that paywall. Pros: swaps are fast "
            "and often convincing, templates follow current trends, and the hairstyle tools are genuinely "
            "fun before a salon visit. Cons: aggressive weekly subscription prompts, a free version "
            "limited enough to frustrate, and your face photos are uploaded for processing, so think "
            "before using family pictures. Best for creators who want shareable face-swap clips and will "
            "stay on the free tier with discipline. Cancel any trial immediately if you do not intend to pay."
        ),
        "seo_title": "Reface Face Swap App | App Ustaad",
    },
    {
        "slug": "video-downloader-saver-lite",
        "name": "Video Downloader & Saver Lite",
        "package": "free.video.downloader.converter.music.lite",
        "developer": "Shotcut Video Workshop",
        "category": "utilities",
        "features": [
            "Built-in browser with automatic video detection",
            "Download video and music in a few taps",
            "Supports MP4, MKV, MOV, WEBM, MP3 and more formats",
            "Convert downloaded video into audio",
            "Lightweight build for low-storage phones",
            "Organised private library for saved files",
        ],
        "review": (
            "Video Downloader & Saver Lite is a new December 2026 entry in the category Pakistani users "
            "search for most, and its pitch is simple: a small, fast downloader that does not eat the "
            "storage of a budget Infinix, Tecno or Redmi phone. You browse inside the app, play the "
            "video so it is detected automatically, then tap download and choose a format or quality. It "
            "handles the common formats, MP4, MKV, MOV and WEBM for video and MP3 or M4A for audio, and "
            "can convert a downloaded video into an audio file, which suits users who save lectures, "
            "naats or podcast clips for offline listening during load-shedding or travel. Being brand "
            "new cuts both ways: updates are frequent, but the app has a short track record, so expect "
            "occasional bugs and check permissions after each update. Like every Play Store downloader, "
            "it does not support YouTube downloads, and you should only save content you own or have "
            "permission to keep. Pros: genuinely light and quick to learn, format choice helps on small "
            "storage, and video-to-audio conversion is built in. Cons: new apps in this category are "
            "often removed or change behaviour, ads fund the free version, and detection fails on some "
            "sites. Best for users who need an occasional offline save and prefer a lite tool over a "
            "heavy download manager. Keep a proven backup downloader installed in case this one disappears."
        ),
        "seo_title": "Video Downloader & Saver Lite App | App Ustaad",
    },
]

new_guide = {
    "slug": "best-face-swap-ai-photo-apps-pakistan-2026",
    "title": "Best Face Swap & AI Photo Apps in Pakistan 2026",
    "excerpt": (
        "Face swap clips and AI selfies are everywhere on Pakistani TikTok and WhatsApp. "
        "Here are the apps worth installing, what each one does best, and the subscription traps to avoid."
    ),
    "content": "\n".join([
        "1. Reface — best for viral face swap videos: one clear selfie drops your face into trending scenes, dance templates and movie moments, and the newer AI tools add hairstyle try-on and headshots. The catch is the weekly subscription, so read every payment screen and stay on the free tier unless you truly want to pay. Our review: /apps/reface-face-swap-editor/.",
        "2. FaceApp — best for age and style filters: the long-running favourite for old-age, young and hairstyle transformations of a single portrait. Results are polished, but the best filters sit behind a subscription and photos are processed online, so avoid uploading sensitive family pictures. Our review: /apps/faceapp/.",
        "3. Hypic — best free photo editor with AI effects: from the CapCut team, built for editing selfies after you take them, with trendy filters, makeup and natural retouching with an intensity slider. A good pick if you want the Snapchat look on photos already in your gallery. Our review: /apps/hypic/.",
        "4. B612 — best live selfie camera: real-time beauty filters, AR stickers and effects while you shoot, closer to Snapchat than to an editor. Works well on mid-range phones and needs no social account. Our review: /apps/b612-ai-photo-video-editor/.",
        "5. SNOW — best for AR stickers and AI profile images: a camera app with face filters and AI-generated profile pictures that suit WhatsApp and Instagram display photos. Check which effects are free before building a whole set. Our review: /apps/snow-ai-profile/.",
        "6. PICNIC — best for outdoor photos: its AI swaps a washed-out, hazy sky for a clean blue or sunset one, which fixes the most common problem in Pakistani rooftop and park photos, and its templates suit Instagram carousels. Our review: /apps/picnic-ai-editor-sky-filter/.",
        "7. AirBrush — best for gentle retouching: skin smoothing, blemish removal and makeup tools that keep faces looking like themselves, useful for profile and CV photos. Keep the strength moderate so results stay believable. Our review: /apps/airbrush-face-photo-editor/.",
        "Safety rules before you install any of them — only download from the official Google Play links in our reviews, never from APK sites; check whether a trial converts into a weekly charge and cancel it the same day if you will not pay; remember your face photo is usually uploaded to a server for AI processing, so read the privacy section; and never face-swap another person into a clip without their permission, because sharing it can cause real harm and legal trouble in Pakistan.",
    ]),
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
print('guide words:', len(new_guide['content'].split()))

data['apps'].extend(new_apps)
data['guides'].append(new_guide)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('totals:', len(data['apps']), 'apps /', len(data['guides']), 'guides')
