# S-Droid চালু করার ধাপ (Mehebub-এর কাজ)

GitHub App দিয়ে নতুন repo বানানো যায় না (403 যাচাই করা), তাই এই ধাপগুলো একবার করতে হবে:

1. **Repo বানাও:** GitHub-এ নতুন **public** repo বানাও, নাম ঠিক `s-droid` (খালি রাখো, README যোগ কোরো না)।
   `https://github.com/new`
2. **Select করো:** এই লিংকে গিয়ে `s-droid` select করে Save/Accept করো, তারপর RIPA-কে "push করো" বলো — RIPA সব ফাইল push করে দেবে।
   `https://github.com/apps/meta-muse-ai/installations/new`
3. **Workflow paste:** repo-তে `.github/workflows/update-s-droid.yml` ফাইল বানিয়ে `docs/WORKFLOW-PASTE-BN.md`-এর পুরো লেখাটা paste করো (GitHub App workflow ফাইল push করতে পারে না)।
4. **Pages চালু:** repo Settings → Pages → Source: **GitHub Actions** সিলেক্ট করো।
5. **Signing secret:** `docs/SIGNING-KEY-BN.md` অনুযায়ী secret বসাও। Secret ছাড়াও চলবে, কিন্তু unsigned warning আসবে।
6. **চালাও:** Actions → "Update S-Droid repo" → Run workflow। শেষ হলে repo লাইভ:
   `https://mehebubhasanshimul.github.io/s-droid/fdroid/repo`

## ফোনে যোগ করা

F-Droid অ্যাপ → Settings → Repositories → **+** → QR স্ক্যান করো অথবা উপরের লিংক বসিয়ে Add চাপো। Refresh করলেই S-Droid-এর সব অ্যাপ দেখাবে।
