#!/usr/bin/env python3
"""Generate S-Droid v2 storefront (site + Android asset), self-contained icons."""
import json, base64, os, glob, re, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT/"apps.json").read_text(encoding="utf-8"))
VERSIONS = {"com.mehebub.personalassistant":"3.7.1","com.mehebub.remotesupport":"3.5.5","com.mehebub.remotehost":"1.1.0","com.cyberteamhelp.shadowosint":"2.6.0","com.cyberteamhelp.livecameramonitor":"3.4.0","com.cyberteamhelp.swissarmy":"2.1.0","com.cyberteamhelp.kaliterminal":"2.6.1","com.cyberteamhelp.oslauncher":"3.3.0","com.cyberteamhelp.kalinonroot":"2.1.1","com.cyberteamhelp.mtztester":"1.4.0","com.aistudio.taskearningbd.cyberx":"2.2.1","com.cyberteamhelp.shadowffvoice":"2.6.0","com.cyberteamhelp.facemovepro":"15.1","com.cyberteamhelp.lasertag":"3.5.0","com.cyberteamhelp.automationtools":"1.0"}
def b64(p):
    p=Path(p)
    return "data:image/webp;base64,"+base64.b64encode(p.read_bytes()).decode() if p.exists() else ""
apkmap={}
for f in glob.glob(str(ROOT/"fdroid/repo/*.apk")):
    apkmap[os.path.basename(f).rsplit("_",1)[0]]=f
apps=[]
for a in data["apps"]:
    a=dict(a); a["version"]=VERSIONS.get(a["package"],""); a["owner"]=data["owner"]
    a["apk"]=f"https://github.com/{data['owner']}/{a['repo']}/releases/latest/download/app-debug.apk"
    a["release"]=f"https://github.com/{data['owner']}/{a['repo']}/releases/latest"
    a["source"]=f"https://github.com/{data['owner']}/{a['repo']}"
    a["icon"]=b64(ROOT/f"site/icons/{a['package']}.webp")
    a["shot"]=b64(ROOT/f"site/shots/{a['package']}.webp")
    apk=apkmap.get(a["package"])
    a["size"]=f"{os.path.getsize(apk)/1048576:.1f} MB" if apk else ""
    perms=[]
    if apk:
        try:
            txt=zipfile.ZipFile(apk).read("AndroidManifest.xml").decode("utf-16le",errors="ignore")
            perms=sorted(set(re.findall(r"android\.permission\.([A-Z_]+)",txt)))
            perms=[p for p in perms if p not in ("DUMP","BIND_JOB_SERVICE","INTERACT_ACROSS_USERS_FULL")]
        except Exception: pass
    a["perms"]=perms[:14]
    apps.append(a)
cat_file=ROOT/"cyber_catalog.json"
if cat_file.exists(): apps+=json.loads(cat_file.read_text(encoding="utf-8"))
APPS=json.dumps(apps,ensure_ascii=False)
ICON=b64(ROOT/"site/icon.webp"); BG=b64(ROOT/"site/background.webp")
HTML = (ROOT/"scripts/store_template.html").read_text(encoding="utf-8")
html=HTML.replace("__APPS__",APPS).replace("__ICON__",ICON).replace("__BG__",BG)
assert "F-Droid" not in html, "user-facing store must not mention the old repo system"
(ROOT/"site/index.html").write_text(html,encoding="utf-8")
(ROOT/"android/app/src/main/assets/index.html").write_text(html,encoding="utf-8")
print("S-Droid v2 store generated",len(html),"bytes,",len(apps),"apps, icons",sum(1 for a in apps if a['icon']),"shots",sum(1 for a in apps if a['shot']))
