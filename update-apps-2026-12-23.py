#!/usr/bin/env python3
import json
P='assets/data/apps.json'
d=json.load(open(P))
new_apps=[
{
 "slug":"reelearn-watch-cash",
 "name":"ReelEarn: Watch & Cash",
 "developer":"Kam Hung Development Limited",
 "category":"entertainment",
 "package":"com.pixeltaprush",
 "seo_title":"ReelEarn App Review — Does Watch & Cash Really Pay in Pakistan? | App Ustaad",
 "seo_description":"ReelEarn is trending in Pakistan with a watch-and-earn promise. Honest review: short dramas are real, but users report balances stuck at Rs 4,999 before the Rs 5,000 withdrawal.",
 "features":[
  "Vertical short dramas in romance, family and comedy genres, made for quick phone viewing",
  "In-app cash balance that rises as you watch dramas and ads",
  "Withdrawal threshold shown at Rs 5,000 in the app",
  "Free to install, no in-app purchases listed on Google Play",
  "Updated 11 December 2026 on Google Play, rated 4.4 from about 188K reviews"
 ],
 "review":"ReelEarn is one of the most-downloaded entertainment apps in Pakistan right now, but read this before you spend hours on it: the short dramas are real, the cash almost certainly is not. The app shows your balance climbing quickly at first, then Pakistani users report the same pattern again and again on Google Play — rewards shrink to a rupee or less per ad and the balance stalls at Rs 4,999, one rupee short of the Rs 5,000 withdrawal threshold, for weeks. That stuck-at-4,999 pattern is the classic sign of a watch-and-earn app designed so you never cash out, while the developer earns from the ads you watch. Pros: the drama catalogue itself is watchable and free, the app is small and simple, and there is nothing to buy. Cons: the earning promise appears unreachable by design, so treat any balance as fake points; hours of ad-watching earn the developer money, not you; and the developer is a little-known Hong Kong company with a Gmail support address, so there is nobody to complain to. Best for: watching short dramas only, with zero expectation of payment. If you want earning apps that actually pay small amounts in Pakistan, see our earning-apps guide instead — and never pay any app a 'withdrawal fee' to unlock earnings."
},
{
 "slug":"all-video-downloader-saver",
 "name":"All Video Downloader & Saver",
 "developer":"Sky Vision Apps Lab",
 "category":"utilities",
 "package":"com.allvideodownloader.hdvideodownloader.savevideos",
 "seo_title":"All Video Downloader & Saver App — Save Reels & Stories | App Ustaad",
 "seo_description":"All Video Downloader & Saver by Multan-based Sky Vision Apps Lab saves social videos, reels and stories for offline viewing. Features, ads and honest pros and cons for Pakistan.",
 "features":[
  "Paste a video link into the built-in browser and save it in a few taps",
  "HD and MP4 downloads for offline watching without mobile data",
  "Story and reel saver for social media clips",
  "Private vault-style storage for saved videos inside the app",
  "Free with ads, optional in-app purchases; made by a Multan, Pakistan developer"
 ],
 "review":"All Video Downloader & Saver is a Pakistani-made downloader from Sky Vision Apps Lab in Multan, and it is currently ranking near the top of Pakistan's free charts — which makes sense in a country where saving a reel once beats streaming it five times on expensive mobile data. The flow is the standard one: copy a video link, paste it into the app's built-in browser, and tap download to keep an HD or MP4 copy for offline viewing, with a story saver and a private section for clips you do not want in your gallery. Its Play Store listing was last updated on 8 October 2026 and it holds about a 4.1 rating. Pros: it is genuinely free for basic saving, the interface is simple enough for first-time users, and offline copies save real data money on Jazz, Zong and Telenor bundles. Cons: recent reviews complain about heavy ads and a slow, cluttered interface, so expect interruptions; like every downloader it cannot save from every platform, and private-account content should stay private; and only download videos you have the right to keep — re-uploading someone else's work as your own can get your account reported. Best for saving your own reels, family videos and public clips to watch offline or share on WhatsApp without re-streaming."
},
{
 "slug":"easycut-video-editor-maker",
 "name":"EasyCut - Video Editor & Maker",
 "developer":"Great Talent Video Inc. Video Editor App",
 "category":"creativity",
 "package":"com.video.editor.greattalent",
 "seo_title":"EasyCut App — Free Video Editor for TikTok & Reels | App Ustaad",
 "seo_description":"EasyCut is a free HD video editor for TikTok, Reels and WhatsApp status: trim, merge, music, effects and templates. Reviewed for Pakistani creators, ads and paywall included.",
 "features":[
  "Trim, cut, split and merge clips, with speed control and HD export",
  "Ready-made templates for TikTok, Instagram Reels and WhatsApp status",
  "Music, effects, filters, transitions, stickers and subtitles",
  "Photo-to-video slideshows and collages from gallery pictures",
  "Free with ads; EasyCut Pro subscription removes watermark and unlocks premium templates"
 ],
 "review":"EasyCut is a free HD video editor built for exactly what most Pakistani creators make: TikTok clips, Instagram Reels, YouTube Shorts and WhatsApp status videos. It covers the everyday editing jobs — trim, cut, merge, change speed, add music, effects, filters and subtitles — and its template library does most of the styling work for you, which is why it sits in Pakistan's top free chart and was updated on 7 December 2026 with a 4.5 rating from about 499K reviews. Pros: the basics are genuinely easy, so a clean status video takes minutes on a mid-range phone; templates keep up with current reel trends; and HD export is available without paying. Cons: ads interrupt almost every editing step in the free version, and several users say features feel locked until you subscribe to EasyCut Pro — check the rupee price and cancel any trial in time; the app is large (over 200MB), which hurts on 32GB and 64GB phones; and CapCut still offers a deeper free toolkit if you edit daily. Best for beginners and shop owners making quick product or status videos who want templates over manual editing."
}
]
slugs={a['slug'] for a in d['apps']}; pkgs={a['package'] for a in d['apps']}
for a in new_apps:
    assert a['slug'] not in slugs and a['package'] not in pkgs, a['slug']
    d['apps'].append(a)

guide={
 "slug":"watch-and-earn-apps-pakistan-2026",
 "title":"Watch & Earn Apps in Pakistan 2026 — What Actually Pays",
 "excerpt":"Watch-and-earn apps promise Rs 5,000 for watching dramas and ads. Here is which earning apps in Pakistan actually pay small amounts, and the stuck-balance trick to avoid.",
 "content":"1. The stuck-balance trick — apps like ReelEarn show your balance racing up, then Pakistani users report it freezing at Rs 4,999, one rupee below the Rs 5,000 withdrawal line, while rewards drop to almost nothing. If an app will not let anyone cross the threshold, the balance is fake points, not money. Our warning review: /apps/reelearn-watch-cash/.\n2. Google Opinion Rewards — tiny but real: short surveys pay Play Store credit, not cash, and it is run by Google itself. Our review: /apps/google-opinion-rewards/.\n3. AttaPoll — survey app that pays small real amounts; expect rupees, not thousands, and some surveys screen you out. Our review: /apps/attapoll-surveys/.\n4. Freecash — games and offers for points you can cash out; only worth it if you enjoy the games anyway, and read each offer's conditions. Our review: /apps/freecash-earn-money/.\n5. Markaz — a different, honest model for Pakistan: resell catalogue products on WhatsApp and withdraw profit to JazzCash or Easypaisa. Our review: /apps/markaz/.\n6. SnackVideo — creator gifts can earn, but many Pakistani users report the app not opening properly in 2026, so do not count on it. Our review: /apps/snackvideo/.\n7. Red flags that mean delete the app: balance stuck just below withdrawal, rewards shrinking as you near the threshold, any 'withdrawal fee' or deposit demanded, and a developer with only a Gmail address.\n8. Reality check: no legitimate app pays a salary for watching ads. The ones above pay pocket money at best — your time is usually worth more learning a skill or selling something real."
}
assert guide['slug'] not in {g['slug'] for g in d['guides']}
d['guides'].append(guide)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('apps',len(d['apps']),'guides',len(d['guides']))
