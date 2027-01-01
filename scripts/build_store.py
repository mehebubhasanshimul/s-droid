#!/usr/bin/env python3
"""Generate S-Droid Play Store-like storefront (site + Android asset)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT/"apps.json").read_text(encoding="utf-8"))
VERSIONS = {"com.mehebub.personalassistant":"3.7.1","com.mehebub.remotesupport":"3.5.5","com.mehebub.remotehost":"1.1.0","com.cyberteamhelp.shadowosint":"2.6.0","com.cyberteamhelp.livecameramonitor":"3.4.0","com.cyberteamhelp.swissarmy":"2.1.0","com.cyberteamhelp.kaliterminal":"2.6.1","com.cyberteamhelp.oslauncher":"3.3.0","com.cyberteamhelp.kalinonroot":"2.1.1","com.cyberteamhelp.mtztester":"1.4.0","com.aistudio.taskearningbd.cyberx":"2.2.1","com.cyberteamhelp.shadowffvoice":"2.6.0","com.cyberteamhelp.facemovepro":"15.1","com.cyberteamhelp.lasertag":"3.5.0","com.cyberteamhelp.automationtools":"1.0"}
apps=[]
for a in data["apps"]:
    a=dict(a); a["version"]=VERSIONS.get(a["package"],""); a["owner"]=data["owner"]
    a["apk"]=f"https://github.com/{data['owner']}/{a['repo']}/releases/latest/download/app-debug.apk"
    a["release"]=f"https://github.com/{data['owner']}/{a['repo']}/releases/latest"
    apps.append(a)
APPS=json.dumps(apps,ensure_ascii=False)
HTML = r'''<!doctype html><html lang="bn"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>S-Droid — CYBER TEAM HELP App Store</title>
<meta name="description" content="S-Droid by CYBER TEAM HELP — সব অ্যাপ এক জায়গায়, GitHub দিয়ে পাবলিশ করুন।">
<meta name="theme-color" content="#02070d"><link rel="icon" href="favicon.png"><link rel="apple-touch-icon" href="icon.png">
<meta property="og:title" content="S-Droid App Store"><meta property="og:image" content="background.jpg">
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}html{scroll-behavior:smooth}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:#02070d;color:#eaf6ff;padding-bottom:86px;overflow-x:hidden}
#bg{position:fixed;inset:0;z-index:-2;background:#02070d url('background.webp') center/cover no-repeat;filter:brightness(.55)}
#fx{position:fixed;inset:0;z-index:-1;pointer-events:none}
header{position:sticky;top:0;z-index:20;backdrop-filter:blur(16px);background:rgba(2,10,18,.78);border-bottom:1px solid rgba(0,212,255,.35);padding:10px 14px;display:flex;align-items:center;gap:11px}
header img{width:46px;height:46px;border-radius:13px;box-shadow:0 0 18px rgba(0,212,255,.7);animation:float 3s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
.logo{font-size:25px;font-weight:900;background:linear-gradient(90deg,#00d4ff,#fff,#39ff14);-webkit-background-clip:text;background-clip:text;color:transparent}
.tag{font-size:11px;color:#9fdcff}.sp{flex:1}
.iconbtn{background:rgba(0,60,90,.5);border:1px solid rgba(0,212,255,.5);color:#dff6ff;border-radius:50%;width:42px;height:42px;font-size:19px;cursor:pointer}
main{max-width:1080px;margin:auto;padding:14px}
.hero{position:relative;border:1px solid rgba(0,212,255,.5);border-radius:26px;padding:26px 20px;overflow:hidden;background:linear-gradient(120deg,rgba(0,40,70,.72),rgba(0,80,40,.45));box-shadow:0 0 34px rgba(0,212,255,.25)}
.hero h1{margin:0;font-size:clamp(30px,7vw,52px)} .hero p{color:#cdefff;max-width:620px;line-height:1.55}
.ring{position:absolute;right:-50px;top:-50px;width:220px;height:220px;border:3px solid rgba(57,255,20,.55);border-top-color:#00d4ff;border-radius:50%;animation:spin 9s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.btn{display:inline-block;border:0;cursor:pointer;text-decoration:none;background:linear-gradient(90deg,#0099ff,#39d353);color:#fff;font-weight:800;padding:12px 20px;border-radius:999px;box-shadow:0 0 18px rgba(0,212,255,.45);transition:.2s}
.btn:active{transform:scale(.96)} .btn.ghost{background:rgba(0,40,60,.6);border:1px solid #00d4ff;color:#dff6ff;box-shadow:none}
.search{display:flex;gap:9px;margin:16px 0}.search input{flex:1;padding:15px 18px;border-radius:999px;border:1px solid rgba(0,212,255,.55);background:rgba(2,18,30,.88);color:#fff;font-size:16px;outline:none}
.chips{display:flex;gap:8px;overflow-x:auto;padding:4px 0 12px;scrollbar-width:none}
.chip{white-space:nowrap;padding:9px 15px;border-radius:999px;border:1px solid rgba(0,212,255,.5);background:rgba(2,25,40,.8);color:#dff6ff;cursor:pointer;font-weight:700}
.chip.on{background:linear-gradient(90deg,#0099ff,#39d353);color:#fff}
h2{margin:20px 2px 11px;font-size:21px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:13px}
.card{background:linear-gradient(160deg,rgba(3,28,44,.94),rgba(3,18,26,.94));border:1px solid rgba(0,212,255,.32);border-radius:21px;padding:15px;cursor:pointer;transition:.22s;animation:rise .5s both}
.card:hover{transform:translateY(-4px);border-color:#39ff14;box-shadow:0 12px 28px rgba(0,212,255,.28)}
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1}}
.ava{width:62px;height:62px;border-radius:17px;display:grid;place-items:center;font-size:27px;font-weight:900;color:#fff;box-shadow:0 0 16px rgba(0,212,255,.4)}
.card h3{margin:11px 0 3px;font-size:15.5px;line-height:1.25}.sum{color:#a9d8ec;font-size:12.5px;line-height:1.4;min-height:35px}
.meta{color:#7fe7a8;font-size:12px;font-weight:700;margin:7px 0}.install{width:100%;padding:10px;border:0;border-radius:999px;background:linear-gradient(90deg,#0099ff,#39d353);color:#fff;font-weight:900;cursor:pointer}
.view{display:none}.view.on{display:block;animation:rise .35s both}
.panel{background:rgba(3,22,36,.92);border:1px solid rgba(0,212,255,.4);border-radius:22px;padding:19px;margin:13px 0}
label{display:block;font-weight:800;margin:13px 0 6px;font-size:14px}
input,select,textarea{width:100%;padding:13px 14px;border-radius:13px;border:1px solid rgba(0,212,255,.45);background:#02101c;color:#fff;font-size:15px}
textarea{min-height:92px}pre{white-space:pre-wrap;word-break:break-all;background:#01040a;border:1px solid rgba(57,255,20,.4);border-radius:13px;padding:13px;color:#c8ffd0;font-size:12.5px}
nav{position:fixed;left:10px;right:10px;bottom:10px;z-index:30;max-width:680px;margin:auto;display:flex;background:rgba(2,16,28,.92);backdrop-filter:blur(18px);border:1px solid rgba(0,212,255,.55);border-radius:24px;padding:7px;box-shadow:0 0 28px rgba(0,212,255,.35)}
nav button{flex:1;background:none;border:0;color:#9fdcff;padding:8px 2px;border-radius:17px;font-weight:800;font-size:11.5px;cursor:pointer}
nav button span{display:block;font-size:21px}nav button.on{background:linear-gradient(90deg,#0099ff,#39d353);color:#fff}
.modal{position:fixed;inset:0;z-index:40;background:rgba(0,4,10,.78);backdrop-filter:blur(8px);display:none;align-items:flex-end;justify-content:center}
.modal.on{display:flex}.sheet{background:linear-gradient(170deg,#04263c,#02101c);width:min(680px,100%);max-height:92vh;overflow:auto;border-radius:28px 28px 0 0;padding:22px;border:1px solid rgba(0,212,255,.55);animation:up .3s both}
@keyframes up{from{transform:translateY(60px);opacity:0}}
.row{display:flex;gap:14px;align-items:center}.muted{color:#a9d8ec;line-height:1.6}.qr{width:190px;background:#fff;padding:9px;border-radius:15px}
.switch{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-bottom:1px solid rgba(0,212,255,.2)}
.toast{position:fixed;left:50%;bottom:96px;transform:translateX(-50%) translateY(20px);background:#063;color:#fff;padding:11px 18px;border-radius:999px;opacity:0;z-index:50;transition:.3s;font-weight:800}
.toast.on{opacity:1;transform:translateX(-50%)}
@media(min-width:760px){.grid{grid-template-columns:repeat(auto-fill,minmax(205px,1fr))}}
body.noanim *{animation:none!important;transition:none!important}
</style></head><body>
<div id="bg"></div><canvas id="fx"></canvas>
<header><img src="icon.webp" alt="S-Droid"><div><div class="logo">S-Droid</div><div class="tag">CYBER TEAM HELP · MEHEBUB HASAN SHIMUL</div></div><div class="sp"></div>
<button class="iconbtn" onclick="go('search')" aria-label="Search">⌕</button><button class="iconbtn" onclick="go('settings')" aria-label="Settings">⚙</button></header>
<main>
<section id="v-home" class="view on">
 <div class="hero"><div class="ring"></div><h1>সব অ্যাপ এক জায়গায় ⚡</h1>
 <p>S-Droid App Store — CYBER TEAM HELP-এর সব Android অ্যাপ ইনস্টল ও আপডেট করুন। নিজের অ্যাপও GitHub repo দিয়ে পাবলিশের জন্য জমা দিতে পারবেন, রিভিউয়ের পর প্রকাশ হবে।</p>
 <button class="btn" onclick="go('publish')">🚀 অ্যাপ পাবলিশ করুন</button>
 <a class="btn ghost" href="fdroid/repo">F-Droid Repo</a></div>
 <div class="search"><input id="q" placeholder="অ্যাপ খুঁজুন… যেমন Camera, Kali, Assistant" oninput="render()"></div>
 <div class="chips" id="chips"></div>
 <h2>⭐ ফিচার্ড অ্যাপ</h2><div class="grid" id="featured"></div>
 <h2>📱 সব অ্যাপ (<span id="count"></span>)</h2><div class="grid" id="grid"></div>
</section>
<section id="v-cats" class="view"><h2>🗂 ক্যাটাগরি</h2><div class="grid" id="catgrid"></div></section>
<section id="v-search" class="view"><h2>🔎 সার্চ</h2><div class="search"><input id="q2" placeholder="নাম, ক্যাটাগরি বা কাজ লিখুন" oninput="document.getElementById('q').value=this.value;render()"></div><div class="grid" id="grid2"></div></section>
<section id="v-publish" class="view"><h2>🚀 অ্যাপ পাবলিশ করুন</h2>
 <div class="panel"><h3>ডেভেলপার সাবমিশন (GitHub দিয়ে)</h3>
 <p class="muted">আপনার GitHub repo-তে APK Release থাকলে ফর্মটি পূরণ করুন। সাবমিট চাপলে GitHub Issue তৈরি হবে — মেইনটেইনার যাচাই করে অনুমোদন দিলে অ্যাপ S-Droid-এ যোগ হবে। ভুয়া/ক্ষতিকর অ্যাপ প্রকাশ হবে না।</p>
 <label>অ্যাপের নাম *</label><input id="p_name" placeholder="My App">
 <label>GitHub Repo লিংক *</label><input id="p_repo" placeholder="https://github.com/username/my-app">
 <label>APK Release লিংক *</label><input id="p_apk" placeholder="https://github.com/username/my-app/releases/latest">
 <label>Package নাম</label><input id="p_pkg" placeholder="com.example.myapp">
 <label>Icon লিংক</label><input id="p_icon" placeholder="https://…/icon.png">
 <label>ক্যাটাগরি</label><select id="p_cat"><option>System</option><option>Security</option><option>Multimedia</option><option>Games</option><option>Money</option><option>Tools</option><option>Education</option></select>
 <label>বিবরণ *</label><textarea id="p_desc" placeholder="অ্যাপটি কী করে, কার জন্য…"></textarea>
 <p><button class="btn" onclick="submitApp()">GitHub-এ সাবমিট করুন</button></p></div>
 <div class="panel"><h3>👑 Admin: নিজে নতুন অ্যাপ যোগ করুন</h3>
 <p class="muted">Mehebub/admin-এর জন্য — তথ্য দিলে <b>apps.json</b> entry ও F-Droid metadata তৈরি হবে। কপি করে repo-তে বসালেই পরের workflow আপডেটে অ্যাপ লাইভ হবে।</p>
 <label>অ্যাপের নাম</label><input id="a_name"><label>Repo নাম (শুধু নাম)</label><input id="a_repo" placeholder="my-new-app">
 <label>Package</label><input id="a_pkg" placeholder="com.cyberteamhelp.newapp">
 <label>ক্যাটাগরি</label><select id="a_cat"><option>System</option><option>Security</option><option>Multimedia</option><option>Games</option><option>Money</option><option>Tools</option></select>
 <label>সংক্ষিপ্ত বিবরণ</label><input id="a_sum"><label>বিস্তারিত বিবরণ</label><textarea id="a_desc"></textarea>
 <p><button class="btn" onclick="adminGen()">Metadata তৈরি করুন</button> <button class="btn ghost" onclick="copyOut()">কপি করুন</button></p>
 <pre id="adminOut">এখানে তৈরি JSON/YAML দেখাবে…</pre></div>
</section>
<section id="v-settings" class="view"><h2>⚙ সেটিংস</h2><div class="panel">
 <div class="switch"><span>✨ অ্যানিমেশন ও ইফেক্ট</span><input type="checkbox" id="anim" checked style="width:auto" onchange="document.body.classList.toggle('noanim',!this.checked)"></div>
 <div class="switch"><span>🌌 পার্টিকল ব্যাকগ্রাউন্ড</span><input type="checkbox" id="particles" checked style="width:auto"></div>
 <p class="muted"><b>S-Droid Repo লিংক</b> — F-Droid অ্যাপে যোগ করলে সব অ্যাপের আপডেট পাবেন:</p>
 <pre>https://mehebubhasanshimul.github.io/s-droid/fdroid/repo</pre>
 <img class="qr" src="qr.png" alt="S-Droid QR">
 <p><button class="btn" onclick="copyText('https://mehebubhasanshimul.github.io/s-droid/fdroid/repo')">লিংক কপি</button>
 <a class="btn ghost" href="https://github.com/mehebubhasanshimul/s-droid">GitHub Repo</a></p>
 <p class="muted">Developer: <b>MEHEBUB HASAN SHIMUL</b> · CYBER TEAM HELP<br>ইনস্টল বাটন GitHub Release থেকে APK ডাউনলোড করে। অজানা উৎস থেকে ইনস্টলের অনুমতি Android চাইতে পারে।</p>
</div></section>
</main>
<nav id="nav"></nav>
<div class="modal" id="modal" onclick="if(event.target==this)closeM()"><div class="sheet" id="sheet"></div></div>
<div class="toast" id="toast"></div>
<script>
const APPS=__APPS__;
const CATS=["সব",...new Set(APPS.flatMap(a=>a.categories))];let cat="সব";
const GRADS=[["#0099ff","#39d353"],["#00d4ff","#7b2fff"],["#39ff14","#0099ff"],["#ff2d78","#7b2fff"],["#ffb300","#ff2d78"],["#00e5a0","#0099ff"]];
const $=id=>document.getElementById(id);
function ava(a,i){const g=GRADS[i%GRADS.length];return `<div class="ava" style="background:linear-gradient(135deg,${g[0]},${g[1]})">${a.name.replace(/[^A-Za-z]/g,'').slice(0,1)||'S'}</div>`}
function card(a,i){return `<article class="card" style="animation-delay:${i*45}ms" onclick="detail(${i})">${ava(a,i)}<h3>${a.name}</h3><div class="sum">${a.summary}</div><div class="meta">v${a.version} · ${a.categories.join(', ')}</div><button class="install" onclick="event.stopPropagation();location.href='${a.apk}'">⬇ ইনস্টল</button></article>`}
function render(){const q=($('q').value||'').toLowerCase();const list=APPS.map((a,i)=>[a,i]).filter(([a])=>(cat==='সব'||a.categories.includes(cat))&&(!q||(a.name+' '+a.summary+' '+a.categories.join(' ')).toLowerCase().includes(q)));
 $('grid').innerHTML=list.map(([a,i])=>card(a,i)).join('')||'<p class="muted">কোনো অ্যাপ পাওয়া যায়নি।</p>';
 $('grid2').innerHTML=$('grid').innerHTML;$('count').textContent=list.length;
 $('featured').innerHTML=APPS.slice(0,4).map((a,i)=>card(a,i)).join('');
 $('chips').innerHTML=CATS.map(c=>`<button class="chip ${c===cat?'on':''}" onclick="cat='${c}';render()">${c}</button>`).join('');
 $('catgrid').innerHTML=CATS.slice(1).map((c,i)=>`<article class="card" onclick="cat='${c}';render();go('home')"><div class="ava" style="background:linear-gradient(135deg,${GRADS[i%6][0]},${GRADS[i%6][1]})">🗂</div><h3>${c}</h3><div class="sum">${APPS.filter(a=>a.categories.includes(c)).length}টা অ্যাপ</div></article>`).join('');}
function detail(i){const a=APPS[i];$('sheet').innerHTML=`<div class="row">${ava(a,i)}<div><h2 style="margin:0">${a.name}</h2><div class="meta">v${a.version} · ${a.categories.join(', ')}</div><div class="muted">MEHEBUB HASAN SHIMUL</div></div></div>
<p class="muted">${a.description}</p><p class="muted"><b>Package:</b> ${a.package}<br><b>Repo:</b> ${a.owner}/${a.repo}</p>
<p><a class="btn" href="${a.apk}">⬇ ইনস্টল / আপডেট</a> <a class="btn ghost" href="${a.release}">Release পেজ</a> <button class="btn ghost" onclick="closeM()">বন্ধ</button></p>
<p class="muted">আপডেট পেতে F-Droid অ্যাপে S-Droid repo যোগ করুন (সেটিংসে QR আছে), অথবা এখান থেকে নতুন APK নামিয়ে ইনস্টল করুন — আগের ডেটা থাকবে।</p>`;$('modal').classList.add('on')}
function closeM(){$('modal').classList.remove('on')}
const TABS=[["home","🏠","হোম"],["cats","🗂","ক্যাটাগরি"],["search","🔎","সার্চ"],["publish","🚀","পাবলিশ"],["settings","⚙","সেটিংস"]];
$('nav').innerHTML=TABS.map(t=>`<button data-v="${t[0]}" onclick="go('${t[0]}')"><span>${t[1]}</span>${t[2]}</button>`).join('');
function go(v){document.querySelectorAll('.view').forEach(e=>e.classList.remove('on'));$('v-'+v).classList.add('on');
 document.querySelectorAll('nav button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));scrollTo({top:0,behavior:'smooth'})}
function toast(m){$('toast').textContent=m;$('toast').classList.add('on');setTimeout(()=>$('toast').classList.remove('on'),2200)}
function copyText(t){navigator.clipboard&&navigator.clipboard.writeText(t);toast('কপি হয়েছে ✅')}
function submitApp(){const v=id=>$(id).value.trim();if(!v('p_name')||!v('p_repo')||!v('p_apk')||!v('p_desc')){toast('নাম, Repo, APK লিংক ও বিবরণ লাগবে');return}
 const body=`## অ্যাপ পাবলিশ সাবমিশন\n\n- **নাম:** ${v('p_name')}\n- **GitHub Repo:** ${v('p_repo')}\n- **APK Release:** ${v('p_apk')}\n- **Package:** ${v('p_pkg')}\n- **Icon:** ${v('p_icon')}\n- **ক্যাটাগরি:** ${v('p_cat')}\n\n### বিবরণ\n${v('p_desc')}\n\n---\nমেইনটেইনার যাচাই: APK Release আছে কিনা, ক্ষতিকর নয় কিনা, তারপর apps.json-এ যোগ করে অনুমোদন দিন।`;
 location.href='https://github.com/mehebubhasanshimul/s-droid/issues/new?labels=app-submission&title='+encodeURIComponent('[Publish] '+v('p_name'))+'&body='+encodeURIComponent(body)}
function adminGen(){const v=id=>$(id).value.trim();const entry={name:v('a_name'),package:v('a_pkg'),repo:v('a_repo'),categories:[v('a_cat')],summary:v('a_sum'),description:v('a_desc')};
 $('adminOut').textContent='apps.json-এর "apps" তালিকায় যোগ করুন:\n'+JSON.stringify(entry,null,2)+'\n\nfdroid/metadata/'+entry.package+'.yml:\nCategories: ['+entry.categories[0]+']\nLicense: Unknown\nAuthorName: "MEHEBUB HASAN SHIMUL"\nSourceCode: https://github.com/mehebubhasanshimul/'+entry.repo+'\nName: "'+entry.name+'"\nSummary: "'+entry.summary+'"\nDescription: |-\n  '+entry.description;toast('Metadata তৈরি ✅')}
function copyOut(){copyText($('adminOut').textContent)}
render();go('home');
const cv=$('fx'),cx=cv.getContext('2d');let W,H,ps=[];
function size(){W=cv.width=innerWidth;H=cv.height=innerHeight;ps=Array.from({length:Math.min(70,W/14)},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2+.6,s:Math.random()*.55+.15,c:Math.random()<.5?'0,212,255':'57,255,20'}))}
size();addEventListener('resize',size);
(function loop(){requestAnimationFrame(loop);cx.clearRect(0,0,W,H);if(!$('particles').checked)return;
 for(const p of ps){p.y-=p.s;if(p.y<-4){p.y=H+4;p.x=Math.random()*W}cx.beginPath();cx.arc(p.x,p.y,p.r,0,7);cx.fillStyle=`rgba(${p.c},.75)`;cx.shadowColor=`rgba(${p.c},.9)`;cx.shadowBlur=9;cx.fill()}})();
</script></body></html>'''
html=HTML.replace("__APPS__",APPS)
(ROOT/"site/index.html").write_text(html,encoding="utf-8")
app_html=html.replace("background.webp","https://mehebubhasanshimul.github.io/s-droid/background.webp").replace("icon.webp","https://mehebubhasanshimul.github.io/s-droid/icon.webp").replace("qr.png","https://mehebubhasanshimul.github.io/s-droid/qr.png").replace('href="fdroid/repo"','href="https://mehebubhasanshimul.github.io/s-droid/fdroid/repo"')
(ROOT/"android/app/src/main/assets/index.html").write_text(app_html,encoding="utf-8")
print("store generated",len(html),len(apps),"apps")
