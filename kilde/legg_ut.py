"""Prøver, bygger og legger ut en ny versjon. Bruk: python3 kilde/legg_ut.py "hva som er nytt"
Nekter hvis en prøve feiler, versjonen ikke er økt med én, noe privat er med, eller klokka ikke er mellom 02 og 03 i Norge."""
import os,sys,json,subprocess as sp,time,urllib.request,datetime,zoneinfo
K=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(K);RAA='https://raw.githubusercontent.com/amundmolmann-web/Topptur/main/app/'
def stopp(t):print('STOPP:',t);sys.exit(1)
def kjor(*a,**e):return sp.run(a,cwd=R,env={**os.environ,**e},text=True,capture_output=True)
if len(sys.argv)<2:stopp('skriv hva som er nytt')
naa=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Oslo'))
if naa.hour!=2:stopp(f'klokka er {naa:%H:%M}. Nye versjoner legges bare ut mellom 02 og 03')
v=int(open(K+'/versjon').read());gml=int(open(R+'/app/versjon.txt').readline().split()[1])
if v!=gml+1:stopp(f'versjon er {v}, men skal være {gml+1}')
if json.load(open(K+'/nytt.json'))[0]['v']!=v:stopp('skriv øverst i nytt.json hva som er nytt i denne versjonen')
if kjor('git','diff','--quiet','origin/main','--','kilde/src','kilde/AndroidManifest.xml','kilde/skallversjon').returncode:stopp('Android-delen er endret. Den kan ikke oppdateres herfra')
b=kjor(sys.executable,K+'/bygg_app.py',UT='/tmp/topptur-prov',TEST='1')
if b.returncode:stopp(b.stderr[-1500:])
p=sp.run([sys.executable,K+'/test/prov.py','/tmp/topptur-prov'],text=True,capture_output=True);print(p.stdout[-3500:])
if p.returncode:stopp('en prøve feilet '+p.stderr[-800:])
b=kjor(sys.executable,K+'/bygg_app.py',UT=R+'/app',TEST='')
if b.returncode:stopp(b.stderr[-1500:])
kjor('git','add','-A');navn=kjor('git','ls-files').stdout.split('\n')
if [n for n in navn if n.endswith(('.p12','.jks','passord.txt','start.json'))]:stopp('noe privat er med')
kjor('git','commit','-m',f'Versjon {v}: {sys.argv[1]}');u=kjor('git','push','origin','HEAD:main')
if u.returncode:stopp('fikk ikke lagt ut: '+u.stderr[-600:])
for _ in range(20):
    try:
        if urllib.request.urlopen(RAA+'versjon.txt',timeout=20).read()==open(R+'/app/versjon.txt','rb').read():print(f'Versjon {v} ligger ute.');sys.exit(0)
    except OSError as e:print(e)
    time.sleep(25)
print('Lagt ut, men adressen viser fortsatt den gamle. Det retter seg vanligvis i løpet av noen minutter.')
