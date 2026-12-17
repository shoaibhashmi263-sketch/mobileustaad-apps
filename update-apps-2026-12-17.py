#!/usr/bin/env python3
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, 'assets/data/apps.json')
d = json.load(open(PATH))
existing = {a['slug'] for a in d['apps']} | {g['slug'] for g in d['guides']}
pkgs = {a.get('package') for a in d['apps']}

new_apps = [
 {
  "slug": "darepk-worker",
  "name": "DarePK Worker",
  "category": "finance",
  "developer": "ATICMATIC (SMC-PRIVATE) LIMITED",
  "package": "com.aticmatic.darepkworker",
  "seo_title": "DarePK Worker Download — Micro Tasks Earn in Pakistan | App Ustaad",
  "seo_description": "DarePK Worker is a Pakistani micro-task earning app: surveys, photo checks and small online tasks, with withdrawals to JazzCash or Easypaisa from Rs 100. No joining fee.",
  "features": [
   "Browse micro-tasks by category: surveys, photo proof, data checks, short writing",
   "Reward and requirements shown before you start each task",
   "Submit proof in the app and track review status in My Work",
   "Withdraw approved earnings to JazzCash or Easypaisa from Rs 100",
   "No joining fee and no deposit for workers",
   "Urdu language option, made for Pakistani users"
  ],
  "review": "DarePK Worker is the Android app for Dare.pk, a Pakistani micro-task marketplace where businesses post small jobs — surveys, photo checks, app feedback, data checks and short writing — and workers complete them from their phone. The Play listing showed about 4.5 stars from over 4,600 reviews at our check. Pros: there is no joining fee or deposit, which is the single most important safety test for any earning app in Pakistan; payouts go to your own JazzCash or Easypaisa account with a low Rs 100 minimum; and each task shows its reward before you start, so you can skip anything not worth your time. Cons: task availability varies and some users report slow approvals and thin task supply, so income is small and irregular — treat it as pocket money, not a salary; a few Play reviews complain about rejected submissions, so follow instructions and proof requirements exactly; and earnings and withdrawals are managed on the dare.pk website, with the app linking out for wallet actions. Never pay anyone who claims a fee will unlock tasks or faster payouts. Best for students and beginners who want a no-investment way to earn small amounts in spare time."
 },
 {
  "slug": "x-video-downloader-player",
  "name": "X Video Downloader & Player",
  "category": "utilities",
  "developer": "HongKong Daocheng Network Technology Co. Limited",
  "package": "video.downloader.tiktok.instagram.file.saver.vault",
  "seo_title": "X Video Downloader & Player Download — Save Videos HD | App Ustaad",
  "seo_description": "X Video Downloader & Player detects and saves videos and photos from websites and social apps in HD, with MP3/MP4 formats and a built-in player. Free on Google Play.",
  "features": [
   "Automatic detection of downloadable videos and images while you browse",
   "Save from TikTok, Facebook, Instagram and other websites",
   "Choose format: MP4, MP3, JPEG or PNG, and pick resolution",
   "Multiple downloads with pause and resume controls",
   "Built-in player and file manager for downloaded media",
   "HD video support for saving in higher quality"
  ],
  "review": "X Video Downloader & Player is a fast-rising video downloader on Google Play, showing about 4.2 stars from over 66,000 reviews at our check. While you browse a website or social app it detects downloadable videos and photos, then lets you save them in the format and resolution you choose. Pros: automatic detection saves the copy-paste-link routine most downloaders need; format choice including MP3 is handy if you only want the audio of a clip; and pause/resume plus a built-in player make it practical on slow Pakistani mobile data. Cons: like all downloaders it contains ads, and some features may sit behind a paid tier; downloaders are frequently removed or restricted on Play, so always install from the official listing and expect occasional breakage when social apps change; and only download content you have the right to save — respect creators and each platform's rules. Best for users who regularly save reels, TikToks and clips to rewatch offline or share on WhatsApp."
 },
 {
  "slug": "hexa-word-relaxing-puzzle",
  "name": "Hexa Word - Relaxing Puzzle",
  "category": "gaming",
  "developer": "Agave Plus",
  "package": "com.agavegames.hexaword",
  "seo_title": "Hexa Word Download — Relaxing Word Puzzle Game | App Ustaad",
  "seo_description": "Hexa Word - Relaxing Puzzle is December 2026's breakout word game: slide across honeycomb letter tiles to build words. 4.9 stars and 100K+ installs on Google Play.",
  "features": [
   "Honeycomb board: slide your finger across hexagon letter tiles",
   "Build words to complete each level's hidden word list",
   "Cozy, relaxing pace with no pressure gameplay",
   "Free to play with optional in-app purchases",
   "Short sessions that fit a chai break",
   "English vocabulary practice while you play"
  ],
  "review": "Hexa Word - Relaxing Puzzle is the word game everyone is installing this December: it climbed into the top 10 free games on Google Play with a 4.9-star rating from thousands of reviews and over 100,000 installs at our check. Letters sit on a honeycomb board and you slide across touching tiles to build words and clear the hidden list. Pros: the honeycomb twist makes familiar word-search gameplay feel fresh; sessions are short and genuinely relaxing, with no timer pressure; and it doubles as light English vocabulary practice, useful for students. Cons: it is free with ads and in-app purchases ranging up to premium prices, so watch accidental taps, especially with kids; the word lists are English-only, which may frustrate Urdu-first players on harder levels; and at around 138 MB it is not tiny for low-storage phones. Best for word-puzzle fans who want a calm daily game instead of another battle royale."
 },
 {
  "slug": "zudo-short-courses",
  "name": "Zudo: 100+ Short Courses",
  "category": "education",
  "developer": "Airblack Technologies",
  "package": "com.zudo",
  "seo_title": "Zudo App Download — 100+ Short Courses to Earn Online | App Ustaad",
  "seo_description": "Zudo offers 100+ short courses on Instagram growth, YouTube, freelancing, AI and e-commerce with certificates. Over 10 million installs on Google Play.",
  "features": [
   "100+ short courses: Instagram growth, YouTube earnings, freelancing, AI, e-commerce, beauty and fashion",
   "Lessons by creators and business experts, in short video format",
   "Certificate on completing each course",
   "One subscription unlocks the full catalogue, cancel anytime",
   "Aimed at students, homemakers and aspiring online earners",
   "Updated frequently, with new courses added through December 2026"
  ],
  "review": "Zudo is one of the biggest new education apps on Google Play right now, passing 10 million installs with 100+ short courses on the skills Pakistanis search for most: Instagram growth, YouTube earnings, freelancing, AI tools, e-commerce and beauty. Pros: the course list matches real earning goals instead of school subjects; short video lessons fit around a job or studies; and certificates give beginners something to show clients. Cons: full access needs a paid subscription, and Play reviews include complaints about trial and AutoPay pricing being confusing — read every price screen carefully and check how cancellation works before subscribing; it is an Indian app, so some examples, prices and payment options may not match Pakistan, and you should confirm your payment method works before paying; and no course guarantees income, whatever the marketing suggests. Best for beginners who want structured, short lessons on earning online and are willing to practise, not just watch."
 }
]

new_guide = {
 "slug": "best-micro-task-earning-apps-pakistan-2026",
 "title": "Best Micro Task Earning Apps in Pakistan 2026",
 "excerpt": "Earn small amounts from surveys, micro-tasks and offers with no investment — the legitimate apps that pay Pakistanis via JazzCash, Easypaisa or Payoneer.",
 "content": "1. DarePK Worker — Pakistan's own micro-task marketplace: surveys, photo checks and data tasks, no joining fee, withdraw to JazzCash or Easypaisa from Rs 100. Our review: /apps/darepk-worker/.\n2. Toloka: Earn online — AI-training micro-tasks like labelling and answer checking, paid via Payoneer; good if your English is decent. Our review: /apps/toloka-earn-online/.\n3. Freecash: Earn Money — offers, games and surveys with multiple payout options; check which methods actually work from Pakistan before grinding. Our review: /apps/freecash-earn-money/.\n4. Google Opinion Rewards — tiny but reliable: short surveys paid as Google Play credit, perfect for buying apps and games. Our review: /apps/google-opinion-rewards/.\n5. Markaz — not micro-tasks but reselling: share products on WhatsApp, keep the profit, withdraw to JazzCash or Easypaisa. Our review: /apps/markaz/.\n6. PomPak – Learn to Earn — financial-literacy lessons with small rewards; mainly a learning app, backed by a serious programme. Our review: /apps/pompak-learn-to-earn/.\n7. The golden rule: if an earning app asks for a deposit, joining fee or 'activation' payment, it is not earning — it is a risk. Legitimate apps pay you; you never pay them first.\n8. Set expectations: micro-tasks are pocket money, not a salary. Use spare time, withdraw as soon as you hit the minimum, and never share your CNIC or wallet PIN with any app or 'agent'."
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
