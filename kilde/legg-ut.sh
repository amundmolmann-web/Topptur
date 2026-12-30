# Legger ny versjon ut til appen. Bruk: bash legg-ut.sh "hva som er nytt"
set -e
cd /home/claude/apk; python3 sett.py >/dev/null
python3 /home/claude/port.py
R=/home/claude/topptur-repo; rm -rf $R/app; cp -r assets $R/app; rm -f $R/app/start.json
cp -r AndroidManifest.xml src res skall.js sett.py bygg.sh ikon.py versjon skallversjon stoff.json legg-ut.sh $R/kilde/; cp ../topptur/index.html $R/kilde/topptur-kilde.html
cd $R; git add -A; ! git ls-files | grep -E 'p12|passord|start.json'; git commit -qm "Versjon $(cat kilde/versjon): $1"; git push origin main 2>&1 | tail -1
