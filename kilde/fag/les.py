import re,json,sys
def svar(t):
    s,*o=[x.strip() for x in t.split('||')]
    ut=[]
    for x in o:
        a,h=x.split(' ~ ',1) if ' ~ ' in x else (x,'')
        ut.append({'t':a.strip(),'h':h.strip()})
    assert len(ut)==3 and all(a['h'] for a in ut),t[:80]
    assert len({a['t'] for a in ut})==3
    return {'s':s,'o':ut}
def les(fag):
    K={}
    for i,b in enumerate(re.split(r'\n(?=# )',open(f'/home/claude/stoff/{fag}.txt').read().strip())):
        L=b.split('\n');id_,kap,tit=L[0][2:].split('|');k=dict(tittel=tit,fag=fag,kap=kap,niva=0,nr=100+i,q=[],lett=[],hull=[],alder={})
        d={}
        for l in L[1:]:
            if not l.strip():continue
            t,v=l.split(': ',1);v=v.strip()
            if t in('M','K','H','E','V','N'):k[dict(M='m',K='krok',H='hva',E='eks',V='hvorfor',N='knagg')[t]]=v
            elif t=='5':k['alder']['a5']=v
            elif t=='1':k['alder']['a10']=v
            elif t in('L+','L-'):
                s,h=v.split(' :: ');k['lett'].append(dict(s=s,sant=t=='L+',h=h))
            elif t=='U':
                s,r,a,c=v.split('|');assert s.count('___')==1,s;assert len({r,a,c})==3;k['hull'].append(dict(s=s,r=r,f=[a,c]))
            elif t=='J':k['kjede']=[x.strip() for x in v.split(' > ')]
            elif t=='Q':k['q'].append(svar(v))
            elif t=='F':
                s,p=v.split(' || ');k['forklar']=dict(s=s,punkter=[x.strip() for x in p.split(' | ')])
            elif t=='O':d['ord']=v
            elif t=='D':d['modell']=v
            elif t=='T':d['tegn']=[x.strip() for x in v.split(' | ')]
            elif t=='G':d['grense']=v
            elif t=='X':d['eksamen']=v
            elif t=='S':d['q']=svar(v)
            else:raise Exception(l)
        k['dypt']=d
        for f in 'm krok hva eks hvorfor knagg forklar kjede'.split():assert k.get(f),(id_,f)
        assert len(d)==6 and len(d['tegn'])>=2,(id_,d.keys());assert len(k['q'])==3 and len(k['lett'])==2 and len(k['hull'])==2 and len(k['alder'])==2 and 3<=len(k['kjede'])<=5,id_
        K[id_]=k
    return K
A={}
for f in 'bok org sok str'.split():A.update(les(f))
if __name__=='__main__':
    print(len(A));l=n=0;lang=[]
    for i,k in A.items():
        for q in k['q']+[k['dypt']['q']]:
            L=[len(o['t']) for o in q['o']];n+=1
            if L[0]==max(L) and L[0]>1.25*sorted(L)[-2]:l+=1;lang.append((i,L,q['o'][0]['t']))
    print('riktig klart lengst',l,'av',n)
    for x in lang:print(x)
    print('m>8 ord',[ (i,k['m']) for i,k in A.items() if len(k['m'].split())>8]);print('tittel lang',[k['tittel'] for k in A.values() if len(k['tittel'])>38])
