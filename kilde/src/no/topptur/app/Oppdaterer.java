package no.topptur.app;
import java.io.*;
import java.net.*;
import java.security.MessageDigest;
import java.util.*;

/** Henter nye utgaver av innholdet i appen, og gaar tilbake hvis en utgave ikke starter. Uten Android-deler, saa den kan testes for seg. */
public class Oppdaterer {
  public interface Innebygd { InputStream open(String navn) throws IOException; }
  static final int MAKS = 8 << 20;
  final File rot; final String base; final int skall; final Innebygd inn; final int innebygd;
  volatile int aktiv;

  public Oppdaterer(File rot, String base, int skall, Innebygd inn) {
    this.rot = rot; this.base = base; this.skall = skall; this.inn = inn; rot.mkdirs();
    int v = 0;
    try { v = new Liste(new String(alt(inn.open("versjon.txt")), "UTF-8")).v; } catch (Exception e) { }
    innebygd = v;
  }

  static class Liste {
    int v, skall; final Map<String, String> filer = new LinkedHashMap<String, String>();
    Liste(String t) throws IOException {
      for (String l : t.split("\n")) {
        String[] d = l.trim().split(" ");
        if (d[0].equals("v")) v = Integer.parseInt(d[1]);
        else if (d[0].equals("skall")) skall = Integer.parseInt(d[1]);
        else if (d[0].equals("fil")) {
          if (d.length != 3 || !d[1].matches("[0-9a-f]{64}") || !d[2].matches("[a-z0-9][a-z0-9_-]*([./][a-z0-9_-]+)*")) throw new IOException("ugyldig liste");
          filer.put(d[2], d[1]);
        }
      }
      if (v < 1) throw new IOException("ugyldig liste");
    }
  }

  /** Velger utgave. Kalles ved oppstart og naar brukeren bytter. */
  public synchronized void start() {
    int sist = tall("aktiv"), ok = tall("ok"), forsok = tall("forsok");
    if (sist > innebygd && sist != ok && forsok >= 2) kast(sist);
    int n = innebygd;
    for (int v : hentede()) if (v > n) n = v;
    skriv("forsok", n > innebygd && n != ok ? (n == sist ? tall("forsok") + 1 : 1) : 0);
    skriv("aktiv", n); aktiv = n;
    for (int v : hentede()) if (v != n && v != ok || v <= innebygd) slett(mappe(v));
  }
  public synchronized void ok() { skriv("ok", aktiv); skriv("forsok", 0); }
  /** Utgaven kom aldri opp. Gir true hvis vi byttet til en annen. */
  public synchronized boolean forkast() {
    if (aktiv <= innebygd || aktiv == tall("ok")) return false;
    kast(aktiv); start(); return true;
  }
  public synchronized boolean venter() { for (int v : hentede()) if (v > aktiv) return true; return false; }

  public InputStream les(String navn) throws IOException {
    int a = aktiv;
    if (a > innebygd) { File f = new File(mappe(a), navn); if (f.isFile()) return new FileInputStream(f); }
    return inn.open(navn);
  }

  /** "ny", "nyapk" eller "ingen". */
  public String sjekk() throws IOException {
    Liste l = new Liste(new String(hent("versjon.txt"), "UTF-8"));
    if (l.v <= aktiv || new File(rot, "kast" + l.v).exists()) return "ingen";
    if (l.skall > skall) return "nyapk";
    if (mappe(l.v).isDirectory()) return "ny";
    if (!l.filer.containsKey("index.html")) throw new IOException("ugyldig liste");
    File t = new File(rot, "henter"); slett(t);
    for (Map.Entry<String, String> e : l.filer.entrySet()) {
      byte[] b = null;
      try { b = alt(les(e.getKey())); if (!sum(b).equals(e.getValue())) b = null; } catch (IOException x) { }
      if (b == null) { b = hent(e.getKey()); if (!sum(b).equals(e.getValue())) throw new IOException("feil innhold i " + e.getKey()); }
      File f = new File(t, e.getKey()); f.getParentFile().mkdirs();
      FileOutputStream o = new FileOutputStream(f); try { o.write(b); o.getFD().sync(); } finally { o.close(); }
    }
    synchronized (this) { if (!t.renameTo(mappe(l.v))) throw new IOException("fikk ikke lagret"); }
    return "ny";
  }

  byte[] hent(String navn) throws IOException {
    HttpURLConnection c = (HttpURLConnection) new URL(base + navn).openConnection();
    c.setConnectTimeout(15000); c.setReadTimeout(30000); c.setInstanceFollowRedirects(false); c.setUseCaches(false);
    try { if (c.getResponseCode() != 200) throw new IOException("svar " + c.getResponseCode()); return alt(c.getInputStream()); } finally { c.disconnect(); }
  }
  static byte[] alt(InputStream i) throws IOException {
    try { ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384]; int n;
      while ((n = i.read(b)) > 0) { o.write(b, 0, n); if (o.size() > MAKS) throw new IOException("for stor"); } return o.toByteArray(); } finally { i.close(); }
  }
  static String sum(byte[] b) {
    try { StringBuilder s = new StringBuilder(); for (byte x : MessageDigest.getInstance("SHA-256").digest(b)) s.append(String.format(Locale.ROOT, "%02x", x)); return s.toString(); } catch (Exception e) { throw new RuntimeException(e); }
  }
  File mappe(int v) { return new File(rot, "v" + v); }
  List<Integer> hentede() { List<Integer> l = new ArrayList<Integer>(); String[] n = rot.list(); if (n != null) for (String s : n) if (s.matches("v[0-9]{1,8}")) l.add(Integer.parseInt(s.substring(1))); return l; }
  void kast(int v) { slett(mappe(v)); try { new File(rot, "kast" + v).createNewFile(); } catch (IOException e) { } }
  static void slett(File f) { File[] l = f.listFiles(); if (l != null) for (File x : l) slett(x); f.delete(); }
  int tall(String n) { try { return Integer.parseInt(new String(alt(new FileInputStream(new File(rot, n))), "UTF-8").trim()); } catch (Exception e) { return 0; } }
  void skriv(String n, int v) { try { FileOutputStream o = new FileOutputStream(new File(rot, n)); o.write(String.valueOf(v).getBytes()); o.close(); } catch (IOException e) { } }
}
