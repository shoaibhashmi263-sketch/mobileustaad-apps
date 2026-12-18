#!/usr/bin/env python3
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
d = json.load(open(PATH))
existing = {a['slug'] for a in d['apps']} | {g['slug'] for g in d['guides']}
pkgs = {a.get('package') for a in d['apps']}

new_apps = [
 {
  "slug": "sindh-youth-card",
  "name": "Sindh Youth Card",
  "category": "finance",
  "developer": "Sapphire Consulting Services",
  "package": "pk.gos.sindhyouthcard",
  "seo_title": "Sindh Youth Card App Download — Apply Online 2026 | App Ustaad",
  "seo_description": "Sindh Youth Card is the official Government of Sindh app for youth aged 15-29: register for education help, skills training, internships and financial support.",
  "features": [
   "Official registration app for the Sindh Youth Card programme",
   "For eligible youth aged 15-29 across all 30 districts of Sindh",
   "Access to educational assistance, skills training and internships",
   "Employment opportunities and financial support through one platform",
   "Banking facilities via Zindigi by JS Bank, the programme partner",
   "Biometric sign-up and digital card activation inside the app"
  ],
  "review": "Sindh Youth Card is the official app of the Government of Sindh youth programme launched on 23 November 2026, and registration happens only through this app — the official portal sindhyouthcard.gos.pk links straight to this Play listing. It connects eligible young people aged 15 to 29 with educational assistance, skills training, internships, employment opportunities and financial support, with banking through Zindigi by JS Bank. Pros: it is a genuine government programme with a verifiable official portal and developer, unlike the fake 'youth card' copies circulating on WhatsApp; one app covers education, training and banking instead of separate office visits; and registration is free. Cons: it is only for Sindh residents in the eligible age group, so youth in other provinces cannot use it; the app is new, so expect queues, verification delays and early bugs; and you must share CNIC and biometric details, so only ever install it from Google Play via the official portal — never from an APK link, and never pay anyone who promises faster approval. Best for Sindh students and young job-seekers who want scholarships, training or internship access through the official channel."
 },
 {
  "slug": "instinct-ai-assistant",
  "name": "Instinct: Personal Assistant",
  "category": "ai",
  "developer": "Spear Street Technology",
  "package": "co.instinct.mobile",
  "seo_title": "Instinct AI Assistant Download — Personal AI Agent App | App Ustaad",
  "seo_description": "Instinct is the viral personal AI assistant that now has its own Android app: chat, voice notes, files, calendar and contacts, free for now on Google Play.",
  "features": [
   "Chat with your personal AI assistant by text or voice note",
   "Send photos, files and scanned documents for it to work on",
   "Optional Gmail, Google Calendar, contacts and location connections",
   "Vault for logins and details it uses only with your approval",
   "Also reachable on Telegram, Signal and RCS messaging",
   "Free for now, with no subscription charged at launch"
  ],
  "review": "Instinct is the personal AI assistant everyone was texting on WhatsApp this autumn, and in December 2026 it finally got its own Android app after Meta restricted third-party assistants on WhatsApp from 14 December. Instead of a dashboard, you simply message it like a human assistant — it can plan trips, handle reservations, order groceries and make phone calls, checking with you before sensitive actions or payments. Pros: the chat-first design needs no learning curve; memory, connected accounts and ongoing tasks carry across the app, Telegram and Signal; and it is free for now, earning from commerce partners rather than user fees. Cons: access has been invite-led, so not everyone gets in immediately; many of its booking and shopping partners are US services, so usefulness in Pakistan is still limited; and giving any assistant your contacts, calendar, location and a vault of logins is a serious privacy decision — connect only what you truly need. Best for early adopters in Pakistan who want to see where personal AI agents are heading, with eyes open about privacy."
 },
 {
  "slug": "downloader-video-downloader-vitmate",
  "name": "Downloader - Video Downloader",
  "category": "utilities",
  "developer": "Leap Health Fitness Limited",
  "package": "downloader.vitmate.downloaderapp",
  "seo_title": "Downloader - Video Downloader App — Save Videos HD | App Ustaad",
  "seo_description": "Downloader - Video Downloader auto-detects and saves videos from social apps and websites in HD. Rated about 4.7 stars from over 566,000 reviews on Google Play.",
  "features": [
   "Built-in browser that auto-detects downloadable videos",
   "One-click saving from social media sites and websites",
   "Supports MP3, M4A, MP4, M4V, MOV, AVI and many more formats",
   "HD quality options for saving in higher resolution",
   "Fast download engine for large files",
   "Free on Google Play with optional ad-removal payment"
  ],
  "review": "Downloader - Video Downloader is one of the highest-rated video downloaders on Google Play, showing about 4.7 stars from over 566,000 reviews at our check. You browse inside the app, play a video, and the built-in detector offers a one-click save in the format you choose. Pros: auto-detection is genuinely simple, even for non-technical users; format support is wide, including MP3 if you only want audio; and a one-time payment option removes ads forever instead of a monthly subscription. Cons: recent reviews complain that the free version's ads are frequent, long and sometimes tricky, with fake close buttons — tap carefully; like every downloader it cannot save YouTube videos due to Google policy; and downloaders are often removed or restricted on Play, so always install from the official listing. Only download content you have the right to save, and respect creators and each platform's rules. Best for Pakistani users who regularly save reels and clips to rewatch offline without burning mobile data twice."
 },
 {
  "slug": "island-17-merge-build",
  "name": "Island 17: Merge & Build",
  "category": "gaming",
  "developer": "Erdi Yapım Apps",
  "package": "com.daha17.game",
  "seo_title": "Island 17 Merge & Build Download — Turkish Drama Game | App Ustaad",
  "seo_description": "Island 17: Merge & Build is the official game of the Turkish series Daha 17 (Torn Apart): merge items, fill orders and build a seaside town. Free on Google Play.",
  "features": [
   "Official game of the Turkish TV series Daha 17 (Torn Apart)",
   "Merge matching items to complete friends' orders",
   "Build an empty coast into a seaside town, then a city",
   "Series characters Aras, Teoman, Leyla and Deniz guide you",
   "Daily tasks, weekly goals and neighbourhood races",
   "Visit neighbours' islands and decorate your own corner"
  ],
  "review": "Island 17: Merge & Build is the official mobile game of Daha 17, the Turkish drama known internationally as Torn Apart, and it has been climbing free-game charts since its late-November 2026 release, passing 100,000 installs on Google Play. You merge items on a board to fill characters' orders, then spend the rewards building cafés, paths and buildings on your own island. Pros: Turkish dramas have a huge audience in Pakistan, and playing inside that world with familiar characters is the main attraction; merge gameplay is relaxing and easy to learn in minutes; and daily tasks plus neighbourhood visits give reasons to return. Cons: it needs an internet connection, so it is not an offline game for load-shedding hours; in-app purchases run up to premium prices, so watch accidental taps, especially with kids; and at roughly 700 MB it is heavy for low-storage phones. Best for Turkish-drama fans and casual players who enjoy merge-and-build games with a story flavour."
 }
]

for a in new_apps:
    assert a['slug'] not in existing, a['slug']
    assert a['package'] not in pkgs, a['package']
    assert a['category'] in {c['slug'] for c in d['categories']}
d['apps'].extend(new_apps)
json.dump(d, open(PATH, 'w'), indent=1, ensure_ascii=False)
print('apps', len(d['apps']), 'guides', len(d['guides']))
