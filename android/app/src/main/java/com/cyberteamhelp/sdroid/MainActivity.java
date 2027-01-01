package com.cyberteamhelp.sdroid;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.DownloadManager;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.pm.PackageInfo;
import android.database.Cursor;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.Handler;
import android.os.Looper;
import android.webkit.JavascriptInterface;
import android.webkit.URLUtil;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;

public class MainActivity extends Activity {
    private WebView web;
    private static final String VERSION_URL =
            "https://raw.githubusercontent.com/mehebubhasanshimul/s-droid/main/android/version.json";
    private static final int VERSION_CODE = 3;
    private static final String VERSION_NAME = "2.1.0";
    private long downloadId = -1;
    private String downloadPkg = "";
    private final Handler handler = new Handler(Looper.getMainLooper());

    @Override protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        web = new WebView(this);
        web.setBackgroundColor(0xFF02070D);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        web.setWebChromeClient(new WebChromeClient());
        web.addJavascriptInterface(new Bridge(), "SDroid");
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                String url = r.getUrl().toString();
                if (url.endsWith(".apk")) { download(url, "", ""); return true; }
                if (url.contains("github.com") && (url.contains("/issues/new") || url.contains("/releases")
                        || url.matches("https://github\\.com/[^/]+/[^/]+/?"))) {
                    startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
                    return true;
                }
                return false;
            }
        });
        setContentView(web);
        registerReceiver(onComplete, new IntentFilter(DownloadManager.ACTION_DOWNLOAD_COMPLETE),
                Build.VERSION.SDK_INT >= 33 ? Context.RECEIVER_EXPORTED : 0);
        web.loadUrl("file:///android_asset/index.html");
        handler.postDelayed(() -> checkUpdate(false), 1600);
    }

    public class Bridge {
        @JavascriptInterface public void install(String url, String pkg, String name) {
            runOnUiThread(() -> download(url, pkg, name));
        }
        @JavascriptInterface public String installedVersion(String pkg) {
            try {
                PackageInfo pi = getPackageManager().getPackageInfo(pkg, 0);
                return pi.versionName == null ? "" : pi.versionName;
            } catch (Exception e) { return ""; }
        }
        @JavascriptInterface public void checkUpdate(boolean manual) {
            runOnUiThread(() -> MainActivity.this.checkUpdate(manual));
        }
        @JavascriptInterface public String appVersion() { return VERSION_NAME; }
        @JavascriptInterface public int appVersionCode() { return VERSION_CODE; }
        @JavascriptInterface public void remindLater(int code) {
            getSharedPreferences("sdroid", MODE_PRIVATE).edit()
                .putLong("remind_until", System.currentTimeMillis() + 24L*3600*1000)
                .putInt("remind_code", code).apply();
        }
        @JavascriptInterface public void openApp(String pkg) {
            runOnUiThread(() -> {
                Intent i = getPackageManager().getLaunchIntentForPackage(pkg);
                if (i != null) startActivity(i);
                else Toast.makeText(MainActivity.this, "অ্যাপ খোলা যাচ্ছে না", Toast.LENGTH_SHORT).show();
            });
        }
    }

    private void download(String url, String pkg, String name) {
        try {
            downloadPkg = pkg == null ? "" : pkg;
            String file = URLUtil.guessFileName(url, null, "application/vnd.android.package-archive");
            if (!file.endsWith(".apk")) file = "s-droid-app.apk";
            DownloadManager.Request req = new DownloadManager.Request(Uri.parse(url));
            req.setTitle(name == null || name.isEmpty() ? file : name);
            req.setDescription("S-Droid থেকে ডাউনলোড হচ্ছে");
            req.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED);
            req.setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, file);
            req.setMimeType("application/vnd.android.package-archive");
            downloadId = ((DownloadManager) getSystemService(DOWNLOAD_SERVICE)).enqueue(req);
            Toast.makeText(this, "ডাউনলোড শুরু হয়েছে", Toast.LENGTH_SHORT).show();
            pollProgress();
        } catch (Exception e) {
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
        }
    }

    private void pollProgress() {
        handler.postDelayed(() -> {
            if (downloadId < 0) return;
            DownloadManager dm = (DownloadManager) getSystemService(DOWNLOAD_SERVICE);
            try (Cursor c = dm.query(new DownloadManager.Query().setFilterById(downloadId))) {
                if (c != null && c.moveToFirst()) {
                    long done = c.getLong(c.getColumnIndexOrThrow(DownloadManager.COLUMN_BYTES_DOWNLOADED_SO_FAR));
                    long total = c.getLong(c.getColumnIndexOrThrow(DownloadManager.COLUMN_TOTAL_SIZE_BYTES));
                    int status = c.getInt(c.getColumnIndexOrThrow(DownloadManager.COLUMN_STATUS));
                    int pct = total > 0 ? (int) (done * 100 / total) : 0;
                    web.evaluateJavascript("window.onDlProgress&&onDlProgress('" + downloadPkg + "'," + pct + ")", null);
                    if (status == DownloadManager.STATUS_RUNNING || status == DownloadManager.STATUS_PENDING
                            || status == DownloadManager.STATUS_PAUSED) pollProgress();
                }
            } catch (Exception ignored) { }
        }, 600);
    }

    private final BroadcastReceiver onComplete = new BroadcastReceiver() {
        @Override public void onReceive(Context ctx, Intent intent) {
            long id = intent.getLongExtra(DownloadManager.EXTRA_DOWNLOAD_ID, -1);
            if (id != downloadId) return;
            web.evaluateJavascript("window.onDlProgress&&onDlProgress('" + downloadPkg + "',100)", null);
            try {
                DownloadManager dm = (DownloadManager) getSystemService(DOWNLOAD_SERVICE);
                Uri uri = dm.getUriForDownloadedFile(id);
                if (uri != null) {
                    Intent install = new Intent(Intent.ACTION_VIEW);
                    install.setDataAndType(uri, "application/vnd.android.package-archive");
                    install.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_ACTIVITY_NEW_TASK);
                    startActivity(install);
                }
            } catch (Exception e) {
                Toast.makeText(ctx, "ডাউনলোড শেষ — নোটিফিকেশন থেকে ইনস্টল করুন", Toast.LENGTH_LONG).show();
            }
            downloadId = -1;
        }
    };

    private void checkUpdate(boolean manual) {
        new Thread(() -> {
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(VERSION_URL + "?t=" + System.currentTimeMillis()).openConnection();
                c.setConnectTimeout(7000); c.setReadTimeout(7000);
                c.setRequestProperty("Cache-Control", "no-cache");
                BufferedReader br = new BufferedReader(new InputStreamReader(c.getInputStream(), "UTF-8"));
                StringBuilder sb = new StringBuilder(); String line;
                while ((line = br.readLine()) != null) sb.append(line);
                org.json.JSONObject d = new org.json.JSONObject(sb.toString());
                int code = d.optInt("versionCode", 0);
                String version = d.optString("version", "");
                String apk = d.optString("apk",
                    "https://github.com/mehebubhasanshimul/s-droid/releases/latest/download/app-debug.apk");
                org.json.JSONArray log = d.optJSONArray("changelog");
                StringBuilder changes = new StringBuilder();
                if (log != null) for (int i = 0; i < log.length(); i++)
                    changes.append("• ").append(log.optString(i)).append("\n");
                if (changes.length() == 0) changes.append("• নতুন ফিচার ও উন্নতি\n");
                boolean newer = code > VERSION_CODE;
                if (!newer) {
                    if (manual) runOnUiThread(() -> {
                        web.evaluateJavascript("window.onUpdateCheck&&onUpdateCheck('latest','" + version + "')", null);
                        Toast.makeText(this, "✅ সর্বশেষ সংস্করণই আছে (v" + VERSION_NAME + ")", Toast.LENGTH_SHORT).show();
                    });
                    return;
                }
                android.content.SharedPreferences prefs = getSharedPreferences("sdroid", MODE_PRIVATE);
                boolean snoozed = prefs.getInt("remind_code", 0) == code
                        && prefs.getLong("remind_until", 0) > System.currentTimeMillis();
                if (snoozed && !manual) return;
                String payload = d.toString();
                runOnUiThread(() -> {
                    web.evaluateJavascript("window.onUpdateCheck&&onUpdateCheck('available','" + version + "')", null);
                    web.evaluateJavascript("window.showUpdatePopup?showUpdatePopup(" + payload + "):false",
                        value -> {
                            if (!"true".equals(value)) {
                                new AlertDialog.Builder(this)
                                    .setTitle("🚀 S-Droid আপডেট v" + version)
                                    .setMessage("বর্তমান: v" + VERSION_NAME + " → নতুন: v" + version + "\n\n✨ যা নতুন:\n" + changes)
                                    .setPositiveButton("⬆ এখন আপডেট", (dlg, w) ->
                                        download(apk, "com.cyberteamhelp.sdroid", "S-Droid আপডেট v" + version))
                                    .setNegativeButton("পরে মনে করাও", (dlg, w) ->
                                        getSharedPreferences("sdroid", MODE_PRIVATE).edit()
                                            .putLong("remind_until", System.currentTimeMillis() + 24L*3600*1000)
                                            .putInt("remind_code", code).apply())
                                    .show();
                            }
                        });
                });
            } catch (Exception e) {
                if (manual) runOnUiThread(() -> {
                    web.evaluateJavascript("window.onUpdateCheck&&onUpdateCheck('error','')", null);
                    Toast.makeText(this, "আপডেট চেক হয়নি — ইন্টারনেট দেখুন", Toast.LENGTH_SHORT).show();
                });
            }
        }).start();
    }

    @Override protected void onDestroy() {
        try { unregisterReceiver(onComplete); } catch (Exception ignored) { }
        super.onDestroy();
    }

    @Override public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack(); else super.onBackPressed();
    }
}
