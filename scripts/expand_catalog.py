#!/usr/bin/env python3
import json,re,glob,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# name, owner/repo, bn summary, category, tag
U=[
("KernelSU","tiann/KernelSU","কার্নেল-বেজড আধুনিক রুট সলিউশন","Root","Root"),
("Magisk","topjohnwu/Magisk","জনপ্রিয় সিস্টেমলেস রুট ও মডিউল ম্যানেজার","Root","Root"),
("APatch","bmax121/APatch","কার্নেল-প্যাচ ভিত্তিক বিকল্প রুট সলিউশন","Root","Root"),
("LSPosed","LSPosed/LSPosed","আধুনিক Xposed ফ্রেমওয়ার্ক","Root","Root"),
("AppManager","MuntashirAkon/AppManager","পারমিশন কন্ট্রোল, ট্র্যাকার ব্লক ও প্যাকেজ ম্যানেজার","Security","Root/ADB/No Root"),
("Neo Backup","NeoApplications/Neo-Backup","অ্যাপ ও ডেটা ব্যাকআপ টুল","Root","Root"),
("Swift Backup","swift-backup/swift-backup","দ্রুত অ্যাপ ডেটা ব্যাকআপ","Root","Root/Shizuku"),
("KernelSU Next","KernelSU-Next/KernelSU-Next","KernelSU-এর কমিউনিটি সংস্করণ","Root","Root"),
("Zygisk Next","Dr-TSNG/ZygiskNext","Zygisk সাপোর্ট মডিউল","Root","Root"),
("SmartPack-Kernel Manager","SmartPack/SmartPack-KernelManager","CPU, GPU ও কার্নেল কন্ট্রোল","Root","Root"),
("Shizuku","RikkaApps/Shizuku","রুট ছাড়াই ADB পারমিশন দেওয়ার টুল","Shizuku","No Root/ADB"),
("aShell","sunilpaulmathew/ashell","ফোনেই ADB কমান্ড চালানোর টুল","Shizuku","Shizuku/ADB"),
("Hail","aistra0528/Hail","অব্যবহৃত অ্যাপ ফ্রিজ করার টুল","Shizuku","Shizuku/Root"),
("Canta","samolego/Canta","সিস্টেম ব্লোটওয়্যার আনইনস্টলার","Shizuku","Shizuku"),
("Install with Options","zacharee/InstallWithOptions","পুরনো বা ডাউনগ্রেড APK ইনস্টলার","Shizuku","Shizuku"),
("App Ops","RikkaApps/AppOps","লুকানো পারমিশন কন্ট্রোল","Shizuku","Shizuku/Root"),
("Permission Pilot","d4rken-org/permission-pilot","অ্যাপ পারমিশন ড্যাশবোর্ড","Security","No Root"),
("SD Maid 2/SE","d4rken-org/sdmaid-se","ডিপ সিস্টেম ক্লিনার","Tools","No Root/Shizuku/Root"),
("Amarok","deltazefiro/Amarok-Hider","অ্যাপ ও ফাইল হাইডার","Security","Shizuku/Root"),
("OwnDroid","BinTianqi/OwnDroid","Device Owner কন্ট্রোল টুল","Shizuku","Shizuku/ADB"),
("Termux","termux/termux-app","লিনাক্স টার্মিনাল ও প্রোগ্রামিং এনভায়রনমেন্ট","Terminal","No Root"),
("Termux:API","termux/termux-api","টার্মিনাল থেকে হার্ডওয়্যার কন্ট্রোল","Terminal","No Root"),
("Termux:Boot","termux/termux-boot","বুটে অটোমেটিক স্ক্রিপ্ট রান","Terminal","No Root"),
("RethinkDNS","celzero/rethink-app","ফায়ারওয়াল ও প্রাইভেট DNS ম্যানেজার","Network","No Root"),
("PCAPdroid","emanuele-f/PCAPdroid","নেটওয়ার্ক ট্রাফিক ও ডেটা ক্যাপচার","Network","No Root"),
("AdAway","AdAway/AdAway","সিস্টেম ওয়াইড অ্যাড ব্লকার","Security","No Root/Root"),
("NetGuard","M66B/NetGuard","অ্যাপ ভিত্তিক ইন্টারনেট ফায়ারওয়াল","Firewall","No Root"),
("WireGuard","WireGuard/wireguard-android","আধুনিক ওপেন-সোর্স VPN ক্লায়েন্ট","VPN","No Root"),
("KDE Connect","KDE/kdeconnect-android","ফোন ও পিসি সিঙ্ক ও রিমোট কন্ট্রোল","Network","No Root"),
("Syncthing-Fork","Catfriend1/syncthing-android","ক্লাউড ছাড়াই ফাইল সিঙ্ক","Network","No Root"),
("Seal","JunkFood02/Seal","yt-dlp চালিত ভিডিও ও অডিও ডাউনলোডার","Downloader","No Root"),
("YTDLnis","deniscerri/ytdlnis","অ্যাডভান্সড প্লেলিস্ট ভিডিও ডাউনলোডার","Downloader","No Root"),
("LibreTorrent","proninyaroslav/libretorrent","বিজ্ঞাপনমুক্ত টরেন্ট ক্লায়েন্ট","Downloader","No Root"),
("LocalSend","localsend/localsend","Wi-Fi দিয়ে সুপার ফাস্ট ফাইল শেয়ারিং","Downloader","No Root"),
("PairDrop","schlagmichdoch/PairDrop","লোকাল নেটওয়ার্ক ক্রস-প্ল্যাটফর্ম শেয়ার","Downloader","No Root"),
("aria2app","devgianlu/Aria2Android","হাই-স্পিড ডাউনলোড ম্যানেজার","Downloader","No Root"),
("Gopeed","GopeedLab/gopeed","মাল্টি-প্রোটোকল ডাউনলোডার","Downloader","No Root"),
("Cobalt Tools","imputnet/cobalt","সোশ্যাল মিডিয়া ভিডিও ডাউনলোডার","Downloader","No Root"),
("Obtainium","ImranR98/Obtainium","গিটহাব অ্যাপ অটো-আপডেট ম্যানেজার","Tools","No Root/Shizuku"),
("NewPipe","TeamNewPipe/NewPipe","বিজ্ঞাপনমুক্ত ইউটিউব ক্লায়েন্ট","Media","No Root"),
("PipePipe","InfinityLoop1308/PipePipe","SponsorBlock-সহ NewPipe সংস্করণ","Media","No Root"),
("LibreTube","libre-tube/LibreTube","প্রাইভেসি-ফ্রেন্ডলি ইউটিউব অ্যাপ","Media","No Root"),
("OuterTune","DD3Boh/OuterTune","ইউটিউব ও লোকাল মিউজিক প্লেয়ার","Media","No Root"),
("Auxio","OxygenCobalt/Auxio","হালকা ও আধুনিক লোকাল মিউজিক প্লেয়ার","Media","No Root"),
("VLC for Android","videolan/vlc-android","সব ফরম্যাটের মিডিয়া প্লেয়ার","Media","No Root"),
("mpv-android","mpv-android/mpv-android","mpv ইঞ্জিন চালিত ভিডিও প্লেয়ার","Media","No Root"),
("Mihon","mihonapp/mihon","মাঙ্গা ও কমিক রিডার","Media","No Root"),
("Aniyomi","aniyomiorg/aniyomi","অ্যানিমে ও মাঙ্গা অল-ইন-ওয়ান অ্যাপ","Media","No Root"),
("AntennaPod","AntennaPod/AntennaPod","পডকাস্ট ম্যানেজার ও প্লেয়ার","Media","No Root"),
("Material Files","zhanghai/MaterialFiles","রুট, FTP, SMB ও SFTP ফাইল ম্যানেজার","Files","No Root/Root"),
("Amaze File Manager","TeamAmaze/AmazeFileManager","ওপেন-সোর্স ফাইল এক্সপ্লোরার","Files","No Root/Root"),
("Fossify File Manager","FossifyOrg/File-Manager","প্রাইভেট ফাইল ম্যানেজার","Files","No Root"),
("Joplin","laurent22/joplin","এনক্রিপ্টেড নোটস ও টু-ডু অ্যাপ","Office","No Root"),
("Logseq","logseq/logseq","নলেজ ম্যানেজমেন্ট নোট অ্যাপ","Office","No Root"),
("Quillpad","quillpad/quillpad","মার্কডাউন নোট ও চেকলিস্ট","Office","No Root"),
("MJ PDF","mudlej/mj_pdf","দ্রুতগতির পিডিএফ রিডার","Office","No Root"),
("Librera Reader","foobnix/LibreraReader","EPUB, PDF ও MOBI ইবুক রিডার","Office","No Root"),
("Tasks.org","tasks/tasks","অ্যাডভান্সড টু-ডু ও রিমাইন্ডার","Office","No Root"),
("Collabora Office","CollaboraOnline/online","ডকুমেন্ট ও স্প্রেডশিট এডিটর","Office","No Root"),
("KeePassDX","Kunzisoft/KeePassDX","অফলাইন এনক্রিপ্টেড পাসওয়ার্ড ম্যানেজার","Security","No Root"),
("Bitwarden","bitwarden/android","ক্লাউড পাসওয়ার্ড ম্যানেজার","Security","No Root"),
("Aegis Authenticator","beemdevelopment/Aegis","নিরাপদ 2FA অথেনটিকেটর","Security","No Root"),
("Shelter","PeterCxy/Shelter","Work Profile অ্যাপ স্যান্ডবক্সিং","Security","No Root"),
("Insular","secure-system/Insular","Island-এর ওপেন-সোর্স সংস্করণ","Security","No Root"),
("Aurora Store","WhyNotHugo/AuroraStore","গুগল অ্যাকাউন্ট ছাড়াই প্লে-স্টোর ক্লায়েন্ট","Tools","No Root/Shizuku/Root"),
("Hypatia","Divested-Mobile/Hypatia","রিয়েল-টাইম ম্যালওয়্যার স্ক্যানার","Security","No Root"),
("Scrambled Exif","juanitobananas/scrambled-exif","ছবির মেটাডেটা/EXIF রিমুভার","Security","No Root"),
("URLCheck","TrianguloY/UrlChecker","লিংক সেফটি ও ট্র্যাকার চেকার","Security","No Root"),
("Cromite","uazo/cromite","অ্যাডব্লকারসহ Chromium ব্রাউজার","Browser","No Root"),
("IronFox","ironfox-oss/IronFox","প্রাইভেসি হার্ডেন্ড Firefox ব্রাউজার","Browser","No Root"),
("DuckDuckGo","duckduckgo/Android","ট্র্যাকার ব্লকিং ব্রাউজার","Browser","No Root"),
("Signal","signalapp/Signal-Android","এনক্রিপ্টেড প্রাইভেট মেসেজিং","Messaging","No Root"),
("Element X","element-hq/element-x-android","Matrix ডিসেন্ট্রালাইজড চ্যাট","Messaging","No Root"),
("Thunderbird","thunderbird/thunderbird-android","ওপেন-সোর্স ইমেইল ক্লায়েন্ট","Messaging","No Root"),
("FairEmail","M66B/FairEmail","প্রাইভেসি-ফ্রেন্ডলি ইমেইল অ্যাপ","Messaging","No Root"),
("Briar","briar/briar","ইন্টারনেট ছাড়াই পিয়ার-টু-পিয়ার মেসেজিং","Messaging","No Root"),
("QUIK SMS","octoshrimpy/quik","আধুনিক ওপেন-সোর্স SMS অ্যাপ","Messaging","No Root"),
("Fossify Phone","FossifyOrg/Phone","বিজ্ঞাপনমুক্ত ডায়ালার অ্যাপ","Messaging","No Root"),
("Lawnchair","LawnchairLauncher/lawnchair","কাস্টমাইজেবল পিক্সেল স্টাইল লঞ্চার","Launcher","No Root"),
("Kvaesitso","MM2-0/Kvaesitso","সার্চ-ভিত্তিক আধুনিক লঞ্চার","Launcher","No Root"),
("Olauncher","tanujnotes/Olauncher","মিনিমাল টেক্সট-বেজড লঞ্চার","Launcher","No Root"),
("HeliBoard","Helium314/HeliBoard","অফলাইন ও প্রাইভেট কিবোর্ড","Keyboard","No Root"),
("FlorisBoard","florisboard/florisboard","আধুনিক কাস্টমাইজেবল কিবোর্ড","Keyboard","No Root"),
("Key Mapper","keymapperorg/KeyMapper","হার্ডওয়্যার বাটন কাস্টমাইজেশন","Tools","No Root/Shizuku/Root"),
("QuickSwitch","skittles9823/QuickSwitch","স্মুথ রিসেন্ট অ্যাপ অ্যানিমেশন","Root","Root"),
("PixelXpert","siavash79/PixelXpert","পিক্সেল/AOSP কাস্টমাইজেশন মডিউল","Root","Root/LSPosed"),
("DarQ","KieronQuinn/DarQ","ফোর্স ডার্ক মোড টুল","Tools","Shizuku/Root"),
("Repainter","kdrag0n/android12-extensions","Material You থিম কাস্টমাইজেশন","Tools","Root/Shizuku"),
("Fossify Gallery","FossifyOrg/Gallery","বিজ্ঞাপনমুক্ত ফটো গ্যালারি","Gallery","No Root"),
("Aves","deckerst/aves","ট্যাগ ও মেটাডেটা সাপোর্টসহ গ্যালারি","Gallery","No Root"),
("Open Camera","almalence/OpenCamera","ম্যানুয়াল কন্ট্রোলসহ ক্যামেরা অ্যাপ","Camera","No Root"),
("Image Toolbox","T8RIN/ImageToolbox","ছবি এডিট ও কনভার্টের অল-ইন-ওয়ান টুল","Camera","No Root"),
("Organic Maps","organicmaps/organicmaps","অফলাইন ম্যাপ ও নেভিগেশন","Maps","No Root"),
("OsmAnd","osmandapp/OsmAnd","অ্যাডভান্সড অফলাইন ম্যাপ ও জিপিএস","Maps","No Root"),
("Breezy Weather","breezy-weather/breezy-weather","ওপেন-সোর্স ওয়েদার অ্যাপ","Utility","No Root"),
("AnkiDroid","ankidroid/Anki-Android","পড়াশোনার ফ্ল্যাশকার্ড অ্যাপ","Education","No Root"),
("Activity Launcher","butzist/ActivityLauncher","লুকানো সেটিংস ও শর্টকাট ওপেনার","Tools","No Root/Shizuku"),
("Fossify Voice Recorder","FossifyOrg/Voice-Recorder","বিজ্ঞাপনমুক্ত ভয়েস রেকর্ডার","Utility","No Root"),
]
CATBN={"Root":"রুট ও সিস্টেম","Shizuku":"Shizuku পাওয়ার টুল","Terminal":"টার্মিনাল","Network":"নেটওয়ার্ক","Downloader":"ডাউনলোডার","Media":"মিডিয়া","Files":"ফাইল ম্যানেজার","Office":"অফিস ও নোট","Security":"সিকিউরিটি","Browser":"ব্রাউজার","Messaging":"মেসেজিং","Launcher":"লঞ্চার","Keyboard":"কিবোর্ড","Gallery":"গ্যালারি","Camera":"ক্যামেরা","Maps":"ম্যাপস","Utility":"ইউটিলিটি","Education":"শিক্ষা","Tools":"টুলস","Firewall":"ফায়ারওয়াল","VPN":"VPN"}
def entry(name,full,summary,cat,tag="",desc=""):
 o,r=full.split("/",1)
 return {"name":name,"owner":o,"repo":r,"package":"","categories":[cat],"summary":summary,
 "description":desc or f"{name} — {summary}।{' ('+tag+')' if tag else ''} ওপেন সোর্স অ্যাপ, ডেভেলপার: {o}। ইনস্টলের আগে সোর্স কোড যাচাই করুন।",
 "version":"","apk":"","release":f"https://github.com/{full}/releases/latest","source":f"https://github.com/{full}",
 "icon":f"https://github.com/{o}.png?size=256","developer":o,"size":"","perms":[],"shot":"","tag":tag}
existing=json.load(open(os.path.join(ROOT,"cyber_catalog.json"),encoding="utf-8"))
seen={(a.get("owner","").lower(),a.get("repo","").lower()) for a in existing}
seen_names={a["name"].lower() for a in existing}
out=list(existing); added_user=0
for name,full,summ,cat,tag in U:
 o,r=full.split("/",1)
 if (o.lower(),r.lower()) in seen: continue
 out.append(entry(name,full,summ,cat,tag)); seen.add((o.lower(),r.lower())); added_user+=1
# harvest curated list
catmap={"communication":"Messaging","education":"Education","finance":"Finance","game":"Games","health_fitness":"Health","life_style":"Lifestyle","multi_media":"Media","news_and_magazines":"News","personalization":"Launcher","productivity":"Office","social_network":"Messaging","tools":"Tools","travel_and_local":"Maps","business":"Office"}
rows=[]
for path in glob.glob("/tmp/osaa/categories/*.md"):
 base=os.path.basename(path)[:-3]
 if base in ("android_tv","android_wear"): continue
 for line in open(path,encoding="utf-8",errors="ignore"):
  m=re.match(r"\| \[\*\*(.+?)\*\*\]\(https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)\) \| (.+?) \|",line)
  if not m: continue
  name,o,r,desc=m.groups(); desc=desc.strip()
  stars=0
  sm=re.search(r"\| ([\d.]+)k? \|",line)
  if sm:
   v=float(sm.group(1)); stars=v*1000 if "k |" in line[sm.start():sm.end()+2] or f"{sm.group(1)}k" in line else v
  rows.append((stars,name,o,r,desc,catmap.get(base,"Tools")))
rows.sort(reverse=True)
bad=re.compile(r"f-droid|fdroid|droid-ify|cheat|aimbot|wallhack|malware|rat |spyware|keylogger|credential|password crack|brute|exploit|hack tool|phishing",re.I)
added=0
for stars,name,o,r,desc,cat in rows:
 if len(out)+15>=560: break
 if (o.lower(),r.lower()) in seen or name.lower() in seen_names: continue
 if bad.search(name+" "+desc): continue
 if "(Archived)" in desc: continue
 desc_clean=re.sub(r"\(Archived\)","",desc)
 e=entry(name,f"{o}/{r}",f"{CATBN.get(cat,cat)} — ওপেন সোর্স অ্যাপ",cat,"",f"{name} — {desc_clean} ডেভেলপার: {o}। ওপেন সোর্স অ্যাপ, ইনস্টলের আগে সোর্স কোড যাচাই করুন।")
 e["stars"]=int(stars)
 out.append(e); seen.add((o.lower(),r.lower())); seen_names.add(name.lower()); added+=1
json.dump(out,open(os.path.join(ROOT,"cyber_catalog.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("existing",len(existing),"added_user",added_user,"added_harvest",added,"public",len(out),"total_with_own",len(out)+15)
from collections import Counter; print(Counter(a["categories"][0] for a in out))
