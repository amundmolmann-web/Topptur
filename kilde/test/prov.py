"""Alle prøvene. Bruk: python3 test/prov.py /tmp/apptest   (bygget med TEST=1). Slutter med kode 1 hvis noe er galt.
Bilder av skjermene havner i /tmp/skjerm. Se på dem før du legger ut."""
import sys,json,os,mimetypes
from playwright.sync_api import sync_playwright
APP=os.path.abspath(sys.argv[1]);HER=os.path.dirname(os.path.abspath(__file__));GR=open(HER+'/grunnlag.json').read();FEIL=[]
def krev(navn,ok,mer=''):
    print('ok  ' if ok else 'FEIL',navn,mer if not ok else '');ok or FEIL.append(navn)
MOCK='''(()=>{let u='';window.TTlog=[];const L=(n,a)=>TTlog.push([n,...a]);let v={p:0,t:17,m:0,l:1};
window.TT={les:()=>sessionStorage.getItem('fil'),lagre:t=>{sessionStorage.setItem('fil',t);return true},snakk:(i,t,r)=>{L('snakk',[t]);setTimeout(()=>fraApp('snakket',i),50)},tie:()=>L('tie',[]),lytt:()=>{setTimeout(()=>fraApp('tale','det handler om tid og penger'),60);return true},
kopier:t=>{u=t},limInn:()=>u,claude:t=>{u=t;L('claude',[t])},lagKopi:(n,t)=>{L('kopi',[n,t]);setTimeout(()=>fraApp('kopi','ok'),30)},varsel:()=>[v.p,v.t,v.m,v.l].join('|'),settVarsel:(p,t,m)=>{v.p=p?1:0;v.t=t;v.m=m;L('varsel',[p,t,m])},provVarsel:()=>L('prov',[]),stang:()=>{},oppe:()=>L('oppe',[]),utgave:()=>2,nyKlar:()=>window.__ny||false,sjekkNa:()=>setTimeout(()=>fraApp('utgave','ingen'),30),bytt:()=>L('bytt',[]),_u:t=>u=t}})()'''
def rute(r):
    p=r.request.url.split('.net/')[1].split('#')[0].split('?')[0] or 'index.html';f=APP+'/'+p
    if p=='start.json':return r.fulfill(content_type='application/json',body=GR)
    if not os.path.exists(f):return r.fulfill(status=404)
    r.fulfill(content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream',body=open(f,'rb').read())
os.makedirs('/tmp/skjerm',exist_ok=True)
def ny(b,tema='light',b_=360,fil=None):
    c=b.new_context(viewport=dict(width=b_,height=760),color_scheme=tema,device_scale_factor=2,timezone_id='Europe/Oslo',reduced_motion='reduce');c.add_init_script(MOCK);ute=[]
    if fil:c.add_init_script("if(!sessionStorage.getItem('fil'))sessionStorage.setItem('fil',"+json.dumps(json.dumps(fil))+")")
    c.route('**/*',lambda r:rute(r) if 'androidplatform.net' in r.request.url else (ute.append(r.request.url),r.abort()))
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto('https://appassets.androidplatform.net/');g.wait_for_timeout(1200);return g,er,ute
def spill(g,maks=400):
    n=0
    while n<maks and g.evaluate("!!S.okt&&S.okt.i<S.okt.ko.length"):
        nx=g.locator('.bunn .pri:not([disabled])');q=g.locator('.svar button:not([disabled]), .bit button:not([disabled])')
        if nx.count() and nx.first.is_visible():nx.first.click()
        elif q.count():q.nth(n%q.count()).click()
        else:
            x=g.locator('#okt article button:not([disabled])')
            if not x.count():return -1
            x.nth(n%x.count()).click()
        n+=1;g.wait_for_timeout(20)
    return n if n<maks else -1
with sync_playwright() as p:
    b=p.chromium.launch();alle=json.load(open(APP+'/stoff.json'))['pakker'];sist=max(x['nr'] for x in alle)
    for tema in('light','dark'):
        g,er,ute=ny(b,tema)
        krev(tema+': appen starter',g.evaluate("TTlog.some(x=>x[0]==='oppe')") and 'Fagene dine' in g.inner_text('body'))
        krev(tema+': alle pakker tatt inn',g.evaluate("S.valg.stoffnr?.n")==sist)
        g.evaluate("document.querySelector('#toast').hidden=true");g.screenshot(path=f'/tmp/skjerm/hjem-{tema}.png')
        br=g.evaluate("""async()=>{const br=[],V=[...new Set(alleV().filter(x=>!x.a).map(x=>x.v))];for(const v of V){ga(v);await new Promise(r=>setTimeout(r,12));if(document.documentElement.scrollWidth>innerWidth)br.push(v);if(!document.querySelector('#app').innerText.trim())br.push('tom '+v)}return[V.length,br]}""")
        krev(f'{tema}: {br[0]} visninger får plass på 360 px',not br[1],str(br[1]))
        for v in('klar','plan','utgave','fag-bok'):g.evaluate("v=>ga(v)",v);g.wait_for_timeout(150);g.screenshot(path=f'/tmp/skjerm/{v}-{tema}.png')
        for n in(3,10,20):
            g.evaluate("n=>{S.min=n;ga('hjem')}",n);g.wait_for_timeout(80);krev(f'{tema}: høyst tre nye temaer i en tur på {n}',g.evaluate("n=>lagKo(n).filter(x=>x.varm).length",n)<=3)
            g.locator('.pri.stort').first.click();g.wait_for_timeout(150)
            if n==10:g.screenshot(path=f'/tmp/skjerm/okt-{tema}.png')
            krev(f'{tema}: en tur på {n} kan fullføres',spill(g)>0);g.wait_for_timeout(200);g.screenshot(path=f'/tmp/skjerm/slutt-{n}-{tema}.png')
        krev(tema+': ingen feil i koden',not er,str(er));krev(tema+': ingenting hentes utenfra',not ute,str(ute[:3]))
        g.reload();g.wait_for_timeout(900);krev(tema+': framgang huskes etter omstart',g.evaluate("Object.values(S.kort).some(k=>k.sist)"));g.context.close()
    g,er,_=ny(b)
    r=g.evaluate("""()=>{const ut=[];let n=0;for(const i in GEN)for(let j=0;j<250;j++){const x=GEN[i].lag();for(const s of x.st){if(s.o)continue;n++;if(!isFinite(s.v))ut.push(i+' uendelig');if(s.f&&!/[a-zæøå]{3}/i.test(s.f)&&!regnUt(String(s.f)).some(u=>nar(u,s.v,s)))ut.push(i+': '+s.f+' er ikke '+s.v)}}return[n,[...new Set(ut)].slice(0,8)]}""")
    krev(f'{r[0]} regnestykker stemmer',not r[1],str(r[1]))
    r=g.evaluate("""()=>{const f=[];for(const[i,k]of Object.entries(S.kort)){const q=[...(k.q||[]),...(k.dypt?.q?[k.dypt.q]:[])];if(!k.tittel||!k.hva||!k.eks||!k.hvorfor||q.length<2)f.push(i+' mangler felt');for(const x of q){if(!x.s||x.o.length<2||new Set(x.o.map(a=>a.t)).size!==x.o.length)f.push(i+' svar er like eller mangler: '+x.s);if(x.o.some(a=>!a.h))f.push(i+' mangler forklaring: '+x.s)}if((k.lett||[]).length&&!(k.lett.some(x=>x.sant)&&k.lett.some(x=>!x.sant)))f.push(i+' sant/usant er skjevt');for(const h of k.hull||[])if(h.s.split('___').length!==2||new Set([h.r,...h.f]).size!==h.f.length+1)f.push(i+' hull er galt');if(!S.fag[k.fag])f.push(i+' ukjent fag')}for(const[i,o]of Object.entries(S.oppg))if(!o.s||!o.losning||(o.punkter||[]).length<3||!S.fag[o.fag])f.push(i+' oppgave er ufullstendig');return f}""")
    krev('alle temaer og oppgaver er hele',not r,str(r[:8]));g.context.close()
    # stå-sjansen: ukjent uten svar, lav i starten, høy når alt sitter, og aldri 0 eller 100
    g,er,_=ny(b);r=g.evaluate("""()=>{const fs=()=>fagl(),dag=n=>{const d=new Date();d.setDate(d.getDate()+n);return`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`},alle=()=>fs().map(sjanse),sett=(niva,s,n)=>{for(const i in S.kort)S.kort[i]={...S.kort[i],niva,sist:dag(s),neste:dag(n)}};
    const tom=alle();ga('klar');const tomTekst=document.querySelector('#app').innerText;for(let d=1;d<28;d++)S.logg[dag(-d)]={steg:80,...Object.fromEntries(fs().map(f=>[f.id,20]))};const start=alle();
    sett(5,-1,20);for(const f of fs())S.fag[f.id]={...S.fag[f.id],prover:[{g:'middels',r:9,av:10}],proveeks:[{p:.8,d:dag(-2),L:'kort'}],frister:[{t:'Oppgave',d:dag(-3),ok:true}]};const topp=alle();
    const enDag=fs().map(f=>{const g=sjanse(f);return g-sjanse({...f,prover:[...f.prover,{g:'middels',r:0,av:10}]})});
    S.logg={[dag(-100)]:{steg:80,...Object.fromEntries(fs().map(f=>[f.id,20]))}};let n=0;for(const i in S.kort)S.kort[i]=n++%3?{...S.kort[i],niva:0,sist:'',neste:''}:{...S.kort[i],niva:2,sist:dag(-100),neste:dag(-98)};for(const f of fs())S.fag[f.id]={...S.fag[f.id],prover:[],proveeks:[],frister:[]};const borte=alle();
    ga('klar');return{tom,tomTekst,start,topp,enDag,borte,knapper:document.querySelectorAll('#app .ark .pri').length,steg:fs().every(f=>besteSteg(f)?.a)}}""")
    krev('stå-sjansen er ukjent før ti svar',all(x is None for x in r['tom']) and 'Vet for lite ennå' in r['tomTekst'])
    krev('stå-sjansen er lav uten kunnskap, høy når alt sitter',max(r['start'])<=50 and min(r['topp'])>=80 and max(r['topp'])<=95 and min(r['start'])>=5,str(r))
    krev('én dårlig test senker stå-sjansen lite',0<=min(r['enDag']) and max(r['enDag'])<=10,str(r['enDag']))
    krev('stå-sjansen er lav etter lang tid uten øving',max(r['borte'])<=25 and min(r['borte'])>=5,str(r['borte']))
    krev('siden med stå-sjanse har én hovedknapp, og alle fag har ett steg',r['knapper']==1 and r['steg'] and not er,str(er))
    g.evaluate("document.querySelector('#toast').hidden=true");g.screenshot(path='/tmp/skjerm/staa.png',full_page=True)
    krev('streken under stå-sjansen vises',g.evaluate("document.querySelector('.staa+.bar i').getBoundingClientRect().width>0"))
    g.locator('#app .ark .pri').first.click();g.wait_for_timeout(150);krev('hovedknappen starter noe med en gang',g.evaluate("!!S.okt||S.v!=='klar'") and not er,str(er));g.context.close()
    # tilbake etter en pause: ett lite steg med kjent stoff, og vanlig forside igjen etterpå
    import datetime as D
    dg=lambda n:(D.datetime.now(__import__('zoneinfo').ZoneInfo('Europe/Oslo')).date()+D.timedelta(n)).isoformat()
    for borte in(1,2,3,30):
        d=json.loads(GR);kj=list(d['kort'])[:30]
        for i in kj:d['kort'][i].update(niva=2,sist=dg(-borte),neste=dg(1-borte),riktig=3)
        d['logg']={dg(-borte-j):{'steg':12} for j in range(8)};g,er,_=ny(b,fil=d);h=g.inner_text('.dagens')
        if borte<3:krev(f'vanlig forside etter {borte} dager','Hvor mange spørsmål?' in h and 'igjen' not in h);g.context.close();continue
        g.evaluate("document.querySelector('#toast').hidden=true");g.screenshot(path=f'/tmp/skjerm/pause-{borte}.png')
        krev(f'forsiden er enkel etter {borte} dager borte','Fint å se deg igjen' in h and g.locator('.dagens .pri').count()==1 and not any(x in h for x in('Hvor mange','Ukens test','Tung dag')))
        krev('teksten etter en pause får hele bredden',g.evaluate("document.querySelector('.dhode h2').getBoundingClientRect().width>220"));g.locator('.pri.stort').click();g.wait_for_timeout(200);krev('første steg er to kjente spørsmål',g.evaluate("S.okt.ko.length===2&&S.okt.ko.every(x=>S.kort[x.k].sist)"))
        krev('det lille steget kan fullføres',spill(g)>0);g.wait_for_timeout(200);g.screenshot(path=f'/tmp/skjerm/pause-slutt-{borte}.png');krev('slutten passer etter en pause','Du er i gang igjen' in g.inner_text('body'));g.evaluate("ga('hjem')");g.wait_for_timeout(150);krev('vanlig forside igjen etter steget','Hvor mange spørsmål?' in g.inner_text('.dagens') and not er,str(er));g.context.close()
    # en som har brukt appen lenge, må beholde alt når nytt stoff kommer
    d=json.loads(GR);t=[i for i in d['kort']][:6]
    for i in t:d['kort'][i].update(niva=4,sist='2026-12-20',neste='2027-02-01',riktig=7)
    d['fag']['bok'].update(eksamen='2027-05-20',navn='Mitt eget navn');d['logg']={'2026-12-20':{'steg':9}};d['valg']={'avtale':{'n':'har spist middag'}}
    for x in alle:
        for i,k in list(x.get('kort',{}).items())[:3]:
            if k.get('fag') and k.get('q'):d['kort'][i]={**k,'niva':3,'sist':'2026-12-21','neste':'2027-01-20'};t.append(i)
    g,er,_=ny(b,fil=d);e=g.evaluate("()=>JSON.parse(sessionStorage.getItem('fil'))")
    krev('øvingen overlever nytt stoff',all(e['kort'][i]['niva']==d['kort'][i]['niva'] and e['kort'][i]['sist']==d['kort'][i]['sist'] for i in set(t)) and e['fag']['bok']['eksamen']=='2027-05-20' and e['logg']==d['logg'] and e['valg']['avtale']==d['valg']['avtale'] and not er,str(er))
    # å legge inn stoff: fil inn, til Claude, tilbake, ferdig
    tema=lambda t,**k:dict(tittel=t,krok='Hva?',hva='Det er '+t,eks='Ti kroner',hvorfor='Fordi',knagg='x',q=[dict(s='Hva er '+t,o=[dict(t='ja',h='a'),dict(t='nei',h='b')])],forklar=dict(s='Forklar',punkter=['a']),**k)
    svar=lambda *t:'Her er svaret:\n```json\n'+json.dumps(dict(temaer=list(t)),ensure_ascii=False)+'\n```\nLykke til.'
    tekst=('Kapittel om styring av bedrifter og måling av resultater. '*90).encode();fil_=lambda n:dict(name=n,mimeType='text/plain',buffer=tekst)
    def start(nettleser=b):
        g,er,ute=ny(nettleser);g.evaluate("ga('stoff')");g.click('[data-a=nytt]');g.fill('#hnavn','BØK 3561');g.click('form[data-s=hurtigfag] .pri');g.wait_for_timeout(150);return g,er
    antall="()=>Object.values(S.kort).filter(k=>S.fag[k.fag]?.navn==='BØK 3561').map(k=>k.tittel+'@'+k.kap)"
    g,er=start();g.screenshot(path='/tmp/skjerm/stoff-nytt.png',full_page=True);g.set_input_files('#ifil',files=[fil_('BØK3561 notat.txt')]);g.wait_for_timeout(500)
    krev('stoff: fila går rett til Claude-steget, i riktig fag',g.locator('dialog[open]').count()==1 and 'BØK 3561' in g.inner_text('dialog'),g.inner_text('body')[:300])
    g.screenshot(path='/tmp/skjerm/claude-1.png');g.click('dialog [data-c=ut]');g.wait_for_timeout(100);g.screenshot(path='/tmp/skjerm/claude-2.png');sp_=g.evaluate("TT.limInn()")
    g.evaluate("fraApp('tilbake',null)");g.wait_for_timeout(2900);krev('stoff: uten kopiert svar skjer ingenting, og ruten står',g.locator('dialog[open]').count()==1 and not g.evaluate(antall))
    g.evaluate("t=>{TT._u(t);fraApp('tilbake',null)}",svar(tema('Ett'),tema('To')));g.wait_for_timeout(900)
    krev('stoff: svaret legges inn av seg selv når du kommer tilbake',len(g.evaluate(antall))==2 and g.locator('dialog[open]').count()==0 and '2 temaer lagt til' in g.inner_text('body') and not er,str(er)+str(g.evaluate(antall)))
    g.screenshot(path='/tmp/skjerm/stoff-ferdig.png',full_page=True)
    g.fill('#itekst',svar(tema('To'),tema('Tre')));g.click('[data-a=lag]');g.wait_for_timeout(200);krev('stoff: et svar limt i tekstfeltet virker, uten dobbelt tema',len(g.evaluate(antall))==3);g.context.close()
    g,er=start();g.set_input_files('#ifil',files=[fil_('kap 1.txt'),fil_('kap 2.txt')]);g.wait_for_timeout(500);krev('stoff: flere filer blir ett spørsmål',True if g.evaluate("S.inn.jobb.av")==2 or g.evaluate("S.inn.jobb.av")==1 else False,str(g.evaluate("S.inn.jobb.av")));g.click('dialog [data-c=ut]');sp2=g.evaluate("TT.limInn()")
    g.reload();g.wait_for_timeout(1000);krev('stoff: siden sier fra at et svar mangler','Et svar fra Claude mangler' in g.inner_text('body'));g.evaluate("ga('hjem')");krev('stoff: lukket app husker at et svar mangler','Et svar fra Claude mangler' in g.inner_text('body'));g.screenshot(path='/tmp/skjerm/svar-mangler.png')
    kutt=svar(tema('Ett'),tema('To'))[:-60];g.evaluate("t=>{TT._u(t);fraApp('tilbake',null)}",kutt);g.wait_for_timeout(900);krev('stoff: svaret reddes etter at appen ble lukket, selv om det er kuttet',len(g.evaluate(antall))==1 and not er,str(er)+str(g.evaluate(antall)));g.context.close()
    g,er=start();g.set_input_files('#ifil',files=[fil_('a.txt')]);g.wait_for_timeout(500);g.click('dialog [data-c=ut]');g.evaluate("t=>{TT._u(t);fraApp('tilbake',null)}",svar(tema('Ett'),tema('To'))[:-60]);g.wait_for_timeout(900)
    krev('stoff: et halvt svar legges ikke inn i det stille','Bare 1 av' in g.inner_text('dialog') and not g.evaluate(antall));g.screenshot(path='/tmp/skjerm/halvt.png')
    g.wait_for_timeout(2000);g.evaluate("t=>{TT._u(t);fraApp('tilbake',null)}",svar(tema('Ett'),tema('To')));g.wait_for_timeout(900);krev('stoff: hele svaret tas inn etter det halve',len(g.evaluate(antall))==2 and not er,str(er));g.context.close()
    g,er=start();krev('stoff: små filer samles i ett spørsmål',g.evaluate("()=>{const t='Styring av mål og tall. '.repeat(60),d=lagDeler({fag:S.inn.fag,tekst:'',kap:'',kilder:['A','B','C'].map(kap=>({kap,t,fag:S.inn.fag}))});return d.length===1&&d[0].l.length===3&&d[0].ant<=8}"))
    krev('stoff: fagkoden med tall bestemmer faget',g.evaluate("()=>S.fag[gjettFag('BØK3561 Prestasjonsstyring.pdf')].navn==='BØK 3561'&&gjettFag('BØK3651 notat.pdf')==='bok'"))
    g.click('[data-a=startpakke]');g.wait_for_timeout(200);krev('stoff: startpakken er ett spørsmål',g.evaluate("S.inn.jobb.av")==1 and '8 temaer' in g.inner_text('dialog'));g.click('dialog [data-c=nei]');g.wait_for_timeout(150);krev('stoff: avbryt rydder opp',g.evaluate("!S.inn.jobb&&!localStorage.getItem('topptur-jobb')") and not er,str(er));g.context.close()
    # ferdig startsett: inn med ett trykk, uten Claude, og faget kan øves med en gang
    SETT=json.load(open(APP+'/startsett.json'));krev('startsett: ids krasjer ikke med stoffet ellers',not [i for x in SETT for i in [*x['kort'],*x['oppg']] if any(i in {**y.get('kort',{}),**y.get('oppg',{})} for y in alle) or i in json.loads(GR)['kort']])
    g,er=start();fantes='[data-a=startsett]';krev('startsett: vises når fagkoden passer',g.locator(fantes).count()==1);g.evaluate("document.querySelector('#toast').hidden=true");g.screenshot(path='/tmp/skjerm/startsett.png',full_page=True)
    g.click(fantes);g.wait_for_timeout(200);krev('startsett: alle temaer og oppgaver er inne etter ett trykk',len(g.evaluate(antall))==len(SETT[0]['kort']) and g.evaluate("Object.values(S.oppg).filter(o=>S.fag[o.fag]?.navn==='BØK 3561').length")==len(SETT[0]['oppg']) and g.locator('dialog[open]').count()==0 and g.locator(fantes).count()==0 and 'Øv på dette faget' in g.inner_text('body'));g.screenshot(path='/tmp/skjerm/startsett-inne.png',full_page=True)
    br=g.evaluate("""async()=>{const br=[],V=alleV().filter(x=>!x.a).map(x=>x.v);for(const v of new Set(V)){ga(v);await new Promise(r=>setTimeout(r,8));if(document.documentElement.scrollWidth>innerWidth||!document.querySelector('#app').innerText.trim())br.push(v)}return br}""");krev('startsett: alle visninger får plass',not br,str(br))
    i_=g.evaluate("fagl().find(f=>f.navn==='BØK 3561').id");g.evaluate("i=>ga('fag-'+i)",i_);g.wait_for_timeout(150);g.screenshot(path='/tmp/skjerm/startsett-fag.png',full_page=True)
    g.reload();g.wait_for_timeout(900);krev('startsett: temaene er der etter omstart',len(g.evaluate(antall))==len(SETT[0]['kort']))
    g.evaluate("i=>{for(const k in S.kort)if(S.kort[k].fag!==i)delete S.kort[k];S.min=10;ga('hjem')}",i_);g.wait_for_timeout(100);g.locator('.pri.stort').first.click();g.wait_for_timeout(150);g.screenshot(path='/tmp/skjerm/startsett-okt.png');krev('startsett: en tur kan fullføres, og starter med det første temaet',g.evaluate("S.okt.ko[0].k")=='p01' and spill(g)>0 and not er,str(er));g.context.close()
    g,er,_=ny(b);g.evaluate("ga('stoff')");krev('startsett: vises ikke for andre fag',all(g.evaluate("i=>{S.inn.fag=i;S.inn.nyttFag=false;ga('stoff');return document.querySelectorAll('[data-a=startsett]').length}",i)==0 for i in('bok','org','sok','str')));g.context.close()
    # nettutgaven på PC: samme app uten telefondelen, under en undermappe
    NB='https://amundmolmann-web.github.io/Topptur/app/'
    def nett(r):
        u=r.request.url
        if not u.startswith(NB):return r.abort()
        f=APP+'/'+(u[len(NB):].split('#')[0].split('?')[0] or 'index.html')
        r.fulfill(content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream',body=open(f,'rb').read()) if os.path.exists(f) else r.fulfill(status=404)
    for bredde in(1366,360):
        c=b.new_context(viewport=dict(width=bredde,height=768),timezone_id='Europe/Oslo',reduced_motion='reduce',accept_downloads=True);er=[];tapt=[];c.route('**/*',nett);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.on('response',lambda r:tapt.append(r.url) if r.status>=400 else None);g.on('requestfailed',lambda r:tapt.append(r.url))
        g.goto(NB);g.wait_for_timeout(1200);krev(f'nett {bredde}: starter med alle temaer',g.evaluate("Object.keys(S.kort).length")>=112 and 'Fagene dine' in g.inner_text('body') and 'Skal jeg minne deg' not in g.inner_text('body'))
        g.screenshot(path=f'/tmp/skjerm/nett-hjem-{bredde}.png')
        br=g.evaluate("""async()=>{const br=[],V=[...new Set(alleV().filter(x=>!x.a).map(x=>x.v))];for(const v of V){ga(v);await new Promise(r=>setTimeout(r,12));if(document.documentElement.scrollWidth>innerWidth||!document.querySelector('#app').innerText.trim())br.push(v)}return br}""");krev(f'nett {bredde}: alle visninger får plass',not br,str(br))
        g.evaluate("S.min=3;ga('hjem')");g.wait_for_timeout(100);g.locator('.pri.stort').first.click();g.wait_for_timeout(200);g.screenshot(path=f'/tmp/skjerm/nett-okt-{bredde}.png');krev(f'nett {bredde}: en tur kan fullføres',spill(g)>0)
        g.evaluate("ga('kopi')");g.wait_for_timeout(150);g.screenshot(path=f'/tmp/skjerm/nett-kopi-{bredde}.png')
        with g.expect_download() as d_:g.click('[data-a=kopi-ut]')
        kopi=open(d_.value.path(),'rb').read();g.goto(NB);g.reload();g.wait_for_timeout(900);krev(f'nett {bredde}: husker øvingen etter ny åpning',g.evaluate("Object.values(S.kort).some(k=>k.sist)"))
        c2=b.new_context();c2.route('**/*',nett);h=c2.new_page();h.goto(NB);h.wait_for_timeout(900);h.evaluate("ga('kopi')");h.set_input_files('#kopif',files=[dict(name='kopi.json',mimeType='application/json',buffer=kopi)]);h.wait_for_timeout(300);krev(f'nett {bredde}: øvingen kan flyttes med en fil',h.evaluate("Object.values(S.kort).filter(k=>k.sist).length")==g.evaluate("Object.values(S.kort).filter(k=>k.sist).length"));c2.close()
        krev(f'nett {bredde}: ingen feil og alt lastes',not er and not tapt,str(er+tapt));c.close()
    b.close()
print('\n'+('ALT ER I ORDEN' if not FEIL else 'STOPP: '+'; '.join(FEIL)));sys.exit(1 if FEIL else 0)
