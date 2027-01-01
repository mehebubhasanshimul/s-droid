# S-Droid-এ অ্যাপ পাবলিশ সিস্টেম

## যে কেউ পাবলিশ করতে পারবে (GitHub দিয়ে)
1. নিজের GitHub repo-তে অ্যাপের APK **Release** প্রকাশ করুন (asset নাম `app-debug.apk` হলে ইনস্টল বাটন সরাসরি কাজ করবে)।
2. S-Droid অ্যাপ/ওয়েবসাইটে **🚀 পাবলিশ** ট্যাবে ফর্ম পূরণ করুন, অথবা সরাসরি Issue খুলুন:
   `https://github.com/mehebubhasanshimul/s-droid/issues/new?template=app-submission.yml`
3. মেইনটেইনার (Mehebub) যাচাই করবেন: APK Release আছে কিনা, অ্যাপ ক্ষতিকর/ভুয়া নয় কিনা, বিবরণ ঠিক আছে কিনা।
4. অনুমোদন হলে মেইনটেইনার `apps.json`-এ entry যোগ করবেন — পরের workflow আপডেটে (প্রতিদিন অটো) অ্যাপ S-Droid স্টোর ও S-Droid repo-তে লাইভ হবে।
5. আপডেট: নিজের repo-তে নতুন Release দিলেই S-Droid অটো নতুন APK নেবে।

**অটো-পাবলিশ নেই** — রিভিউ ছাড়া কোনো অ্যাপ প্রকাশ হবে না। গেম চিট, SMS বোম্বার, ব্যক্তিগত তথ্য/পাসওয়ার্ড টুল denylist-এ, কখনো যোগ হবে না।

## Admin (Mehebub) নিজে নতুন অ্যাপ যোগ করা
- S-Droid অ্যাপ/ওয়েবসাইট → **পাবলিশ → 👑 Admin** ফর্মে তথ্য দিন → তৈরি `apps.json` entry কপি করে repo-র `apps.json`-এর `apps` তালিকায় বসান → commit। ব্যস, workflow বাকিটা করবে।
- অথবা সরাসরি `apps.json`-এ হাতে entry যোগ করুন: `name, package, repo, categories, summary, description`।

## S-Droid Android অ্যাপ
- Source: `android/` ফোল্ডার (package `com.cyberteamhelp.sdroid`)।
- APK বানাতে `docs/APP-WORKFLOW-PASTE-BN.md`-এর workflow paste করুন — Release-এ `app-debug.apk` উঠবে।
- অ্যাপে ইন-অ্যাপ আপডেট চেক আছে (`android/version.json`)।
