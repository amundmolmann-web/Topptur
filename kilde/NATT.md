# Vedlikehold av Topptur

Topptur er en øve-app for nybegynnere i økonomifag. Alt starter svært lett og bygger seg opp. Brukeren skal forstå, ikke pugge.

## Slik jobber du
1. Les loggen nederst, og velg **én** ting etter «Hva som teller» under. Heller lite og riktig enn mye.
2. Gjør endringen i `kilde`. Se på bildene i `/tmp/skjerm` etter prøvene hvis noe synlig er endret.
3. Øk `versjon` med én, skriv én til tre korte linjer øverst i `nytt.json` med vanlige ord, og legg til en linje i loggen under.
4. `python3 kilde/legg_ut.py "hva som er nytt"`. Den kjører prøvene og nekter hvis noe er galt.
5. Er ingenting verdt å endre, så ikke legg ut noe. Skriv det i loggen.

## Faste regler
- Hver påstand om fag kontrolleres mot minst én god kilde. Regnestykker regnes i Python. Er du i tvil, ta det bort.
- Alt her er åpent for alle. Skriv aldri noe om en bestemt person, øvingsdata, karakterer, nøkler eller tekst kopiert fra lærebøker.
- Et tema som alt er lagt ut, rettes i en **ny** pakke med samme id og bare feltene som endres. En pakke som er lagt ut, endres aldri, for telefonen leser den bare én gang. Nytt pakkenummer er høyeste + 1.
- Rør aldri `niva`, `sist`, `neste`, `riktig`, eksamensdatoer eller avtalen.
- Ikke flere knapper, varsler eller valg på forsiden. Skal noe nytt inn, må noe annet ut.
- Høyst tre nye temaer i en tur. Høyst 15 nye temaer per versjon.
- Android-delen (`src`, `AndroidManifest.xml`, `skallversjon`) røres ikke. Trengs det, skriv det i loggen.
- Bokmål, korte setninger, ikke noe skryt og ingen skyldfølelse.
- Gikk en versjon galt: ta tilbake endringen i `kilde`, og legg ut på nytt med høyere nummer.

## Hva som teller
Alt måles mot ett spørsmål: øker dette sjansen for å stå? Fire veier dit: riktig og dekkende stoff, lett å bruke, morsomt å øve, og lett å komme i gang. Veksle: to ganger stoff, så én gang bruk, moro eller oppstart. Hold arbeidet lite, omtrent en halv time.

## Først
**Legg ut versjon 13.** Den er ferdig og prøvd på grenen `klar-for-natt`: appen sier fra når bare en del av svaret fra Claude kom med. Kjør `git fetch origin klar-for-natt && git merge FETCH_HEAD`, og så `python3 kilde/legg_ut.py "sier fra om halve svar"`. Ligger 13 alt ute, så velg fra listene.

**Stå-sjansen** er laget i versjon 8 (`sjanse`, `staaTall` og `besteSteg` i kilden, på siden «Hva mangler for å stå?»). Dette skal fortsatt gjelde hvis den endres:
- Bygger bare på det som er gjort, går fra 5 til 95, og viser «Vet for lite ennå» før ti svar i faget.
- Stiger ikke av at appen åpnes, og synker lite etter én dårlig dag. Totalen er det svakeste faget.
- Ett steg under hvert tall, og bare én hovedknapp på siden. Teksten sier at det er et anslag.
- Vektene er valgt med skjønn og prøvd i en simulering. De er ikke målt mot ekte eksamener.

## Liste, stoff
1. **Faktasjekk**: alle temaer er lest og regnet etter én gang (versjon 9), men de fleste er ikke slått opp i kilder. Ta omtrent 10 om gangen mot kilder, viktigste først. Rett feil, skjeve svaralternativer og riktige svar som er tydelig lengst.
2. **Hull i pensum:** sammenlign med emnebeskrivelser og vanlige lærebøker i fagene. Fyll det som sannsynligvis kommer på eksamen.
3. **Eksamensoppgaver:** minst åtte per fag, med løsning og poeng. I dag: bok 8, org 7, sok 9, str 6. Hvert fag har én kort oppvarming på 12 minutter, med lavt `nr` så den kommer først.
4. **Flere spørsmål per tema** på nivå to og tre, så brukeren ikke kjenner igjen svaret.
5. **Regnetyper** som mangler: saldoavskrivning, realrente, Hartwick, Gini.
6. **Simuler semesteret** med mange fag og svake svar. Juster repetisjonen hvis noe fag blir hengende.

## Liste, bruk og lyst
1. **Komme i gang:** fra åpnet app til første spørsmål på ett trykk. Etter minst tre dager borte viser forsiden ett lite steg (`pauset`, versjon 10). Gjenstår: en lagret økt fra før pausen vises fortsatt som vanlig.
2. **Moro:** variasjon i spørsmålene, små overraskelser i turen, og historier i eksemplene. Aldri press, tidsnød eller tap av noe som er tjent.
3. **Forståelighet:** les ti tilfeldige temaer som en som aldri har hørt om faget. Skriv om det som ikke er klart.
4. **Brukervennlighet:** gå gjennom bildene i `/tmp/skjerm`. Finn det ene stedet der noen lettest stopper opp, og gjør det enklere.
5. **Tilgjengelighet:** kontrast, tekststørrelse og mørk visning.

## Nettutgaven
Den samme `app`-mappen vises også på nett for PC, på https://amundmolmann-web.github.io/Topptur/app/. `nett.js` svarer på det telefonappen ellers gjør. Alle adresser i appen må derfor være relative (`lib/…`, ikke `/lib/…`). Prøvene dekker begge.

## Stoffark
Se `fag/bok.txt` for formatet, og `fag/les.py` for hvordan et ark blir en pakke. Oppgaver ligger under `oppg` i pakken, med `fag, tittel, min, nr, s, punkter, losning`.

## Ferdige startsett
`startsett.json` har ferdige temaer for fag som ikke følger med fra start. De legges inn med ett trykk når fagkoden eller navnet passer (`settFor` i kilden). `fag/prestasjon.txt` er arket for BØK 3561. Et sett som er lagt ut, rettes i en ny pakke med samme id og uten `fag`, så når rettelsen også dem som alt har settet, og bare dem. Rett i arket og i `startsett.json` samtidig.

## Logg
- 2026-12-30: Klargjort. Siste versjon ute er 7. «Hva er nytt» under Oppgraderinger er laget, men kommer først med versjon 8.
- 2026-12-31: Versjon 8. Stå-sjansen er laget, med ett neste steg per fag. Simulert med oppdiktede svar i 18 uker: jevn øving med 70 % riktig og tester ga omtrent 70 til 90, uten tester omtrent 45 til 85 (lavest i faget med innlevering som ikke er levert), og stopp etter to uker ga omtrent 5. Ikke kontrollert fagstoff denne gangen. Neste: faktasjekk av de første ti temaene i pakke 1.
- Versjon 9: Alle 77 temaene i pakke 1 og de 35 i startpakken er lest gjennom, og regnestykkene regnet etter. Bare noen punkter er slått opp i kilder: eiernes krav i KVM, saldosatser, kontantstrøm, grensene i CSRD og emnebeskrivelsen i bok. Rettet i pakke 2: b07 (6,83 % skulle vært 7,18 %), s08 (26 % skulle vært 46 %), s03 (setning om vekst og teknologi som bare gjaldt én modelltype), s09 (språk), s24 (BNP gjelder ferdige varer og tjenester). Fire riktige svar i sok var tydelig lengst og er kortet ned (s04, s15, s18, s20), og ett i str (t07). Språk rettet i t05. Nytt: tema b24 og oppgave e-b5 om overskudd og kontantstrøm, etter emnebeskrivelsen. Nye oppgaver e-t2, e-o3 og e-o4. Nye regnetyper `konto` og `tretest`. I startpakken er to spørsmål som viste til et eksempel brukeren ikke så, skrevet om (start-10, start-18), og en for bastant setning om fattigdom er dempet (start-28). Neste: brukervennlighet eller det å komme i gang.
- Versjon 9 har også fått nettutgaven for PC. Prøvd på 1366 og 360 px.
- Versjon 9, pakke 3, 2027-01-01: Sammenlignet sok og str med emnebeskrivelsene fra BI. Temaene dekker listen for sok, men oppgavene manglet fordeling, kjønn, kollektive goder og endogen vekst. Nye oppgaver e-s4 til e-s7, e-t3, e-t4, e-b6 og e-o5. e-s4, e-t3, e-b6 og e-o5 er korte oppvarminger. Rettet: t13 (fasiten brukte tall som ikke sto i spørsmålet), start-26 (fasiten forklarte ikke tallene), s23 (upresist eksempel), s06, s11 og s22 (riktig svar var tydelig lengst). Skrivefeil rettet i o05. Alle temaene i org er lest på nytt, og SCCT er slått opp. Slått opp i kilder: grensene i CSRD (bekreftet), Samuelson-regelen for kollektive goder, Gini, talentfordeling og vekst, skattesatsen på 22 % og saldosatsene for 2027, og 3 % i handlingsregelen. Riktig svar er lengst i 44 % av spørsmålene, mot 33 % ved tilfeldighet.
- Versjon 10, 2027-01-01, samme natt: Forsiden etter en pause. Før møtte den som kom tilbake, et nytt tema, fire valg av antall, ukestest og «0 av 10». Nå er det én stor knapp med to kjente spørsmål, og vanlig forside igjen etterpå. Egne prøver er lagt til. Teksten nederst på PC sier ikke lenger «telefonen». Neste: stoff, med flere caser i str (5 av 8) og oppgaver i org (6 av 8).
- Versjon 11, 2027-01-02: Å legge inn stoff er bygget om. Før: ett spørsmål til Claude per tre temaer, svaret gikk tapt hvis telefonen lukket appen, og en fil med BØK i navnet kunne havne i feil fag. Nå: fila går rett til Claude-steget, opptil åtte temaer i ett spørsmål, svaret hentes fra utklippstavlen når brukeren kommer tilbake, også etter omstart, og et kuttet svar gir de temaene som er hele. 13 egne prøver (`stoff: …`). Ikke prøvd på en ekte telefon. Neste: stoff.
- Versjon 12, 2027-01-02: Ferdig startsett i prestasjonsstyring (BØK 3561), ti temaer (p01 til p10) og oppgavene e-p1 og e-p2, lagt opp etter de fire delene i emnebeskrivelsen fra BI. Legges inn med ett trykk, uten Claude. Slått opp i kilder: de fire sidene i balansert målstyring og kritikken av årsakskjeden, ABC, flaskehals, ekstra ordre med og uten ledig tid, pris- og mengdeavvik, og skillet mellom mål, prognose og tildeling. Alle tall er regnet etter. Nye oppgaver i pakke 4: e-t5 (fem krefter, scope 1 til 3 og verdi) og e-o6 (konflikt, makt, lytting), bygget på begrepene i temaene og ikke slått opp på nytt. Ingen feil funnet i det som lå ute, men det ble heller ikke lest på nytt. Neste: bruk, moro eller oppstart. Så faktasjekk av ti temaer i bok mot kilder, der bare noen få er slått opp, og flere regneøvelser til p-temaene.
- Versjon 13, klargjort 2027-01-02: Et svar fra Claude som er kopiert før det var ferdig, ble tatt inn som om det var helt, så temaer manglet uten beskjed. Nå sier appen hvor mange som kom med, og venter på hele svaret. To nye prøver.
