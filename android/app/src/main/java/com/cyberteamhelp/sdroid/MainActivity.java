package com.cyberteamhelp.sdroid;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.DownloadManager;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.os.Environment;
import android.view.View;
import android.webkit.DownloadListener;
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
    private static final String STORE_URL = "https://mehebubhasanshimul.github.io/s-droid/";
    private static final String VERSION_URL =
            "https://raw.githubusercontent.com/mehebubhasanshimul/s-droid/main/android/version.json";
    private static final int VERSION_CODE = 1;

    @Override protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        web = new WebView(this);
        web.setBackgroundColor(0xFF02070D);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                String url = r.getUrl().toString();
                if (url.endsWith(".apk")) { download(url); return true; }
                if (url.contains("github.com") && (url.contains("/issues/new") || url.contains("/releases"))) {
                    startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
                    return true;
                }
                return false;
            }
            @Override public void onReceivedError(WebView v, WebResourceRequest r,
                                                  android.webkit.WebResourceError e) {
                if (r.isForMainFrame()) v.loadUrl("file:///android_asset/index.html");
            }
        });
        web.setDownloadListener(new DownloadListener() {
            @Override public void onDownloadStart(String url, String ua, String cd, String mime, long len) {
                download(url);
            }
        });
        setContentView(web);
        // Super fast: embedded store first, live site refresh in background check
        web.loadUrl("file:///android_asset/index.html");
        checkUpdate();
    }

    private void download(String url) {
        try {
            String name = URLUtil.guessFileName(url, null, "application/vnd.android.package-archive");
            if (!name.endsWith(".apk")) name = "s-droid-app.apk";
            DownloadManager.Request req = new DownloadManager.Request(Uri.parse(url));
            req.setTitle(name);
            req.setDescription("S-Droid থেকে ডাউনলোড হচ্ছে");
            req.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED);
            req.setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, name);
            req.setMimeType("application/vnd.android.package-archive");
            ((DownloadManager) getSystemService(DOWNLOAD_SERVICE)).enqueue(req);
            Toast.makeText(this, "ডাউনলোড শুরু — শেষ হলে নোটিফিকেশন থেকে ইনস্টল করুন", Toast.LENGTH_LONG).show();
        } catch (Exception e) {
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
        }
    }

    private void checkUpdate() {
        new Thread(() -> {
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(VERSION_URL).openConnection();
                c.setConnectTimeout(6000); c.setReadTimeout(6000);
                BufferedReader br = new BufferedReader(new InputStreamReader(c.getInputStream()));
                StringBuilder sb = new StringBuilder(); String line;
                while ((line = br.readLine()) != null) sb.append(line);
                String body = sb.toString();
                int code = 0;
                java.util.regex.Matcher m = java.util.regex.Pattern.compile("\"versionCode\"\\s*:\\s*(\\d+)").matcher(body);
                if (m.find()) code = Integer.parseInt(m.group(1));
                if (code > VERSION_CODE) {
                    runOnUiThread(() -> new AlertDialog.Builder(this)
                            .setTitle("S-Droid আপডেট আছে")
                            .setMessage("নতুন সংস্করণ এসেছে। এখন আপডেট করবেন?")
                            .setPositiveButton("আপডেট", (d, w) -> download(
                                    "https://github.com/mehebubhasanshimul/s-droid/releases/latest/download/app-debug.apk"))
                            .setNegativeButton("পরে", null).show());
                }
            } catch (Exception ignored) { }
        }).start();
    }

    @Override public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack(); else super.onBackPressed();
    }
}
