/* ---------- telefonappen ---------- */
const APK=window.TT;
function apk(){const F=[],B={};let tid=0,vent=null;
  window.fraApp=(n,v)=>{if(n==='snakket'){B[v]?.();delete B[v]}
    else if(n==='tale'){document.querySelectorAll('[data-pa]').forEach(b=>{delete b.dataset.pa;b.textContent=b.dataset.a==='snakk'?'Si det høyt i stedet':'Si det høyt'});v?F.forEach(f=>f({text:v})):toast('Jeg hørte ingenting. Prøv igjen, eller skriv.')}
    else if(n==='kopi'){if(v==='ok'){lagre('valg','kopi',{d:iso()});toast('Kopien er lagret.');if(S.v==='kopi')tegn()}else if(v)toast('Kopien ble ikke lagret. Prøv et annet sted.')}
    else if(n==='utgave'){S.nyapk=v==='nyapk';if(v==='feil')toast('Fikk ikke sjekket. Er du på nett?');else if(v==='ingen')toast('Du har den nyeste versjonen.');if(!S.okt&&!document.querySelector('dialog[open]')&&!app.contains(document.activeElement)&&(S.v==='hjem'||S.v==='utgave'))tegn()}
    else if(n==='tilbake'){if(!S.okt&&S.v==='hjem'&&!document.querySelector('dialog[open]')&&APK.nyKlar?.())APK.bytt()}
    else if(n==='lov'){if(v==='nei')toast('Telefonen stopper varsler fra Topptur. Slå dem på i innstillingene for appen.');tegn()}};
  tts={speak:(t,o)=>new Promise(y=>{const i='s'+ ++tid;B[i]=y;APK.snakk(i,t,o?.rate||1)}),stop:()=>{APK.tie();for(const i in B){B[i]();delete B[i]}}};
  dik={onFinal:f=>F.push(f),start:async()=>{if(!APK.lytt())throw Error('tale')},stop(){}};
  dik.onFinal(({text})=>{const e=$('#forklar');if(e){e.value=(e.value+' '+text).trim();if(S.okt)S.okt.tekst=e.value}else if($('#mut'))mutInn(text);else{const g=$('#fkt');if(g){g.value=(g.value+' '+text).trim();S.fk.t=g.value}}});
  /* Claude kan ikke svare inne i appen. Spørsmålet går via Claude-appen, og svaret limes inn. */
  const spor=(p,o={},json)=>new Promise((y,n)=>{if(vent)return n({code:'opptatt'});
    const sp=p+(json?'\n\nSkriv JSON-svaret rett i chatten, i én kodeblokk. Ikke lag en fil eller et artefakt, og ikke skriv noe annet.':''),fokus=document.activeElement,d=document.createElement('dialog');d.className='cl';d.setAttribute('aria-labelledby','clh');
    d.innerHTML=`<h2 id="clh" tabindex="-1">Hent svar fra Claude</h2><ol><li><b>Åpne Claude.</b> Spørsmålet følger med. Trykk send.</li><li><b>Kopier svaret</b> når det er ferdig.${json?' Bruk kopier-knappen på den grå boksen.':''}</li><li><b>Kom tilbake hit</b>, og lim inn.</li></ol><button class="pri" data-c="ut">1. Åpne Claude</button><button class="sek" data-c="inn">2. Lim inn svaret</button><p class="hint" role="status" hidden></p><button class="lenke" data-c="nei">Avbryt</button>`;
    document.body.append(d);const si=t=>{const e=d.querySelector('[role=status]');e.textContent=t;e.hidden=false},slutt=f=>{vent=null;d.close();d.remove();fokus?.isConnected&&fokus.focus?.();f()};vent=d;d.showModal();d.querySelector('h2').focus();
    d.addEventListener('cancel',e=>{e.preventDefault();slutt(()=>n({code:'avbrutt'}))});o.signal?.addEventListener('abort',()=>d.open&&slutt(()=>n({code:'avbrutt'})));
    d.addEventListener('click',e=>{const c=e.target.closest('[data-c]')?.dataset.c;if(c==='ut'){APK.claude(sp);d.querySelector('[data-c=ut]').className='sek';d.querySelector('[data-c=inn]').className='pri'}
      else if(c==='nei')slutt(()=>n({code:'avbrutt'}));
      else if(c==='inn'){const t=APK.limInn().trim();if(!t||t===sp.trim())return si('Du har ikke kopiert svaret ennå. Gå til Claude, og trykk på kopier under svaret.');
        if(!json)return slutt(()=>{o.onText?.({text:t});y({text:t})});
        const r=finnJson(t);r?slutt(()=>y(r)):si('Dette ser ikke ut som hele svaret. Trykk på kopier-knappen på den grå boksen i Claude, og prøv igjen.')}})});
  const st=()=>{const t=document.documentElement.dataset.theme;APK.stang?.(t?t==='dark':matchMedia('(prefers-color-scheme:dark)').matches)};st();new MutationObserver(st).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
  ai=(p,o)=>spor(p,o);ai.json=(p,o)=>spor(p,o,true);bilder=false;if(S.klar&&!S.okt)tegn()}
function finnJson(t){const a=t.search(/[{[]/),b=Math.max(t.lastIndexOf('}'),t.lastIndexOf(']'));if(a<0||b<a)return null;const s=t.slice(a,b+1);for(const x of[s,s.replace(/[\n\r\t]+/g,' ').replace(/,\s*([}\]])/g,'$1')])try{const r=JSON.parse(x);if(r&&typeof r==='object')return r}catch{}return null}
const altInn=()=>({fag:S.fag,kort:S.kort,logg:S.logg,tanker:S.tanker,valg:S.valg,oppg:S.oppg});
function lagreTlf(){if(!APK.lagre(JSON.stringify(altInn())))toast('Noe ble ikke lagret. Sjekk om telefonen er full.')}
async function lastTlf(){let d=null;try{d=JSON.parse(APK.les()||'null')}catch{}const ny=!d;if(ny)d=await(await fetch('start.json')).json();for(const c of COL)if(d[c])S[c]=d[c];if(ny)lagreTlf()}
/* Kopifil: alt i fila tas inn, men et tema du har øvd på senere her, beholdes. */
async function lesKopi(f){let d;try{d=finnJson(await f.text())}catch{}if(!d||!COL.some(c=>d[c]&&typeof d[c]==='object'&&!Array.isArray(d[c])))return toast('Dette er ikke en fil fra Topptur.');
  const for0=JSON.stringify(altInn());let n=0;for(const c of COL)for(const[i,o]of Object.entries(d[c]||{})){if(!o||typeof o!=='object')continue;if(c==='kort'&&(!o.tittel||String(S.kort[i]?.sist||'')>String(o.sist||'')))continue;if(c==='kort'&&!S.kort[i])n++;S[c][i]=o}
  lagreTlf();ga('hjem');toast(n?`${n} ${n===1?"nytt tema":"nye temaer"} er lagt inn.`:'Fila er lest inn.',()=>{Object.assign(S,JSON.parse(for0));lagreTlf();tegn()})}
const vs=()=>{const[p,t,m,l]=APK.varsel().split('|').map(Number);return{p:!!p,k:String(t).padStart(2,'0')+':'+String(m).padStart(2,'0'),l:!!l}};
const settV=(p,k)=>{const[t,m]=(k||'17:00').split(':').map(Number);APK.settVarsel(p,t,m);lagre('valg','varselspurt',{d:iso()})};
SIDE.minn=()=>{const v=vs();side(null,'Daglig påminnelse',`<p>Telefonen sier fra én gang om dagen. Varselet kan komme noen minutter sent.</p><div class="seg" role="group" aria-label="Påminnelse"><button data-a="minn" data-v="0" aria-pressed="${!v.p}">Av</button><button data-a="minn" data-v="1" aria-pressed="${v.p}">På</button></div>${v.p?`<div><label for="minnk">Når på dagen?</label><input id="minnk" type="time" value="${v.k}"></div>${v.l?'':'<p class="hint">Telefonen stopper varsler fra Topptur. Åpne innstillingene for appen og slå på varsler.</p>'}<div><button class="sek" data-a="minn-prov">Vis et varsel nå</button></div>`:''}`)};
SIDE.kopi=()=>side(null,'Kopi og flytting',`<p>Alt du gjør, lagres på denne telefonen. Lagre en kopi av og til, for eksempel i Google Disk. Da kan du hente alt tilbake på en ny telefon.</p><p class="mut">${S.valg.kopi?'Sist lagret: '+dato(S.valg.kopi.d):'Ingen kopi er lagret ennå.'}</p><div><button class="pri" data-a="kopi-ut">Lagre en kopi</button></div><h2>Hent en fil</h2><p>Velg en kopi, eller en fagfil du har fått fra Claude. Nytt stoff legges til det du har.</p><div class="slipp"><label class="filk" for="kopif">Velg fil</label><input id="kopif" class="skjult" type="file"></div>`);
Object.assign(A,{minn:d=>{settV(d.v==='1',vs().k);tegn()},'minn-prov':()=>APK.provVarsel(),'minn-ja':()=>{settV(true,'17:00');toast('Jeg sier fra hver dag klokka 17.');tegn()},'minn-nei':()=>{lagre('valg','varselspurt',{d:iso()});tegn()},'kopi-ut':()=>APK.lagKopi('Topptur-kopi-'+iso()+'.json',JSON.stringify(altInn()))});
document.addEventListener('change',e=>{if(e.target.id==='minnk'&&e.target.value){settV(true,e.target.value);toast('Påminnelsen kommer klokka '+e.target.value+'.')}if(e.target.id==='kopif'&&e.target.files[0])lesKopi(e.target.files[0])});
const minnH=()=>S.valg.varselspurt||vs().p?'':`<section class="band" style="padding-top:0"><div class="hint" style="white-space:normal"><b>Skal jeg minne deg på det?</b><span>Et varsel klokka 17 hver dag: «Tre spørsmål i Topptur». Du kan endre det senere.</span><div class="rad"><button class="sek" data-a="minn-ja">Ja, hver dag</button><button class="lenke" data-a="minn-nei">Nei takk</button></div></div></section>`;

/* Nytt fagstoff følger med oppgraderinger. Det du har øvd på, røres ikke. */
const FREMG=['niva','sist','neste','riktig'];
async function nyttStoff(){try{const p=await(await fetch('stoff.json')).json(),fra=+S.valg.stoffnr?.n||0,l=(p.pakker||[]).filter(x=>x.nr>fra).sort((a,b)=>a.nr-b.nr);if(!l.length)return 0;let n=0;
  for(const x of l)for(const[f,m]of Object.entries(x.kap||{}))if(S.fag[f]&&!(+S.fag[f].kapTot>0))S.fag[f]={...S.fag[f],kapTot:m};
  for(const x of l)for(const c of['fag','kort','oppg'])for(const[i,o]of Object.entries(x[c]||{})){const g=S[c][i];if(!g&&(c==='fag'||!S.fag[o.fag]))continue;if(!g&&c==='kort')n++;S[c][i]=g?{...g,...Object.fromEntries(Object.entries(o).filter(([k])=>!FREMG.includes(k)))}:o}
  S.valg.stoffnr={n:l.at(-1).nr};lagreTlf();return n}catch{return 0}}
const GH='https://github.com/amundmolmann-web/Topptur/raw/main/Topptur.apk';
SIDE.utgave=()=>side(null,'Oppgraderinger',`<p>Topptur ser etter nye versjoner når du åpner appen og er på nett. Øvingen din blir liggende på telefonen.</p><p class="mut">Du har versjon ${APK.utgave?.()??1}.</p>${S.nyapk?`<p class="hint">Denne gangen må du installere appen på nytt, oppå den du har.</p><div><a class="pri" style="display:inline-block;text-decoration:none" href="${GH}">Last ned ny app</a></div>`:APK.nyKlar?.()?'<div><button class="pri" data-a="utg-bytt">Bytt til ny versjon</button></div>':'<div><button class="sek" data-a="utg-sjekk">Sjekk nå</button></div>'}${NYTT.length?`<h2>Hva er nytt</h2>${NYTT.slice(0,8).map(x=>`<div class="st" style="gap:4px"><b>Versjon ${+x.v}, ${dato(x.d)}</b><ul style="margin:0;padding-left:20px">${x.t.map(t=>`<li>${esc(t)}</li>`).join('')}</ul></div>`).join('')}`:''}`);
let NYTT=[];if(APK)fetch('nytt.json').then(r=>r.json()).then(l=>{NYTT=Array.isArray(l)?l:[];if(S.klar&&!S.okt&&S.v==='utgave')tegn()}).catch(()=>{});
Object.assign(A,{'utg-bytt':()=>APK.bytt(),'utg-sjekk':()=>{toast('Ser etter ny versjon …');APK.sjekkNa()}});
const utgH=()=>S.nyapk||APK?.nyKlar?.()?`<section class="band" style="padding-top:0"><div class="hint" style="white-space:normal"><b>En ny versjon av Topptur er klar</b><span>${S.nyapk?'Denne må du installere selv.':'Det tar et par sekunder. Øvingen din blir med.'}</span><div><button class="sek" data-a="${S.nyapk?'ga':'utg-bytt'}" data-v="utgave">${S.nyapk?'Vis meg':'Bytt nå'}</button></div></div></section>`:'';
