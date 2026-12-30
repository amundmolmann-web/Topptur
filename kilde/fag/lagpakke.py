import json
from les import A
kr=lambda x:f'{round(x):,}'.replace(',',' ').replace('-','−')+' kr'
q=1/1.1;af=sum(q**i for i in range(1,5));ks=180000*.78+100000*.22;nnv=-450000+ks*af+50000*q**4
assert ks==162400
nnv12=-450000+ks*sum(1/1.12**i for i in range(1,5))+50000/1.12**4
O={
'e-b1':dict(fag='bok',nr=11,min=40,tittel='Ovnen: skatt og arbeidskapital',s='''Et bakeri vurderer en ovn til 400 000 kr. Den varer i 4 år, og er da verdt 0 kr. Den gir 180 000 kr mer i innbetalinger enn i utbetalinger hvert år, før skatt. Bakeriet trenger også 50 000 kr i ekstra varelager fra start. Lageret selges til samme verdi etter år 4.

Ovnen avskrives likt over 4 år. Skatten er 22 %, og avkastningskravet er 10 % etter skatt.

a) Hva er avskrivningen per år?
b) Hva er kontantstrømmen etter skatt per år, uten lageret?
c) Regn ut netto nåverdi.
d) Hvorfor er lageret med, når pengene kommer tilbake?''',punkter=['Avskrivningen er 100 000 kr','Kontantstrømmen etter skatt er 162 400 kr','År 0 er −450 000 kr, og lageret kommer tilbake i år 4',f'Netto nåverdi er omtrent {kr(round(nnv,-2))}','Lageret binder penger, og penger senere er mindre verdt'],
 losning=f'''a) 400 000 / 4 = 100 000 kr.
b) Overskudd før skatt: 180 000 − 100 000 = 80 000 kr. Skatt: 0,22 × 80 000 = 17 600 kr. Kontantstrøm: 180 000 − 17 600 = 162 400 kr.
c) År 0: −400 000 − 50 000 = −450 000 kr. År 1 til 4: 162 400 kr hvert år. Annuitetsfaktor for 4 år og 10 %: {str(round(af,4)).replace('.',',')}. Nåverdi: 162 400 × {str(round(af,4)).replace('.',',')} ≈ {kr(162400*af)}. Lageret: 50 000 / 1,10⁴ ≈ {kr(50000*q**4)}. NNV ≈ {kr(nnv)}. Den er over null, så ovnen er lønnsom.
d) Du får igjen kronene, men først etter 4 år. Nåverdien av å binde dem er 50 000 − {kr(50000*q**4)} ≈ {kr(50000-50000*q**4)} i kostnad.'''),
'e-b2':dict(fag='bok',nr=12,min=35,tittel='Pengene som sitter fast',s='''En sykkelbutikk selger for 14 600 000 kr i året, alt på kreditt. Varene koster 9 125 000 kr i året. Varene ligger 50 dager på lager. Kundene betaler etter 40 dager. Butikken betaler leverandørene etter 30 dager. Bruk 365 dager.

a) Hvor mange dager er pengene bundet?
b) Hvor mye penger er bundet i lager og hos kundene, og hvor mye skylder butikken leverandørene?
c) Kundene får nå 30 dager i stedet for 40. Hvor mye penger frigjøres?
d) Nevn én fare ved å kutte kredittiden.''',punkter=['Syklusen er 60 dager','Lageret er 1 250 000 kr','Kundene skylder 1 600 000 kr','Leverandørgjelda er 750 000 kr','400 000 kr frigjøres','Faren er at kunder velger en konkurrent'],
 losning='''a) 50 + 40 − 30 = 60 dager.
b) Varekostnad per dag: 9 125 000 / 365 = 25 000 kr. Lager: 25 000 × 50 = 1 250 000 kr. Leverandører: 25 000 × 30 = 750 000 kr. Salg per dag: 14 600 000 / 365 = 40 000 kr. Kunder: 40 000 × 40 = 1 600 000 kr. Netto bundet: 1 250 000 + 1 600 000 − 750 000 = 2 100 000 kr.
c) 40 000 × 10 = 400 000 kr.
d) Noen kunder kan gå til butikker som gir lengre tid. Taper butikken nok salg, er gevinsten borte.'''),
'e-b3':dict(fag='bok',nr=13,min=35,tittel='Skal vi teste først?',s='''Et firma kan lansere en ny app. Lykkes den, er nåverdien 6 mill. kr. Mislykkes den, taper firmaet 4 mill. kr. Sjansen for suksess er 40 %. Firmaet kan også la være.

a) Tegn et beslutningstre med ord eller strek. Hva er forventet verdi av å lansere nå?
b) Firmaet kan først kjøpe en test som alltid har rett. Hva er forventet verdi med testen, før prisen på den?
c) Hvor mye er testen verdt?
d) Forventet verdi med test er positiv. Kan en liten eier likevel si nei? Forklar.''',punkter=['Lansere nå gir 0,4 × 6 − 0,6 × 4 = 0 mill.','Med test lanserer firmaet bare ved suksess','Forventet verdi med test er 2,4 mill.','Testen er verdt inntil 2,4 mill.','En eier med alt i én bedrift bærer hele risikoen'],
 losning='''a) Valg: lanser eller la være. Lanser: 40 % gir +6, 60 % gir −4. Forventet verdi: 0,4 × 6 − 0,6 × 4 = 2,4 − 2,4 = 0. Det er likt med å la være.
b) Viser testen suksess (40 %), lanserer firmaet og får 6. Viser den fiasko (60 %), lar firmaet være og får 0. Forventet verdi: 0,4 × 6 = 2,4 mill.
c) 2,4 − 0 = 2,4 mill. Det er det meste firmaet bør betale.
d) Ja. Uten test kan eieren tape 4 mill. Også med test har den en pris som er tapt hvis svaret er dårlig. Har eieren nesten hele formuen her, er ikke risikoen spredt, og eieren kan kreve mer.'''),
'e-b4':dict(fag='bok',nr=14,min=35,tittel='Fra regresjon til pris',s='''En kiosk har prøvd ulike priser på is. Regresjon i Excel gir Q = 200 − 4P per dag. Hver is koster 10 kr å lage. Faste kostnader er 1 000 kr per dag.

a) Skriv prisen som funksjon av mengden.
b) Finn mengden og prisen som gir størst overskudd. Hva er overskuddet?
c) Fryseren rommer bare 60 is per dag. Hva blir pris og overskudd nå?
d) Hva er én ekstra plass i fryseren verdt?
e) Hvorfor bør du ikke stole på modellen ved en pris på 200 kr?''',punkter=['P = 50 − 0,25Q','Q = 80 og P = 30','Overskuddet er 600 kr','Med 60 is er prisen 35 kr og overskuddet 500 kr','En ekstra plass er verdt omtrent 10 kr','200 kr ligger langt utenfor det som er prøvd'],
 losning='''a) 4P = 200 − Q, så P = 50 − 0,25Q.
b) Grenseinntekt: 50 − 0,5Q. Sett lik 10: Q = 80. P = 50 − 20 = 30 kr. Overskudd: (30 − 10) × 80 − 1 000 = 600 kr.
c) Selg 60. P = 50 − 15 = 35 kr. Overskudd: (35 − 10) × 60 − 1 000 = 500 kr.
d) Grenseinntekten ved 60 er 50 − 30 = 20 kr. Minus 10 kr i kostnad gir omtrent 10 kr.
e) Linja bygger på prisene som er prøvd. Ved 200 kr sier den −600 is, og det gir ingen mening.'''),
'e-o1':dict(fag='org',nr=11,min=40,tittel='Systemet ingen ville bruke',s='''En kommune bytter til et nytt datasystem. Ledelsen sender én lang e-post på en fredag. Der står det at systemet starter på mandag. Flere ansatte er redde for jobben, og ryktene går. Etter to måneder bruker halvparten fortsatt det gamle systemet. En leder sier: «De er bare vanskelige.»

a) Finn tre kommunikasjonsproblemer i saken, og bruk et fagbegrep til hvert.
b) Forklar motstanden uten å bruke ordet «vanskelig».
c) Foreslå hva ledelsen burde gjort, og hva den bør gjøre nå.
d) Nevn én svakhet ved modellen du brukte i c.''',punkter=['Minst tre problemer med riktig begrep, som kanalvalg, støy eller mangel på tilbakemelding','Motstand forklart med usikkerhet eller frykt for tap','Rykter forklart med at folk fyller tomrom med egen mening','Tiltak som gjør folk delaktige og forklarer hvorfor','Konkret tiltak for situasjonen nå','En svakhet ved modellen'],
 losning='''a) Kanalvalg: e-post er en mager kanal for en sak som er uklar og følsom. Støy: for mye tekst på en fredag. Manglende tilbakemelding: ingen kunne spørre, så ledelsen visste ikke hva folk hadde forstått.
b) Folk er usikre på jobben og på om de mestrer systemet. Ingen har forklart hvorfor det trengs. Da lager folk egne forklaringer, og det blir til rykter. Motstanden er informasjon om dette.
c) Burde: forklart hvorfor, sagt hva det betyr for hver gruppe, og latt ansatte teste først (Kotter: visjon, kommunikasjon, fjerne hindre). Nå: møte avdelingene, spørre hva som stopper dem, svare ærlig om jobbene, gi opplæring og vise fram noen som har lykkes.
d) Kotters steg gjør endring ryddigere enn den er, og styrer mest ovenfra. Gode løsninger kan komme nedenfra.'''),
'e-o2':dict(fag='org',nr=12,min=35,tittel='Alle nikket på møtet',s='''En ledergruppe på seks har jobbet sammen i ti år. Sjefen åpner møtet med: «Jeg synes vi skal kjøpe konkurrenten.» Alle nikker. Etterpå sier to av dem på gangen at de er bekymret for prisen. Ingen sa det på møtet.

a) Hva heter fenomenet, og hvilke tegn ser du?
b) Hvordan påvirker sjefens åpning gruppa? Bruk maktkilder.
c) Forklar sammenhengen med psykologisk trygghet.
d) Gi tre konkrete tiltak til neste møte.''',punkter=['Gruppetenkning','Tegn fra saken: rask enighet, tvil som bare blir sagt på gangen','Legitim makt eller belønning og tvang gjør det risikabelt å si imot','Psykologisk trygghet er at folk tør å si fra uten å bli straffet','Tre konkrete tiltak, for eksempel at sjefen snakker sist'],
 losning='''a) Gruppetenkning. Tegn: gruppa er tett, alle er raskt enige, og tvilen kommer først på gangen. Det ser ut som enighet, men er det ikke.
b) Sjefen har legitim makt og kan påvirke lønn og karriere. Når hun sier sin mening først, koster det mer å være uenig.
c) Psykologisk trygghet er at folk kan ta opp tvil uten å bli straffet eller ledd av. Den mangler her, og derfor går viktig informasjon tapt.
d) Sjefen sier sin mening sist. Alle skriver ned én fare hver før diskusjonen. Én får i oppgave å argumentere imot. Dere kan også hente inn noen utenfra.'''),
'e-s1':dict(fag='sok',nr=11,min=45,tittel='Solow med tall',s='''Et land har produksjonsfunksjonen y = √k, der y er produksjon og k er kapital per arbeider. Spareraten er 24 %. Folkeveksten er 2 % og slitasjen 6 %. Det er ingen teknisk framgang.

a) Finn k, y og forbruk per arbeider i steady state.
b) Landet har k = 4 i dag. Vokser det? Vis med tall.
c) Hvilken sparerate gir størst forbruk på lang sikt? Hva blir forbruket da?
d) Vil landet vokse for alltid hvis det sparer mer? Forklar.''',punkter=['k = 9 og y = 3','Forbruket er 2,28','Ved k = 4 er investeringen 0,48 og det som trengs 0,32, så k øker','Gylden sparerate er 50 %','Forbruket blir da 3,125','Mer sparing gir høyere nivå, ikke varig vekst'],
 losning='''a) 0,24·√k = 0,08·k gir √k = 3. Da er k = 9 og y = 3. Forbruk: 0,76 × 3 = 2,28.
b) Investering: 0,24 × 2 = 0,48. Nødvendig: 0,08 × 4 = 0,32. Investeringen er størst, så k øker med omtrent 0,16.
c) Med y = k^0,5 er den gylne spareraten 0,5. Da er √k = 0,5 / 0,08 = 6,25 og y = 6,25. Forbruk: 0,5 × 6,25 = 3,125.
d) Nei. Avtagende utbytte gjør at hver ny maskin gir mindre, mens slitasjen øker like mye. Landet når et høyere nivå, men veksten stopper. Varig vekst per arbeider krever teknologi.'''),
'e-s2':dict(fag='sok',nr=12,min=40,tittel='Olje, fond og de som kommer etter',s='''Et land finner olje. Regjeringen spør deg om råd.

a) Forklar Hotellings regel. Hva skjer med hvor fort oljen hentes opp hvis renta øker?
b) Forklar Hartwicks regel. Når er bruken av olje bærekraftig etter den?
c) Forklar forskjellen på svak og sterk bærekraft.
d) Gi to grunner til at olje kan gi lavere vekst, og ett tiltak mot det.
e) Drøft kort om oljefondet er nok til å si at landet er bærekraftig.''',punkter=['Fortjenesten per enhet skal stige med renta','Høyere rente gir raskere uttak','Hartwick: invester ressursinntekten i annen kapital','Svak: natur kan erstattes. Sterk: noe kan ikke erstattes','To grunner, som hollandsk syke og dårlig styring, og et tiltak','Drøfting med minst én innvending, som klimaskader eller tapt natur'],
 losning='''a) Fortjenesten per fat må vokse med renta for at det skal være like bra å vente som å selge. Høyere rente gjør penger i banken bedre enn olje i bakken, så oljen hentes opp raskere.
b) Inntekten fra oljen må investeres i annen kapital, som fond, veier eller skole. Da faller ikke landets samlede kapital.
c) Svak: det holder at samlet kapital ikke faller. Sterk: noe natur kan ikke erstattes av penger og må tas vare på for seg.
d) Hollandsk syke: lønn og valuta stiger, og annen eksport svekkes. Dårlig styring: folk slåss om pengene i stedet for å skape verdi. Tiltak: et fond i utlandet med klar regel for bruk.
e) Etter svak bærekraft er fondet et godt tegn, for formuen flyttes fra bakken til fondet. Men fondet kan ikke bringe tilbake arter eller et stabilt klima, og utslippene rammer andre land og framtidige generasjoner. Fondet er derfor nødvendig, men ikke nok.'''),
'e-s3':dict(fag='sok',nr=13,min=40,tittel='Gjeld, rente og kutt i utslipp',s='''Del 1. Et land har gjeld på 90 % av BNP. Renta er 4 % og BNP vokser 3 %, begge nominelt.
a) Hva må primærbalansen være for at gjeldsgraden skal være lik?
b) Renta stiger til 6 %. Hva er svaret nå? Hvorfor er det farlig?

Del 2. Fabrikk A kan kutte utslipp for 300 kr per tonn, og fabrikk B for 900 kr. Hver kan kutte opptil 100 tonn. Staten vil ha 100 tonn kutt.
c) Hva koster det hvis hver må kutte 50 tonn?
d) Hva koster det med en avgift på 500 kr per tonn? Hvem kutter?
e) Forklar hvorfor avgiften er billigst, og nevn én ulempe.''',punkter=['Overskudd på omtrent 0,9 % av BNP','Ved 6 % rente trengs omtrent 2,7 %','Høyere rente gir større overskudd eller raskt økende gjeld','Likt kutt koster 60 000 kr','Med avgift kutter A alt, og det koster 30 000 kr','Avgiften gjør at kuttene skjer der de er billigst, og en ulempe er nevnt'],
 losning='''a) (4 % − 3 %) × 90 % = 0,9 % av BNP i overskudd før renter.
b) (6 % − 3 %) × 90 % = 2,7 %. Staten må kutte eller øke skatten midt i en vanskelig tid. Gjør den ikke det, vokser gjelda, og renta kan stige enda mer.
c) 50 × 300 + 50 × 900 = 15 000 + 45 000 = 60 000 kr.
d) A kutter alle 100 tonn, for 300 er under 500. B betaler avgift, for 900 er over 500. Kuttet koster 100 × 300 = 30 000 kr. Avgiften er en overføring til staten, ikke en kostnad for samfunnet.
e) Alle møter samme pris, så de billigste kuttene blir gjort først. Ulempe: staten vet ikke sikkert hvor mye som blir kuttet, avgiften kan ramme skjevt, eller bedrifter kan flytte.'''),
'e-t1':dict(fag='str',nr=11,min=45,tittel='Verktøy til leie',s='''A Norwegian tool retailer sells drills. The average drill is used for a few minutes per year. The CEO asks: “Should we rent out tools instead of only selling them?”

Data: 10 000 customers per month in the stores. You estimate that 4 % will rent, at 200 kr per rental. The rental programme costs 60 000 kr per month. Lost profit from fewer drill sales is estimated at 10 000 kr per month.

Svar på norsk eller engelsk.
a) Skriv ett klart problem som spørsmål.
b) Regn ut hva utleie gir per måned. Hvor stor andel må leie for å gå i null?
c) Vurder om dette kan være en varig fordel (VRIO).
d) Hvilke bærekraftseffekter ville du undersøkt?
e) Gi en anbefaling med to grunner og én risiko.''',punkter=['Et avgrenset spørsmål','Inntekten er 80 000 kr per måned','Gevinsten er 10 000 kr per måned','Nullpunktet er 3,5 % av kundene','VRIO med konklusjon om varighet','Effekter begge veier, for eksempel færre verktøy og mer transport','Anbefaling først, med to grunner og en risiko'],
 losning='''a) Hvordan kan kjeden tjene på utleie av verktøy i butikkene de neste to årene, uten å tape mer på salget?
b) 10 000 × 0,04 × 200 = 80 000 kr. Minus 60 000 og 10 000 = 10 000 kr i måneden. Null: 70 000 / 200 = 350 leier = 3,5 % av kundene. Marginen er liten, så anslaget på 4 % må testes.
c) Verdifullt: ja. Sjeldent: kanskje nå. Vanskelig å kopiere: selve utleien er lett å kopiere, men butikknett og service kan ta tid. Konklusjon: trolig et kortvarig forsprang hvis det ikke bygges ut.
d) Færre borer blir laget, og det sparer materialer. Men folk kan kjøre ekstra turer. Sammenlign hele livsløpet før dere kaller det grønt.
e) Vi anbefaler en test i fem butikker i seks måneder. Det gir trolig overskudd, og det treffer et ekte behov. Risiko: for få leier. Tiltak: stopp hvis andelen er under 3,5 % etter seks måneder.''')}
for i,o in O.items():
    assert o['losning'] and len(o['punkter'])>=5,i
F={'bok':{'innh':'BI'},'org':{'vurdering':'Innlevering 60 %, alene eller i gruppe på inntil fire. Individuell digital eksamen på 2 timer, 40 %. Sjekk hjelpemidler på portal.bi.no.','strategi':['Begynn på innleveringen tidlig. Den teller mest.','Eksamen varer bare i to timer. Øv til du kan begrepene uten å lete.','Bruk alltid et fagbegrep og et eksempel sammen.']},'sok':{},'str':{'vurdering':'Flere deler i løpet av semesteret, blant annet presentasjon av caser i gruppe. Manglende deler kan gi stryk. Sjekk poeng og frister på portal.bi.no.'}}
D={'bok':5,'org':6,'sok':5,'str':4}
for f,n in D.items():
    assert len({k['kap'] for k in A.values() if k['fag']==f})==n,f
F['bok']={}
P={'pakker':[{'nr':1,'fag':{f:v for f,v in F.items() if v},'kap':D,'kort':A,'oppg':O}]}
json.dump(P,open('/home/claude/apk/stoff.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(A),len(O),nnv,nnv12,af);print(O['e-b1']['losning'])
