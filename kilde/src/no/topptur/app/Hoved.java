package no.topptur.app;
import android.app.Activity;
import android.content.*;
import android.net.Uri;
import android.os.*;
import android.speech.RecognizerIntent;
import android.speech.tts.*;
import android.webkit.*;
import java.io.*;
import java.util.*;
import org.json.JSONObject;

public class Hoved extends Activity {
  static final String VERT = "appassets.androidplatform.net", BASE = "https://" + VERT + "/";
  static final int FIL = 1, TALE = 2, KOPI = 3, LOV = 4;
  WebView w;
  ValueCallback<Uri[]> filer;
  TextToSpeech tts;
  boolean ttsKlar;
  String kopi;
  static final int SKALL = 2;
  static final String KILDE = "https://raw.githubusercontent.com/amundmolmann-web/Topptur/main/app/";
  Oppdaterer opp;
  final Handler h = new Handler(Looper.getMainLooper());
  volatile boolean oppe, framme, sjekker;
  long sistSjekk;
  int lasting;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    opp = new Oppdaterer(new File(getFilesDir(), "web"), KILDE, SKALL, new Oppdaterer.Innebygd() { public InputStream open(String n) throws IOException { return getAssets().open(n); } });
    opp.start();
    w = new WebView(this);
    w.setBackgroundColor(getResources().getColor(R.color.bg, getTheme()));
    setContentView(w);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setAllowFileAccess(false);
    s.setAllowContentAccess(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setTextZoom(Math.min(130, Math.round(100 * getResources().getConfiguration().fontScale)));
    w.addJavascriptInterface(new Bro(), "TT");
    w.setWebViewClient(new WebViewClient() {
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl();
        if (!VERT.equals(u.getHost())) return null;
        String f = u.getPath() == null ? "" : u.getPath().substring(1);
        if (f.isEmpty()) f = "index.html";
        try {
          String m = f.endsWith(".html") ? "text/html" : f.endsWith(".js") ? "text/javascript" : f.endsWith(".css") ? "text/css"
              : f.endsWith(".json") ? "application/json" : f.endsWith(".woff2") ? "font/woff2" : "application/octet-stream";
          return new WebResourceResponse(m, m.startsWith("font") ? null : "utf-8", opp.les(f));
        } catch (IOException e) {
          return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new ByteArrayInputStream(new byte[0]));
        }
      }
      @Override public boolean shouldOverrideUrlLoading(WebView v, String url) {
        if (url.startsWith(BASE)) return false;
        if (url.startsWith("https://")) try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); } catch (ActivityNotFoundException e) { }
        return true;
      }
    });
    w.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
        if (filer != null) filer.onReceiveValue(null);
        filer = cb;
        Intent i = new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*");
        i.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, p.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE);
        try { startActivityForResult(i, FIL); } catch (ActivityNotFoundException e) { filer = null; return false; }
        return true;
      }
    });
    last();
    Varsel.sett(this);
  }

  @Override public void onBackPressed() { if (w.canGoBack()) w.goBack(); else super.onBackPressed(); }
  /** Kommer en hentet utgave ikke opp paa 20 sekunder, gaar vi tilbake til den forrige. */
  void last() {
    oppe = false; final int nr = ++lasting;
    w.clearCache(true);
    w.loadUrl(BASE + "index.html?" + opp.aktiv + "-" + nr);
    h.postDelayed(new Runnable() { int s; public void run() {
      if (oppe || nr != lasting || isDestroyed()) return;
      if (framme && ++s >= 20) { if (opp.forkast()) last(); return; }
      h.postDelayed(this, 1000);
    } }, 1000);
  }
  void sjekk(final boolean na) {
    if (sjekker || !na && System.currentTimeMillis() - sistSjekk < 1800000) return;
    sjekker = true;
    new Thread() { public void run() {
      String r;
      try { r = opp.sjekk(); sistSjekk = System.currentTimeMillis(); } catch (Exception e) { r = "feil"; }
      sjekker = false;
      if (na || r.startsWith("ny")) js("utgave", r);
    } }.start();
  }
  @Override protected void onResume() { super.onResume(); framme = true; if (oppe) { js("tilbake", null); sjekk(false); } }
  @Override protected void onPause() { super.onPause(); framme = false; if (tts != null) tts.stop(); }
  @Override protected void onDestroy() { if (tts != null) tts.shutdown(); w.destroy(); super.onDestroy(); }

  void js(final String navn, final String verdi) {
    runOnUiThread(new Runnable() { public void run() {
      w.evaluateJavascript("window.fraApp&&fraApp(" + JSONObject.quote(navn) + "," + (verdi == null ? "null" : JSONObject.quote(verdi)) + ")", null);
    } });
  }

  @Override protected void onActivityResult(int k, int r, Intent d) {
    if (k == FIL) {
      Uri[] u = null;
      if (r == RESULT_OK && d != null) {
        if (d.getClipData() != null) { u = new Uri[d.getClipData().getItemCount()]; for (int i = 0; i < u.length; i++) u[i] = d.getClipData().getItemAt(i).getUri(); }
        else if (d.getData() != null) u = new Uri[] { d.getData() };
      }
      if (filer != null) filer.onReceiveValue(u);
      filer = null;
    } else if (k == TALE) {
      ArrayList<String> l = r == RESULT_OK && d != null ? d.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS) : null;
      js("tale", l == null || l.isEmpty() ? null : l.get(0));
    } else if (k == KOPI) {
      String svar = null;
      if (r == RESULT_OK && d != null && d.getData() != null && kopi != null)
        try { OutputStream o = getContentResolver().openOutputStream(d.getData()); o.write(kopi.getBytes("UTF-8")); o.close(); svar = "ok"; } catch (Exception e) { svar = "feil"; }
      kopi = null;
      js("kopi", svar);
    }
  }

  @Override public void onRequestPermissionsResult(int k, String[] p, int[] g) {
    if (k == LOV) js("lov", g.length > 0 && g[0] == 0 ? "ja" : "nei");
  }

  File fil() { return new File(getFilesDir(), "topptur.json"); }

  static String les(InputStream i) throws IOException {
    ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384]; int n;
    while ((n = i.read(b)) > 0) o.write(b, 0, n);
    i.close(); return o.toString("UTF-8");
  }

  class Bro {
    /** Siden er tegnet og virker. */
    @JavascriptInterface public void oppe() { oppe = true; opp.ok(); sjekk(false); }
    @JavascriptInterface public int utgave() { return opp.aktiv; }
    @JavascriptInterface public boolean nyKlar() { return opp.venter(); }
    @JavascriptInterface public void sjekkNa() { sjekk(true); }
    @JavascriptInterface public void bytt() { runOnUiThread(new Runnable() { public void run() { opp.start(); last(); } }); }
    /** Lagret innhold, eller null foerste gang. */
    @JavascriptInterface public String les() {
      File[] prov = { fil(), new File(getFilesDir(), "topptur.forrige") };
      for (File f : prov) try { String t = Hoved.les(new FileInputStream(f)); new JSONObject(t); return t; } catch (Exception e) { }
      return null;
    }
    /** Skriver foerst til en ny fil, saa et avbrudd aldri oedelegger det gamle. */
    @JavascriptInterface public synchronized boolean lagre(String t) {
      try {
        File ny = new File(getFilesDir(), "topptur.ny");
        FileOutputStream o = new FileOutputStream(ny); o.write(t.getBytes("UTF-8")); o.getFD().sync(); o.close();
        if (fil().exists()) fil().renameTo(new File(getFilesDir(), "topptur.forrige"));
        return ny.renameTo(fil());
      } catch (Exception e) { return false; }
    }
    @JavascriptInterface public void snakk(final String id, final String t, final float fart) {
      runOnUiThread(new Runnable() { public void run() {
        if (tts != null && ttsKlar) { si(id, t, fart); return; }
        tts = new TextToSpeech(Hoved.this, new TextToSpeech.OnInitListener() { public void onInit(int st) {
          if (st != TextToSpeech.SUCCESS) { tts = null; js("snakket", id); return; }
          ttsKlar = true;
          tts.setLanguage(new Locale("nb", "NO"));
          tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            public void onStart(String i) { }
            public void onDone(String i) { js("snakket", i); }
            public void onError(String i) { js("snakket", i); }
            @Override public void onStop(String i, boolean x) { js("snakket", i); }
          });
          si(id, t, fart);
        } });
      } });
    }
    void si(String id, String t, float fart) { tts.setSpeechRate(fart); if (tts.speak(t, TextToSpeech.QUEUE_FLUSH, null, id) != TextToSpeech.SUCCESS) js("snakket", id); }
    @JavascriptInterface public void tie() { runOnUiThread(new Runnable() { public void run() { if (tts != null) tts.stop(); } }); }
    @JavascriptInterface public boolean lytt() {
      try {
        startActivityForResult(new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            .putExtra(RecognizerIntent.EXTRA_LANGUAGE, "nb-NO"), TALE);
        return true;
      } catch (Exception e) { return false; }
    }
    @JavascriptInterface public void kopier(final String t) {
      runOnUiThread(new Runnable() { public void run() { utklipp().setPrimaryClip(ClipData.newPlainText("Topptur", t)); } });
    }
    ClipboardManager utklipp() { return (ClipboardManager) getSystemService(CLIPBOARD_SERVICE); }
    @JavascriptInterface public String limInn() {
      try { ClipData c = utklipp().getPrimaryClip(); return c == null || c.getItemCount() == 0 ? "" : String.valueOf(c.getItemAt(0).coerceToText(Hoved.this)); } catch (Exception e) { return ""; }
    }
    /** Sender teksten til Claude-appen. Finnes den ikke, aapnes nettsiden. */
    @JavascriptInterface public void claude(final String t) {
      kopier(t);
      runOnUiThread(new Runnable() { public void run() {
        try { startActivity(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, t).setPackage("com.anthropic.claude")); }
        catch (Exception e) { try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("https://claude.ai/new"))); } catch (Exception f) { } }
      } });
    }
    @JavascriptInterface public void lagKopi(final String navn, final String t) {
      runOnUiThread(new Runnable() { public void run() {
        kopi = t;
        try { startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("application/json").putExtra(Intent.EXTRA_TITLE, navn), KOPI); }
        catch (Exception e) { js("kopi", "feil"); }
      } });
    }
    @JavascriptInterface public String varsel() {
      SharedPreferences p = Varsel.p(Hoved.this);
      return (p.getBoolean("paa", false) ? "1" : "0") + "|" + p.getInt("t", 17) + "|" + p.getInt("m", 0) + "|" + (lov() ? "1" : "0");
    }
    boolean lov() { return Build.VERSION.SDK_INT < 33 || checkSelfPermission("android.permission.POST_NOTIFICATIONS") == 0; }
    @JavascriptInterface public void settVarsel(final boolean paa, final int t, final int m) {
      runOnUiThread(new Runnable() { public void run() {
        Varsel.p(Hoved.this).edit().putBoolean("paa", paa).putInt("t", t).putInt("m", m).commit();
        Varsel.sett(Hoved.this);
        if (paa && !lov()) requestPermissions(new String[] { "android.permission.POST_NOTIFICATIONS" }, LOV);
      } });
    }
    /** Lar feltet med klokka oeverst foelge lyst eller moerkt valgt i appen. */
    @JavascriptInterface public void stang(final boolean mork) {
      runOnUiThread(new Runnable() { public void run() {
        getWindow().setStatusBarColor(mork ? 0xff1b1830 : 0xffffffff);
        android.view.View v = getWindow().getDecorView(); int f = v.getSystemUiVisibility(), l = android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
        v.setSystemUiVisibility(mork ? f & ~l : f | l);
      } });
    }
    @JavascriptInterface public void provVarsel() { Varsel.vis(Hoved.this); }
  }
}
