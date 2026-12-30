import json,glob,shutil,os,re
s=open('/home/claude/topptur/index.html').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Familjen+Grotesk:wght@600;700&display=swap">','<link rel="stylesheet" href="f/skrift.css">')
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
r("https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/","/lib/")
r("https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js","/lib/jszip.min.js")
r("  if(!db){try{localStorage.setItem(LS,","  if(APK)return lagreTlf();\n  if(!db){try{localStorage.setItem(LS,")
r("async function last(){\n","async function last(){\n  if(APK){try{await lastTlf()}catch{}const ny=await nyttStoff();ferdigLastet();APK.oppe?.();if(ny)toast(`${ny} ${ny===1?'nytt tema':'nye temaer'} er lagt inn.`);return}\n")
r("async function ekstra(){if(!window.claude?.use)return;","async function ekstra(){if(APK)return apk();if(!window.claude?.use)return;")
r("navigator.clipboard?.writeText(t)","(APK?(APK.kopier(t),Promise.resolve()):navigator.clipboard?.writeText(t))")
r("const feilt=e=>","const feilt=e=>e?.code==='avbrutt'?'Du avbrøt.':e?.code==='opptatt'?'Fullfør det andre spørsmålet til Claude først.':")
r("const MERV=()=>[","const MERV=()=>[{v:'minn',ik:'klokke',n:'Påminnelse'},{v:'kopi',ik:'arkiv',n:'Kopi og flytting'},{v:'utgave',ik:'gren',n:'Oppgraderinger'},")
r("""  <section class="band st" style="gap:14px"><h2>Fagene dine</h2>""","""  ${utgH()}${minnH()}<section class="band st" style="gap:14px"><h2>Fagene dine</h2>""")
r("Hver del tar gjerne et minutt. La siden stå åpen.","Følg stegene i ruten.")
r("\n</style></head>","\n.cl{border:0;border-radius:20px;padding:24px;width:min(440px,calc(100vw - 32px));background:var(--bg);color:var(--ink)}.cl[open]{display:grid;gap:14px}.cl::backdrop{background:#0009}.cl ol{margin:0;padding-left:22px;display:grid;gap:8px}.cl .hint{margin:0}.cl h2{outline:0}\n</style></head>")
k=open('skall.js').read()
r("const boot=d=>",k+"\nconst boot=d=>")
if os.environ.get('TEST'):
    s=s.replace('const boot=d=>','Object.assign(window,{lagKo,GEN,regnUt,SIDE,sporsmal,nar,exRiktig,krav,S,ga,A,tegn,lagre,kortl,alleV});\nconst boot=d=>')
ut=os.environ.get('UT','assets');os.makedirs(ut+'/f',exist_ok=True);os.makedirs(ut+'/lib',exist_ok=True)
open(ut+'/index.html','w').write(s)
N='/home/claude/npmhent/node_modules/'
for f in ['pdf.min.js','pdf.worker.min.js']:shutil.copy(N+'pdfjs-dist/build/'+f,ut+'/lib/')
shutil.copy(N+'jszip/dist/jszip.min.js',ut+'/lib/')
css=''
for fam,p,v in [('Atkinson Hyperlegible','atkinson-hyperlegible',(400,700)),('Familjen Grotesk','familjen-grotesk',(600,700))]:
    for w in v:
        for sub in ('latin-ext','latin'):
            n=f'{p}-{sub}-{w}-normal.woff2';shutil.copy(f'{N}@fontsource/{p}/files/{n}',ut+'/f/')
            css+=f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:block;src:url({n}) format("woff2");unicode-range:{"U+0100-02BA,U+1E00-1E9F" if sub=="latin-ext" else "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"}}}\n'
open(ut+'/f/skrift.css','w').write(css)
d={c:{} for c in 'fag kort logg tanker valg oppg'.split()}
F=sorted(glob.glob('/tmp/claude-tool-results/*/*blob-17986629*.txt'))
for f,c in zip(F,['fag','kort','logg','valg','oppg'],strict=True):
    for l in open(f):
        if l.strip():
            x=json.loads(l);d[c][x['id']]=x['data']
print({c:len(v) for c,v in d.items()})
json.dump(d,open(ut+'/start.json','w'),ensure_ascii=False)

import hashlib
VERSJON=int(open('versjon').read());SKALL=int(open('skallversjon').read())
shutil.copy('stoff.json',ut+'/stoff.json')
F=[os.path.relpath(os.path.join(a,f),ut) for a,_,fs in os.walk(ut) for f in fs]
F=sorted(f for f in F if f not in('start.json','versjon.txt'))
open(ut+'/versjon.txt','w').write(f'v {VERSJON}\nskall {SKALL}\n'+''.join(f'fil {hashlib.sha256(open(os.path.join(ut,f),"rb").read()).hexdigest()} {f}\n' for f in F))
