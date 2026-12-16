#!/usr/bin/env python3
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
d = json.load(open(PATH))
existing = {a['slug'] for a in d['apps']} | {g['slug'] for g in d['guides']}
pkgs = {a.get('package') for a in d['apps']}

new_apps = [
 {
  "slug": "silver-palace",
  "name": "Silver Palace",
  "category": "gaming",
  "developer": "Elementa Games",
  "package": "com.elementagames.silverpalace.google",
  "seo_title": "Silver Palace Download — Open-World Detective RPG | App Ustaad",
  "seo_description": "Silver Palace launched on Google Play on 14 December 2026 after 35 million pre-registrations. Unreal Engine 5 open-world detective RPG, free to play with in-app purchases.",
  "features": [
   "Open-world detective action RPG set in the city of Silvernia",
   "Built on Unreal Engine 5 with console-style graphics",
   "Play as a detective solving cases between real-time battles",
   "Free launch rewards including a 5-star character, Cynthia II",
   "Also on PC and PS5, so progress can continue off the phone",
   "Free to play, with in-app purchases including random items"
  ],
  "review": "Silver Palace is the biggest Android launch of December 2026: Elementa Games opened the servers on 14 December after more than 35 million pre-registrations, and the Play listing already shows over a million installs. You play a detective in Silvernia, mixing case-solving and exploration with fast character-based combat, all rendered in Unreal Engine 5. Pros: the graphics are genuinely console-grade for a phone game; the launch rewards are generous, with a free 5-star character and well over a hundred banner draws earnable in the opening weeks; and because it is also on PC and PS5, Pakistani players with a weak phone can still play on a bigger screen. Cons: this is a heavy game — expect a very large in-app download after the store install, so use Wi-Fi and keep plenty of free storage; it really wants a flagship-class phone with lots of RAM, and budget Infinix or Tecno models will struggle; and like other gacha RPGs it sells random-item pulls, so set a spending limit first. Best for gamers with a strong phone who want a proper open-world RPG, not a casual time-killer."
 },
 {
  "slug": "manifesto-capitalism-roguelike",
  "name": "MANIFESTO Capitalism Roguelike",
  "category": "gaming",
  "developer": "No More Robots",
  "package": "com.breakpointgames.manifesto",
  "seo_title": "MANIFESTO Capitalism Roguelike Download — Office Sim Game | App Ustaad",
  "seo_description": "MANIFESTO Capitalism Roguelike is December 2026's breakout Android game: a satirical office-management roguelike, free to start with a one-time unlock and no ads.",
  "features": [
   "Satirical office-management sim: run a company, hit impossible sales targets",
   "Roguelike runs — every failed quarter teaches you a new trick",
   "Hire staff, stack power-ups and combine effects to juice the numbers",
   "Dark, funny writing about corporate life from Breakpoint Games",
   "No ads at all, per the Play listing",
   "Play the beginning free; one in-app purchase unlocks the full game"
  ],
  "review": "MANIFESTO Capitalism Roguelike is the surprise hit of December 2026 — it passed a million Google Play downloads within about ten days of its 4 December release and topped global trending charts. You are the new CEO of a company that exists only to make money: hire employees, push them to hit unrealistic sales targets, stack power-ups, and when the quarter collapses, start again smarter, roguelike-style. Pros: the humour lands if you have ever worked in an office; there are no ads, which is rare for a trending free game; and the pricing is honest — the start is free and a single one-time purchase unlocks everything, instead of endless coin packs. Cons: the early Play rating sits around 3.3-3.4 stars, so launch bugs and difficulty spikes are real, even though the developer is patching fast; the full game is not free, so budget for the unlock if the demo hooks you; and the jokes are in English, so some satire may not land for every player. Best for anyone who likes management sims and dark comedy in short sessions."
 },
 {
  "slug": "claude-duet",
  "name": "Claude Duet",
  "category": "ai",
  "developer": "Anthropic, PBC",
  "package": "com.anthropic.aibo",
  "seo_title": "Claude Duet Download — Anthropic Proactive AI Agent | App Ustaad",
  "seo_description": "Claude Duet is Anthropic's proactive AI agent app, out of research preview since 10 December 2026. Morning briefs and task help for paid Claude plans.",
  "features": [
   "Proactive AI agent: sends a morning brief before you ask",
   "Prepares you for meetings and starts first drafts of your work",
   "Uses your Claude memory, skills and connected apps for context",
   "Works on its own cloud computer and browser while your phone is idle",
   "Checks with you before sensitive actions like sending mail or paying",
   "Included with Claude Pro, Max, Ultra and Team plans"
  ],
  "review": "Claude Duet is Anthropic's newest app and a different idea from the regular Claude chatbot: instead of waiting for your question, it checks the tools you have connected — email, calendar and more — and comes to you with a morning brief, meeting prep and first drafts. It left research preview on 10 December 2026 with no waitlist in over 150 countries, and the Play listing showed about 3.7 stars from a few hundred early reviews at our check. Pros: it genuinely saves time if your work lives in email and documents; it asks before sensitive actions like sending a message or making a payment; and it is included in existing paid Claude plans at no extra charge. Cons: there is no free plan — you need Claude Pro or higher, which is a real monthly cost in rupees; availability depends on your billing country, so Pakistani subscribers should confirm inside the app before paying; and heavy tasks eat the same usage limits as the rest of Claude. Best for professionals already paying for Claude who want an assistant that starts work on its own."
 },
 {
  "slug": "video-player-status-saver",
  "name": "Video Player - Status Saver",
  "category": "utilities",
  "developer": "Innovate AI",
  "package": "com.valortechnologies.statussaver",
  "seo_title": "Video Player - Status Saver Download — Save WhatsApp Status | App Ustaad",
  "seo_description": "Video Player - Status Saver combines an HD video player with one-tap WhatsApp status saving. Over a million installs since its 10 December 2026 Play launch.",
  "features": [
   "Save photo and video statuses to your gallery in one tap",
   "Built-in HD video player for MP4, MKV, AVI, MOV and more",
   "Preview statuses inside the app before saving them",
   "Gesture controls: double-tap to seek, swipe for brightness",
   "Smart gallery that organises all videos on your phone",
   "Quick repost and share of saved statuses"
  ],
  "review": "Video Player - Status Saver is one of the fastest-rising utility apps on Google Play this month, passing a million installs within days of its 10 December 2026 release. It combines two things Pakistani users install separately all the time: a status saver for keeping WhatsApp photo and video statuses before they vanish, and a full HD video player for the files already on your phone. Pros: one app instead of two saves storage on budget phones; saving is genuinely one tap after you have viewed the status; and the player handles common formats like MKV without conversion. Cons: it is a brand-new app with almost no reviews yet, so quality is still unproven; it contains ads and in-app purchases, and free status savers are notorious for aggressive ads; and it needs storage permission to work, so only grant what it asks for and never share saved statuses without the owner's permission. It is not affiliated with WhatsApp or Meta. Best for heavy WhatsApp users who keep losing statuses they wanted to save."
 }
]

new_guide = {
 "slug": "best-status-saver-apps-pakistan-2026",
 "title": "Best Status Saver Apps in Pakistan 2026",
 "excerpt": "Save WhatsApp photo and video statuses before they vanish — the best status saver and video downloader apps for Pakistani Android users, all free on Google Play.",
 "content": "1. Video Player - Status Saver — December 2026's fastest-rising saver: one-tap status saving plus a full HD video player in a single app, over a million installs in its first days. Our review: /apps/video-player-status-saver/.\n2. SnapDownloader: HD Video Saver — a dedicated HD video saver for statuses and clips when you want saving without the extra player. Our review: /apps/snapdownloader-hd-video-saver/.\n3. InSaver: All Video Downloader — an all-in-one downloader for saving videos from multiple apps, handy if statuses are only part of what you keep. Our review: /apps/insaver-all-video-downloader/.\n4. TikVid - TikTok Downloader — for TikTok specifically: save videos you want to rewatch or share on WhatsApp. Our review: /apps/tikvid-tiktok-downloader/.\n5. 1DM: Browser & Video Download — a download manager with a built-in browser for bigger files and resumable downloads on slow connections. Our review: /apps/1dm-browser-video-download/.\n6. How status savers work: view the status in WhatsApp first, then open the saver app — it reads the already-viewed status from your phone's storage. If a status does not appear, you probably have not viewed it yet.\n7. Stay safe: install only from the official Google Play listings linked on each review page, never from APK sites. No status saver is affiliated with WhatsApp or Meta, and you should always ask before reposting someone else's status."
}

for a in new_apps:
    assert a['slug'] not in existing, a['slug']
    assert a['package'] not in pkgs, a['package']
    assert a['category'] in {c['slug'] for c in d['categories']}
assert new_guide['slug'] not in existing
d['apps'].extend(new_apps)
d['guides'].append(new_guide)
json.dump(d, open(PATH, 'w'), indent=1, ensure_ascii=False)
print('apps', len(d['apps']), 'guides', len(d['guides']))
