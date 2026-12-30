package no.topptur.app;
import android.app.*;
import android.content.*;
import android.os.Build;
import java.util.Calendar;

/** Daglig paaminnelse. Settes paa nytt etter omstart og etter hvert varsel. */
public class Varsel extends BroadcastReceiver {
  static final String KANAL = "paaminnelse";
  static SharedPreferences p(Context c) { return c.getSharedPreferences("varsel", 0); }

  static void sett(Context c) {
    AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
    PendingIntent pi = PendingIntent.getBroadcast(c, 1, new Intent(c, Varsel.class).setAction("no.topptur.VARSLE"),
        PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    am.cancel(pi);
    if (!p(c).getBoolean("paa", false)) return;
    Calendar k = Calendar.getInstance();
    k.set(Calendar.HOUR_OF_DAY, p(c).getInt("t", 17)); k.set(Calendar.MINUTE, p(c).getInt("m", 0));
    k.set(Calendar.SECOND, 0); k.set(Calendar.MILLISECOND, 0);
    if (k.getTimeInMillis() <= System.currentTimeMillis() + 1000) k.add(Calendar.DAY_OF_YEAR, 1);
    am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, k.getTimeInMillis(), pi);
  }

  @Override public void onReceive(Context c, Intent i) {
    if ("no.topptur.VARSLE".equals(i.getAction())) vis(c);
    sett(c);
  }

  static void vis(Context c) {
    try {
      NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
      Notification.Builder b = new Notification.Builder(c);
      // Kanaler kom i Android 8 og finnes ikke i biblioteket vi bygger mot.
      Class<?> K = Class.forName("android.app.NotificationChannel");
      Object kanal = K.getConstructor(String.class, CharSequence.class, int.class).newInstance(KANAL, "Daglig p\u00e5minnelse", 3);
      NotificationManager.class.getMethod("createNotificationChannel", K).invoke(nm, kanal);
      Notification.Builder.class.getMethod("setChannelId", String.class).invoke(b, KANAL);
      b.setSmallIcon(R.drawable.fjell).setColor(0xff2450b8).setAutoCancel(true)
          .setContentTitle("Tre sp\u00f8rsm\u00e5l i Topptur").setContentText("Det tar et par minutter. Du kan stoppe etterp\u00e5.")
          .setContentIntent(PendingIntent.getActivity(c, 2, new Intent(c, Hoved.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
      nm.notify(1, b.build());
    } catch (Exception e) { android.util.Log.e("Topptur", "varsel", e); }
  }
}
