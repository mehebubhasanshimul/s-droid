#!/usr/bin/env python3
"""S-Droid repo updater.

Downloads the latest APK release asset for every app in apps.json into
fdroid/repo/, writes fdroid/metadata/<package>.yml, then (in CI or locally)
`fdroid update` builds the signed index. With --all it also scans every
public repo of the owner for APK releases (denylist still applies), so new
apps appear automatically. Duplicate packages: newest release wins.
"""
import argparse, json, os, shutil, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def api(path):
    req = urllib.request.Request(API + path, headers={
        "User-Agent": "S-Droid-updater", "Accept": "application/vnd.github+json",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def latest_apk(owner, repo):
    try:
        rel = api(f"/repos/{owner}/{repo}/releases/latest")
    except urllib.error.HTTPError as e:
        return None, f"no release ({e.code})"
    apks = [a for a in rel.get("assets", []) if a["name"].lower().endswith(".apk")]
    if not apks:
        return None, "release has no APK"
    apks.sort(key=lambda a: a["size"], reverse=True)
    return (rel, apks[0]), None

def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "S-Droid-updater"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)

def yaml_escape(s):
    return json.dumps(s, ensure_ascii=False)

def write_metadata(app, owner):
    lines = [
        f"Categories: [{', '.join(app.get('categories', ['System']))}]",
        "License: Unknown",
        f"AuthorName: {yaml_escape('MEHEBUB HASAN SHIMUL')}",
        f"SourceCode: https://github.com/{owner}/{app['repo']}",
        f"IssueTracker: https://github.com/{owner}/{app['repo']}/issues",
        f"Name: {yaml_escape(app['name'])}",
        f"Summary: {yaml_escape(app['summary'])}",
        "Description: |-",
        "  " + app["description"].replace("\n", "\n  "),
        "  ",
        "  S-Droid by CYBER TEAM HELP — Developer: MEHEBUB HASAN SHIMUL",
        "",
    ]
    (ROOT / "fdroid/metadata" / f"{app['package']}.yml").write_text("\n".join(lines), encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="scan all owner repos too")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = json.loads((ROOT / "apps.json").read_text(encoding="utf-8"))
    owner, denylist = cfg["owner"], set(cfg.get("denylist_repos", []))
    apps = {a["repo"]: a for a in cfg["apps"]}
    if args.all:
        page = 1
        while True:
            repos = api(f"/users/{owner}/repos?per_page=100&page={page}")
            if not repos: break
            for r in repos:
                if r["name"] not in apps and r["name"] not in denylist and not r.get("fork"):
                    apps[r["name"]] = {"repo": r["name"], "package": None,
                        "name": r["name"], "summary": (r.get("description") or "CYBER TEAM HELP app")[:80],
                        "categories": ["System"],
                        "description": r.get("description") or f"{r['name']} — CYBER TEAM HELP-এর অ্যাপ।"}
            page += 1
    repo_dir = ROOT / "fdroid/repo"; repo_dir.mkdir(parents=True, exist_ok=True)
    icons_dir = repo_dir / "icons"; icons_dir.mkdir(parents=True, exist_ok=True)
    src_icon = ROOT / "site/icon.png"
    if src_icon.exists():
        shutil.copyfile(src_icon, icons_dir / "icon.png")
    (ROOT / "fdroid/metadata").mkdir(parents=True, exist_ok=True)
    included, excluded = [], []
    for repo, app in sorted(apps.items()):
        if repo in denylist:
            excluded.append((repo, "denylist")); continue
        found, err = latest_apk(owner, repo)
        if not found:
            excluded.append((repo, err)); continue
        rel, asset = found
        dest = repo_dir / f"{repo}.apk"
        if not args.dry_run:
            download(asset["browser_download_url"], dest)
            if app.get("package"):
                write_metadata(app, owner)
        included.append((repo, rel.get("tag_name"), asset["name"], asset["size"]))
        print(f"OK  {repo} {rel.get('tag_name')} {asset['name']} {asset['size']}B")
    for repo, why in excluded:
        print(f"SKIP {repo}: {why}")
    report = {"included": included, "excluded": excluded}
    (ROOT / "inventory-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nIncluded {len(included)}, excluded {len(excluded)}")
    return 0 if included else 1

if __name__ == "__main__":
    sys.exit(main())
