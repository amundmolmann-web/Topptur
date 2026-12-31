/* ---------- nettutgaven, for PC ----------
   Svarer på det samme som telefonappen, men lagrer i nettleseren. */
function nettTT(){const L='topptur-nett';return{nett:true,
  les(){try{return localStorage.getItem(L)}catch{return null}},lagre(t){try{localStorage.setItem(L,t);return true}catch{return false}},
  snakk(i,t,f){const S=window.speechSynthesis,ut=()=>window.fraApp?.('snakket',i);if(!S)return ut();S.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='nb-NO';u.rate=f;const v=S.getVoices().find(x=>/^(nb|no|nn)/i.test(x.lang));if(v)u.voice=v;u.onend=u.onerror=ut;S.speak(u)},tie(){window.speechSynthesis?.cancel()},
  lytt:()=>false,kopier(t){navigator.clipboard?.writeText(t).catch(()=>{})},limInn:async()=>{try{return await navigator.clipboard.readText()}catch{return''}},
  claude(t){this.kopier(t);window.open('https://claude.ai/new','_blank','noopener')},
  lagKopi(n,t){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'application/json'}));a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9e3);window.fraApp?.('kopi','ok')},
  varsel:()=>'0|17|0|0',settVarsel(){},provVarsel(){},utgave:()=>VER_NETT,nyKlar:()=>false,sjekkNa(){location.reload()},bytt(){location.reload()},stang(){},oppe(){}}}
