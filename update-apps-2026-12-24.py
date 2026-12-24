#!/usr/bin/env python3
import json
P='assets/data/apps.json'
d=json.load(open(P))
new_apps=[
{
 "slug":"cashdrama-watch-earn",
 "name":"CashDrama",
 "developer":"Guicheng Limited",
 "category":"entertainment",
 "package":"com.xj.cash.drama",
 "seo_title":"CashDrama App Review — Does It Really Pay in Pakistan? | App Ustaad",
 "seo_description":"CashDrama is climbing Pakistan's free chart promising cash for watching short dramas. Honest warning review: users report rewards shrinking near the $100 withdrawal line.",
 "features":[
  "Short vertical dramas — romance, thriller and comedy episodes refreshed daily",
  "In-app cash balance that rises as you watch shows and ads",
  "Withdrawal threshold reported by users at $100",
  "HD streaming with one-tap downloads for offline viewing, per the listing",
  "Free with ads; updated 7 December 2026, about 4.0 rating from 11.8K reviews and 1M+ downloads on Google Play"
 ],
 "review":"CashDrama is in Pakistan's top free chart this week, and it follows the same watch-and-earn formula as ReelEarn: short dramas up front, a cash balance that climbs fast at first, and a withdrawal line you are unlikely to cross. Google Play reviewers describe the pattern in detail — rewards shrink to fractions of a cent as the balance nears $100, one user stuck at $99.6161 earning $0.0049 per ad before ads stopped loading altogether, others reporting the app slowing to a crawl around $99. That is the stuck-balance trick, not a salary. Pros: the drama catalogue itself is free and watchable, episodes are short enough for a bus ride, and there is nothing to buy. Cons: the earning promise appears designed to be unreachable, so treat the balance as fake points; hours of ad-watching earn the developer money, not you; and the developer is a little-known Hong Kong company with a Gmail support address, while several lookalike CashDrama listings make it easy to install the wrong one — check the developer name is Guicheng Limited. Best for: watching short dramas only, with zero expectation of payment. Never pay any app a withdrawal fee, and see our watch-and-earn guide for the apps that pay small real amounts in Pakistan."
},
{
 "slug":"video-downloader-download-app",
 "name":"Video downloader, download app",
 "developer":"Video Downloader & Video Saver",
 "category":"utilities",
 "package":"video.downloader.videodownloader.tube",
 "seo_title":"Video Downloader App — Save Videos Offline in Pakistan | App Ustaad",
 "seo_description":"This video downloader is climbing Pakistan's Tools chart: built-in browser, pause/resume, background and multiple downloads. Features, limits and honest pros and cons.",
 "features":[
  "Built-in browser that auto-detects downloadable videos on a page",
  "Download manager with pause, resume, background and multiple simultaneous downloads",
  "HD and multiple format support for videos, music and pictures",
  "Private folders to hide saved files and videos",
  "Story, post and video saving without watermark, per the listing; YouTube downloading is not supported"
 ],
 "review":"This plainly named downloader jumped from number 30 to number 12 in Pakistan's Tools chart in the week to 17 December 2026, and the appeal is easy to understand: save a video once on Wi-Fi instead of streaming it again and again on expensive mobile data. You browse inside the app, it detects the video on the page, and the download manager handles pause, resume, background and multiple files at once, with private folders for clips you keep out of the gallery. Its Google Play listing was updated on 9 December 2026 and holds about a 4.5 rating from roughly 90K reviews. Pros: the manager features are genuinely useful on unstable Pakistani connections, where resume saves re-downloading from zero; format support is broad; and it is free. Cons: recent reviewers complain it can be slow to open and sometimes fails to download at all; it cannot download YouTube videos, despite what many users expect; and like every downloader, only save content you have the right to keep — private-account material should stay private, and re-uploading others' work can get your account reported. Best for saving your own uploads, family videos and public clips for offline viewing on the bus or at home without burning a data bundle."
},
{
 "slug":"google-antigravity",
 "name":"Google Antigravity",
 "developer":"Google LLC",
 "category":"ai",
 "package":"com.google.android.apps.antigravity",
 "seo_title":"Google Antigravity App — Control AI Coding Agents | App Ustaad",
 "seo_description":"Google Antigravity arrived on Android on 21 December 2026: manage AI coding agents from your phone, approve steps and preview apps. Who in Pakistan it suits, and its limits.",
 "features":[
  "Mission-control dashboard for AI coding agents running in the cloud or on your computer",
  "Approve, steer or stop agent steps from your phone instead of sitting at a desk",
  "Live app previews and code-change diffs with syntax highlighting",
  "Remote Agents on personal Google accounts, including the free plan with usage limits",
  "Remote control for the Antigravity desktop app (2.11.0+) and CLI (1.1.18+); needs Android 14 or later"
 ],
 "review":"Google Antigravity landed on Android phones on 21 December 2026, and it is not another chatbot — it is a remote control for AI coding agents. The agents do the work in Google's cloud or on your own computer; the phone app shows which runs are waiting on you, lets you approve or redirect their next step, and previews the app they are building, so a Pakistani freelancer or student can keep a project moving from the bus instead of babysitting a laptop. The Play Store listing was updated on 20 December 2026 and early ratings sit around 4.5 from a few hundred reviews. Pros: it is an official Google app with a free plan, Remote Agents work without a paid subscription, and approvals from the phone genuinely save desk time on long agent runs. Cons: it needs Android 14 or later, which excludes many budget phones sold in Pakistan; free-plan usage limits bite quickly on real projects, with wider model access on AI Pro and Ultra; and it only makes sense if you already use Antigravity on desktop — for writing code on the phone itself, this is not an editor. Best for developers and freelancers already building with Antigravity who want to supervise agents away from their desk; check the developer line reads Google LLC before signing in, as lookalike apps appear after every Google launch."
}
]
slugs={a['slug'] for a in d['apps']}; pkgs={a['package'] for a in d['apps']}
cats={c['slug'] for c in d['categories']}
for a in new_apps:
    assert a['slug'] not in slugs and a['package'] not in pkgs, a['slug']
    assert a['category'] in cats, a['category']
    d['apps'].append(a)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('apps',len(d['apps']),'guides',len(d['guides']))
