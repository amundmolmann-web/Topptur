set -e
J=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf ut gen; mkdir -p ut/k gen
aapt package -f -m -J gen -M AndroidManifest.xml -S res -A assets -I $J -F ut/u.apk
javac -nowarn -source 8 -target 8 -bootclasspath $J -d ut/k gen/no/topptur/app/R.java src/no/topptur/app/*.java 2>&1 | grep -v -E 'Picked up|warning|Note' || true
dalvik-exchange --dex --min-sdk-version=26 --output=ut/classes.dex ut/k 2>&1 | grep -v 'Picked up' || true
(cd ut && aapt add u.apk classes.dex >/dev/null)
zipalign -f 4 ut/u.apk ut/a.apk
[ -f nokkel.p12 ] || keytool -genkeypair -keystore nokkel.p12 -storetype PKCS12 -storepass "$(tee passord.txt < <(openssl rand -hex 16))" -alias topptur -keyalg RSA -keysize 2048 -validity 20000 -dname CN=Topptur 2>&1 | grep -v 'Picked up' || true
apksigner sign --ks nokkel.p12 --ks-pass file:passord.txt --out ut/Topptur.apk ut/a.apk 2>&1 | grep -v 'Picked up' || true
apksigner verify -v --print-certs ut/Topptur.apk 2>&1 | grep -v 'Picked up' | head -12
