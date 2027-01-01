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
    private static final int VERSION_CODE = 2;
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
        checkUpdate();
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

    private void checkUpdate() {
        new Thread(() -> {
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(VERSION_URL).openConnection();
                c.setConnectTimeout(6000); c.setReadTimeout(6000);
                BufferedReader br = new BufferedReader(new InputStreamReader(c.getInputStream()));
                StringBuilder sb = new StringBuilder(); String line;
                while ((line = br.readLine()) != null) sb.append(line);
                int code = 0;
                java.util.regex.Matcher m = java.util.regex.Pattern
                        .compile("\"versionCode\"\\s*:\\s*(\\d+)").matcher(sb.toString());
                if (m.find()) code = Integer.parseInt(m.group(1));
                if (code > VERSION_CODE) {
                    runOnUiThread(() -> new AlertDialog.Builder(this)
                            .setTitle("S-Droid আপডেট আছে")
                            .setMessage("নতুন সংস্করণ এসেছে। এখন আপডেট করবেন?")
                            .setPositiveButton("আপডেট", (d, w) -> download(
                                    "https://github.com/mehebubhasanshimul/s-droid/releases/latest/download/app-debug.apk",
                                    "com.cyberteamhelp.sdroid", "S-Droid"))
                            .setNegativeButton("পরে", null).show());
                }
            } catch (Exception ignored) { }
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
