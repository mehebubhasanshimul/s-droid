# S-Droid 🧠⚡

<p align="center"><img src="site/icon.png" width="160" alt="S-Droid app icon"></p>

![S-Droid background](site/background.jpg)

**S-Droid by CYBER TEAM HELP** — Developer: **MEHEBUB HASAN SHIMUL**

Mehebub-এর সব Android অ্যাপ এক জায়গায়। এটা F-Droid client-এর repo format ব্যবহার করে, তাই F-Droid অ্যাপে এই repo যোগ করলেই সব অ্যাপ দেখা, ইনস্টল আর আপডেট করা যাবে।

## F-Droid অ্যাপে যোগ করো

1. F-Droid অ্যাপ খোলো → Settings → Repositories → **+**
2. এই লিংকটা বসাও:

```text
https://mehebubhasanshimul.github.io/s-droid/fdroid/repo
```

3. Add চাপো, তারপর refresh করলেই S-Droid-এর অ্যাপগুলো দেখাবে।

QR code দিয়ে যোগ করতে চাইলে S-Droid ওয়েবসাইটের QR স্ক্যান করো:
`https://mehebubhasanshimul.github.io/s-droid/`

## কীভাবে আপডেট হয়

- `apps.json`-এ অ্যাপের তালিকা থাকে। নতুন অ্যাপ যোগ করতে একটা entry বাড়ালেই হবে।
- GitHub Actions workflow (`.github/workflows/update-s-droid.yml`) প্রতিদিন ও manually চালালে প্রতিটা repo-র latest GitHub Release থেকে APK নামিয়ে `fdroid update` দিয়ে signed index বানিয়ে GitHub Pages-এ প্রকাশ করে।
- `--all` mode-এ owner-এর সব public repo scan হয়; denylist-এর repo (গেম চিট, SMS বোম্বার, ভোটার/ব্যক্তিগত তথ্য, হ্যাক টুল) কখনো যোগ হয় না।
- APK ফাইল git-এ commit হয় না — Pages artifact-এ যায়, তাই repo হালকা থাকে।

## Signing key (গুরুত্বপূর্ণ)

Repo index সাইন করতে একটা keystore লাগে। **Private key কখনো repo-তে commit করবে না।**
GitHub Secrets-এ রাখো: `FDROID_KEYSTORE_BASE64`, `FDROID_KEYSTORE_PASS`, `FDROID_KEY_PASS`, `FDROID_KEY_ALIAS`।
বিস্তারিত: [docs/SIGNING-KEY-BN.md](docs/SIGNING-KEY-BN.md)

Key হারালে F-Droid client পুরোনো repo-কে নতুন key দিয়ে বিশ্বাস করবে না — ব্যবহারকারীদের repo মুছে আবার যোগ করতে হবে। তাই keystore-এর backup নিরাপদ জায়গায় রাখো।
