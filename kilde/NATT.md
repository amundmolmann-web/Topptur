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
**Stå-sjansen**, et anslag i prosent for hvert fag. Den erstatter tallet «x av y» på «Hva mangler for å stå?», og vises ikke som en ny ting på forsiden.
- Bygger bare på det brukeren har gjort: hvor godt temaene sitter og hvor mange som er startet (mest), prøver på middels nivå, prøveeksamen, skriftlige oppgaver, øvefart mot det som trengs før eksamensdatoen, og levert arbeid i fag med innlevering.
- Går fra 5 til 95. Aldri 0 eller 100. Har faget under ti svar, står det «Vet for lite ennå» i stedet for et tall.
- Skal ikke stige av at noen bare åpner appen, og ikke synke brått etter én dårlig dag.
- Under tallet står én ting som øker det mest nå, som en knapp som starter rett på det.
- Teksten sier rett ut at det er et anslag fra appen, og ikke en ekte sannsynlighet.
- Totalen er det svakeste faget, for målet er å stå i alle.
- Prøv formelen i en simulering: en som øver jevnt og svarer 70 % riktig, skal ende høyt. En som slutter etter to uker, skal ende lavt.

## Liste, stoff
1. **Faktasjekk** alle temaer mot kilder, omtrent 10 om gangen: først pakke 1 (bok, sok, org, str), så startpakken i `test/grunnlag.json`. Rett feil, skjeve svaralternativer og riktige svar som er tydelig lengst.
2. **Hull i pensum:** sammenlign med emnebeskrivelser og vanlige lærebøker i fagene. Fyll det som sannsynligvis kommer på eksamen.
3. **Eksamensoppgaver:** minst åtte per fag, med løsning og poeng. I dag: bok 6, org 3, sok 5, str 2.
4. **Flere spørsmål per tema** på nivå to og tre, så brukeren ikke kjenner igjen svaret.
5. **Regnetyper** som mangler: saldoavskrivning, beslutningstre med test, realrente, Hartwick, Gini.
6. **Simuler semesteret** med mange fag og svake svar. Juster repetisjonen hvis noe fag blir hengende.

## Liste, bruk og lyst
1. **Komme i gang:** fra åpnet app til første spørsmål på ett trykk. Etter noen dager borte: et svært lite første steg, uten skyld og uten hopetall.
2. **Moro:** variasjon i spørsmålene, små overraskelser i turen, og historier i eksemplene. Aldri press, tidsnød eller tap av noe som er tjent.
3. **Forståelighet:** les ti tilfeldige temaer som en som aldri har hørt om faget. Skriv om det som ikke er klart.
4. **Brukervennlighet:** gå gjennom bildene i `/tmp/skjerm`. Finn det ene stedet der noen lettest stopper opp, og gjør det enklere.
5. **Tilgjengelighet:** kontrast, tekststørrelse og mørk visning.

## Stoffark
Se `fag/bok.txt` for formatet, og `fag/les.py` for hvordan et ark blir en pakke. Oppgaver ligger under `oppg` i pakken, med `fag, tittel, min, nr, s, punkter, losning`.

## Logg
- 2026-12-30: Klargjort. Siste versjon ute er 7. «Hva er nytt» under Oppgraderinger er laget, men kommer først med versjon 8.
