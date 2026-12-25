package io.github.tadqiqotchilar.qorgon;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageInfo;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.SystemClock;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import android.window.OnBackInvokedDispatcher;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.util.Map;

/** O'yin APK ichidagi fayllardan to'liq ekranli WebView da ochiladi. */
public class OyinActivity extends Activity {
    // Google shu maqsad uchun band qilgan, internetda yo'q domen. O'ZGARTIRILMASIN: saqlangan o'yin shu manzilga bog'langan.
    private static final String HOST = "appassets.androidplatform.net", BOSH = "https://" + HOST + "/index.html";
    /** src/style.css va Vite target talab qiladigan eng eski Chromium */
    private static final int ENG_ESKI = 108;
    private static final Map<String, String> TUR = Map.of(
            "html", "text/html", "js", "text/javascript", "css", "text/css", "json", "application/json", "webp", "image/webp",
            "mp3", "audio/mpeg", "woff2", "font/woff2", "woff", "font/woff", "txt", "text/plain", "md", "text/plain");

    private WebView web;
    private long oxirgiOrqaga = -10_000;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        if (Build.VERSION.SDK_INT >= 33)
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(OnBackInvokedDispatcher.PRIORITY_DEFAULT, this::orqaga);
        if (eskiWebView()) return;

        if ((getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE) != 0) WebView.setWebContentsDebuggingEnabled(true);
        web = new WebView(this);
        web.setBackgroundColor(getColor(R.color.fon));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setVerticalScrollBarEnabled(false);
        web.setHorizontalScrollBarEnabled(false);
        web.setHapticFeedbackEnabled(false);
        web.setOnLongClickListener(v -> true); // matn belgilash menyusi chiqmasin
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100); // tizimdagi katta shrift tugmalarni buzmasin
        web.setWebViewClient(new Mijoz());
        setContentView(web);
        toliqEkran();
        web.loadUrl(BOSH);
    }

    private final class Mijoz extends WebViewClient {
        @Override
        public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl();
            if (!HOST.equals(u.getHost())) return null;
            String yol = u.getPath() == null ? "" : u.getPath().substring(1);
            try {
                String tur = TUR.getOrDefault(yol.substring(yol.lastIndexOf('.') + 1), "application/octet-stream");
                boolean matn = tur.startsWith("text/") || tur.endsWith("json");
                return new WebResourceResponse(tur, matn ? "utf-8" : null, getAssets().open(yol));
            } catch (IOException e) {
                return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", Map.of(), new ByteArrayInputStream(new byte[0]));
            }
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
            return !HOST.equals(r.getUrl().getHost());
        }

        /** Xotira yetmay tizim WebView jarayonini yopsa, ilova qulamaydi: oxirgi saqlangan joydan qayta ochiladi. */
        @Override
        public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
            if (web == v) { web = null; recreate(); }
            v.destroy();
            return true;
        }
    }

    // ---- orqaga: avval o'yin ichidagi oyna yopiladi, yopadigan narsa qolmasa ikki bosishda chiqiladi
    private void orqaga() {
        if (web == null) { finish(); return; }
        web.evaluateJavascript("window.qorgonOrqaga?qorgonOrqaga():false", j -> {
            if ("true".equals(j)) return;
            long t = SystemClock.elapsedRealtime();
            if (t - oxirgiOrqaga < 2500) { oxirgiOrqaga = -10_000; moveTaskToBack(true); return; }
            oxirgiOrqaga = t;
            Toast.makeText(this, R.string.chiqish, Toast.LENGTH_SHORT).show();
        });
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() { orqaga(); } // Android 12 va eskilari

    // ---- to'liq ekran
    @SuppressWarnings("deprecation")
    private void toliqEkran() {
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            WindowInsetsController c = getWindow().getInsetsController();
            if (c == null) return;
            c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            c.hide(WindowInsets.Type.systemBars());
        } else getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override
    public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f && web != null) toliqEkran(); }

    // ---- fonda: sahifa "yashirin" bo'ladi, o'yin o'zini saqlaydi va ovozni o'chiradi
    @Override
    protected void onPause() { if (web != null) web.onPause(); super.onPause(); }

    @Override
    protected void onResume() { super.onResume(); if (web != null) web.onResume(); }

    @Override
    protected void onDestroy() { if (web != null) { web.destroy(); web = null; } super.onDestroy(); }

    private boolean eskiWebView() {
        PackageInfo p = WebView.getCurrentWebViewPackage();
        try { if (p != null && Integer.parseInt(p.versionName.split("\\.")[0]) >= ENG_ESKI) return false; }
        catch (NumberFormatException e) { return false; } // notanish raqamlash: urinib ko'ramiz
        String id = p != null ? p.packageName : "com.google.android.webview";
        new AlertDialog.Builder(this).setTitle(R.string.eski_sarlavha).setMessage(R.string.eski_matn).setCancelable(false)
                .setNegativeButton(R.string.yopish, (d, w) -> finish())
                .setPositiveButton(R.string.yangilash, (d, w) -> {
                    try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + id))); } catch (ActivityNotFoundException e) { /* Play Market yo'q */ }
                    finish();
                }).show();
        return true;
    }
}
