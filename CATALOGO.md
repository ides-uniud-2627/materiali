# IDeS 2026-27 — Catalogo dei progetti

Informatica, Diritto e Società · Prof. Paolo Coppola · Dec 7, 2026

## Regole comuni a tutti i progetti

Ogni progetto vale circa una settimana di lavoro (30–40 ore) di uno studente medio della laurea magistrale che scrive il codice con l'IA. La responsabilità del risultato finale è comunque solo dello studente.

Ogni progetto deve rispettare quattro condizioni.

1. **Ambito del corso.** Appartiene ad almeno uno dei tre filoni: eLegislation, eGovernment, eParticipation.
2. **Dati veri.** Usa dati pubblici reali. Dove i dati non possono esistere (i moduli di Civic Points, un sistema che non è ancora in uso), usa dati simulati e lo dichiara.
3. **Verifica a mano.** Controlla a mano un piccolo campione dei risultati contro la realtà: testi normativi, atti, siti degli enti, sopralluoghi. Senza questa verifica non si può dire se lo strumento funziona.
4. **Domanda giuridica.** Risponde a una domanda giuridica esplicita, scritta nel README, e il risultato deve aiutare davvero a rispondere.

**Cosa si consegna, per tutti i progetti**

- Una webapp che gira online, con il codice nel proprio repository dell'organizzazione GitHub del corso, [ides-uniud-2627](https://github.com/ides-uniud-2627), creato dal modello [progetto-modello](https://github.com/ides-uniud-2627/progetto-modello), e un README che spiega come installare ed eseguire lo strumento.
- Licenza del codice e indicazione della licenza dei dati usati.
- I dati, oppure gli script che li scaricano, con una copia locale di ciò che è stato scaricato.
- Una relazione breve: cosa fa lo strumento, risultati, esito della verifica a mano, risposta argomentata alla domanda giuridica, limiti.
- Un diario dell'uso dell'IA: cosa è stato chiesto, cosa è stato accettato, cosa è stato corretto o rifiutato.
- Prima dell'esame, un video breve che spiega la webapp e la mostra in funzione sui dati veri: saper spiegare un'applicazione in pochi minuti fa parte della valutazione. Il docente non esegue il codice.
- All'esame, il proprio portatile con lo strumento installato e funzionante.
- Dove serve un modello linguistico, lo studente sceglie se usarne uno in locale (per esempio con ollama) o uno online con una propria chiave API, e indica nel README quale modello ha usato e con quali istruzioni. La chiave API non va mai messa nel repository. Se il modello è in locale, o i calcoli sono troppo lunghi per un server, la versione online può mostrare risultati già calcolati. Il calcolo completo si fa vedere nel video e sul portatile all'esame.

**Come è organizzato il catalogo**

- Progetti autonomi: grafo delle leggi, modifiche normative automatiche, opere pubbliche, norma regionale come codice, diritti di partecipazione nei comuni, peso del voto.
- Due famiglie di moduli: Civic Points (cinque moduli più una variante per i giovani) e Partecipazione studentesca all'università (quattro moduli). I moduli di una famiglia sono progetti separati, ma usano un formato dei dati comune fissato dal docente, così alla fine si possono montare insieme.
- I progetti incompatibili tra loro sono segnalati nella scheda.

## Quadro dei progetti

Il catalogo contiene 16 progetti da una settimana: 6 autonomi, 5 moduli di Civic Points (più una variante per i giovani) e 4 moduli sulla partecipazione studentesca.

| Progetto | Filone | Dati | Domanda giuridica |
| --- | --- | --- | --- |
| 1. Grafo delle leggi italiane | eLegislation | Normattiva | accessibilità e coerenza delle fonti; affidabilità dei dati ufficiali |
| 2. Modifiche alle leggi applicate in automatico | eLegislation | Normattiva | testo vigente e Gazzetta Ufficiale; qualità della redazione |
| 3. Opere pubbliche dei comuni | eGovernment | OpenCUP, ANAC, OpenCoesione | CUP e nullità degli atti; pubblicità delle opere (art. 38 d.lgs. 33/2013) |
| 4. Norma regionale come codice | eLegislation, eGovernment | testo di un beneficio, OpenFisca | testo o codice: quale vale |
| 5. Diritti di partecipazione nel comune | eParticipation, eLegislation | statuti comunali | autonomia statutaria (art. 8 TUEL); minori |
| 6. Quanto pesa il mio voto | eLegislation | risultati elettorali ufficiali | uguaglianza del voto (art. 48 Cost.) |
| Civic Points 1. Identità digitale e presenze | eGovernment | ambiente di prova SPID | minimizzazione dei dati; fiducia o controllo |
| Civic Points 2. Patrocinio digitale | eGovernment | regolamento comunale reale | procedimento amministrativo (l. 241/1990) |
| Civic Points 3. Dati aperti della partecipazione | eGovernment | dati simulati | dati particolari (art. 9 GDPR); DPIA |
| Civic Points 4. Bilancio partecipativo pesato | eParticipation | Pabulib | uguaglianza e voto pesato |
| Civic Points 5. Regolamento come codice | eLegislation | regolamenti comunali reali | testo o codice: quale vale |
| Civic Points per i giovani (variante) | eParticipation, eGovernment | come il modulo scelto | utenti minorenni; ruolo della scuola |
| Studenti 1. Mappa degli strumenti | eLegislation | Statuto e regolamenti di ateneo | autonomia universitaria (art. 33 Cost.) e rappresentanza |
| Studenti 2. Agenda del rappresentante | eParticipation | ordini del giorno ed esiti del Senato, dati simulati | anonimato o responsabilità; mandato imperativo |
| Studenti 3. Segnalazioni | eGovernment | dati simulati | partecipazione o adempimento |
| Studenti 4. Quanto pesa il tuo voto | eParticipation | risultati e programmi | IA e informazione elettorale (art. 50 AI Act) |

**Incompatibilità.** Il progetto 4 e il modulo 5 di Civic Points si sovrappongono: nello stesso anno conviene assegnarne uno solo.

**Collegamenti.** Il progetto 3 può fornire le opere candidate al modulo 4 di Civic Points. Il progetto 2 esegue le modifiche che il progetto 1 riconosce. Il progetto 5 e il modulo 1 della partecipazione studentesca usano la stessa tecnica su norme diverse.

## Come si realizzano

Tutti i progetti si fanno con un portatile, Python e una pagina web. Nessuno richiede un modello linguistico a pagamento: dove serve, basta un modello in locale; un servizio a pagamento costa da pochi centesimi a pochi euro e dà di solito risultati migliori. Lo sforzo non cresce con la quantità dei dati ma con il lavoro che non si automatizza: le regole da scrivere, la verifica a mano, la risposta giuridica. I dettagli sono nel paragrafo «Come si realizza» di ogni scheda.

| Progetto | Server | Dati | Modello linguistico | Parte difficile | Rischio |
| --- | --- | --- | --- | --- | --- |
| 1. Grafo delle leggi | no, pagina statica | esportazione XML di Normattiva | poco, locale basta | zoom a livelli (c’è un’estensione pronta) | medio: tanti pezzi |
| 2. Modifiche automatiche | no | come il progetto 1 | no | riconoscere le formule di modifica | basso |
| 3. Opere pubbliche | no | estratti nel repository, file ANAC scaricati a mano | no | collegare CUP, CIG e fasi | basso |
| 4. Norma come codice | piccolo (o pagina statica) | testi regionali | no | le ambiguità del testo | basso |
| 5. Diritti negli statuti | no | PDF del Ministero | sì, locale basta | sapere se lo statuto è vigente | medio |
| 6. Peso del voto | no | Eligendo, verbale nazionale, ISTAT | no | seggi fra le circoscrizioni (non provato) | medio |
| Civic Points 1. Accesso | sì, con HTTPS | identità di prova SPID | no | integrazione SPID (non provata) | alto |
| Civic Points 2. Patrocinio | piccolo | regolamento reale, domande simulate | no | termini del procedimento | basso |
| Civic Points 3. Dati aperti | no | simulati | no | attacco ai propri dati | basso |
| Civic Points 4. Bilancio pesato | no (dimostrativo) | Pabulib | no | metodo delle quote uguali | basso: verificato su Wieliczka |
| Civic Points 5. Regolamento come codice | no | regolamenti reali come modello | solo per la prima stesura | scrivere il regolamento | basso |
| Studenti 1. Mappa | no | PDF di ateneo | sì, locale basta | regole sparse fra più regolamenti | basso |
| Studenti 2. Agenda | piccolo (o statico con dati simulati) | ordini del giorno del Senato (scraping leggero) | facoltativo | estrarre punti ed esiti dai PDF | basso |
| Studenti 3. Segnalazioni | piccolo | simulati | no | nessuna tecnica | basso |
| Studenti 4. Voto studentesco | no | organi di ateneo nel repository, gli altri nei PDF di ateneo | no | estrarre i risultati di tutti gli organi dai PDF | basso |

**Server.** Dove serve basta un hosting gratuito per piccole app Python. Il piano gratuito di [PythonAnywhere](https://www.pythonanywhere.com/pricing/) dà una web app, 512 MB di disco, poco tempo di calcolo e accesso a internet in uscita solo verso siti ammessi: sufficiente per questi moduli, che non chiamano servizi esterni. Le pagine statiche vanno su GitHub Pages.

## Progetto 1. Il grafo delle leggi italiane

**Filone:** eLegislation.

**Obiettivo.** Costruire, analizzare e visualizzare la rete dei rinvii tra le leggi italiane, partendo da una norma scelta e scendendo fino al livello di articolo e comma. Ogni legge rinvia ad altre: le richiama, le modifica, le abroga, vi deroga. La rete dice cose che il singolo testo non dice: quali norme reggono il sistema, quanto è lungo il percorso per capire una disposizione, quanti rinvii puntano a norme non più in vigore. Il secondo scopo è capire quanto sono affidabili i dati ufficiali e quanto lo è un modello linguistico usato per completarli.

**Dati.** Normattiva, licenza CC BY 4.0: va citata la fonte e il carattere non autentico dei testi.

- **Ricerca dell’atto.** La ricerca avanzata di [dati.normattiva.it](https://dati.normattiva.it) trova un atto per numero e anno e dà il suo indirizzo ELI su normattiva.it, con data della Gazzetta e codice redazionale.
- **Testo.** Il testo in Akoma Ntoso (il formato XML standard per i testi normativi), vigente a una data qualsiasi, si scarica da normattiva.it con una normale richiesta: `do/atto/caricaAKN` con data della Gazzetta, codice redazionale e data di vigenza. Basta conservare il cookie di sessione. In alternativa ci sono le [interfacce open data](https://dati.normattiva.it/assets/come_fare_per/API_Normattiva_OpenData.pdf).
- **Identificativi.** Ogni atto ha un URN, un nome stabile che non dipende dall’indirizzo web (per esempio `urn:nir:stato:legge:1990-08-07;241`), che può indicare anche articolo e comma (`~art2-com428`). L’URN è la chiave di ogni nodo.
- **Rinvii già marcati.** Il testo contiene già i rinvii come link a URN, fino al comma, prodotti dal parser di Normattiva: la l. 241/1990 vigente ha 51 articoli, 215 commi e 112 rinvii marcati. Il grafo si costruisce leggendo questi link, senza riscrivere un riconoscitore di citazioni. I rinvii interni allo stesso atto non sono marcati.
- **Note redazionali.** Il testo vigente contiene le note «AGGIORNAMENTO» con i link agli atti che modificano, e i preamboli («Visto…»): vanno riconosciuti e trattati a parte.

**Cosa fa lo strumento.** Un programma Python che, dato l’URN di una norma, costruisce un grafo a tre livelli (atto, articolo, comma) e ne classifica nodi e archi.

1. **Acquisizione.** Scarica il testo vigente dell’atto di partenza e lo divide in articoli e commi; ogni comma è figlio del suo articolo, ogni articolo dell’atto.
2. **Archi.** Legge i link presenti nel testo e crea un arco dal comma di partenza all’atto, articolo o comma indicato dall’URN.
3. **Pulizia.** Separa gli archi che non sono rinvii del legislatore: i link nelle note di aggiornamento redazionali; i link nel testo tra virgolette di una modifica, che appartengono all’atto modificato; i link dei preamboli, marcati come tali e non scartati.
4. **Classificazione dei commi**, secondo la tabella qui sotto. Le formule di modifica sono fisse e si riconoscono con espressioni regolari.
5. **Modello linguistico**, in locale (per esempio con ollama) o online con una propria chiave API, a scelta dello studente. Classifica i commi che le regole lasciano incerti (deroga, rinvio, applicazione) e cerca i rinvii che il parser non ha marcato, solo nei commi con indizi senza link vicino: «citat», «medesim», «predett», «suddett» seguiti da «legge» o «decreto», oppure «n.» seguito da un numero. Risponde in JSON con un formato fissato.
6. **Espansione.** Ripete i passi sugli atti raggiunti, in ampiezza, entro i limiti indicati sotto.
7. **Salvataggio.** Salva il grafo in JSON o GraphML, con per ogni arco la sua origine: parser, regola o modello. Gli archi che partono da commi di modifica o abrogazione formano un secondo grafo, quello delle modifiche, tenuto separato da quello dei rinvii.

| Categoria del comma | Come si riconosce | Esempio di formula |
| --- | --- | --- |
| Disposizione | nessuna delle altre | — |
| Modifica | regole | «è sostituito dal seguente», «sono apportate le seguenti modificazioni» |
| Abrogazione | regole | «è abrogato», «sono abrogati» |
| Definizione | regole sulla rubrica dell’articolo | articolo «Definizioni» |
| Deroga o rinvio | modello linguistico | «in deroga a», «si applica anche a» |

**Analisi sul grafo**, con una libreria come networkx. Ogni risultato è accompagnato da una frase che dice cosa significa sul piano giuridico.

- **Componenti connesse.** Un grafo costruito da un solo atto è connesso per costruzione: le componenti si calcolano su una collezione di partenza (per esempio le leggi di un anno), indicando gli atti isolati.
- **Cicli.** Nel testo originale un atto cita quasi solo atti precedenti: i cicli trovati vanno elencati e spiegati. Il confronto con il testo vigente mostra quanti nascono dalle modifiche e dalle note redazionali.
- **Centralità.** PageRank e numero di rinvii ricevuti, con e senza i preamboli. HITS distingue gli atti molto citati da quelli che citano molto (leggi di bilancio, decreti «milleproroghe»).
- **Composizione degli atti.** Quota di commi di disposizione e di modifica, per tipo di atto (legge, decreto-legge, decreto legislativo).
- **Età dei rinvii.** La differenza in anni tra atto citante e atto citato.
- **Rinvii a norme abrogate.** Quanti archi puntano ad atti o articoli non più in vigore, e da quali atti partono.
- **Rinvii mancati.** Quanti rinvii ha trovato il modello che il parser non aveva marcato.

**Visualizzazione.** Una pagina web in cui il dettaglio cambia con lo zoom: da lontano ogni atto è un nodo, avvicinandosi si apre nei suoi articoli e poi nei commi.

- I dati restano al livello del comma. A ogni livello di zoom ogni estremo di un arco sale fino al primo contenitore visibile, e l’arco si disegna tra i due contenitori; gli archi tra le stesse due leggi si fondono in uno, con spessore proporzionale al loro numero.
- Tra gli atti, una disposizione calcolata una volta e poi fissata: aprire un atto non sposta gli altri. Dentro un atto, articoli e commi nell’ordine del testo.
- Si aprono solo gli atti abbastanza grandi sullo schermo o quello su cui si fa clic.
- Un colore per categoria di comma, leggibile anche da chi non distingue rosso e verde; atti e commi abrogati in grigio.
- Strumento consigliato: [Cytoscape.js](https://js.cytoscape.org/), che gestisce nodi contenuti in altri nodi.
- Se il modello è in locale e non gira sul server, la versione online mostra il grafo già calcolato.

**Verifica a mano.** Almeno 30 rinvii trovati dal modello e non dal parser, controllati sul testo per stimare quanti sono veri.

**Domanda giuridica.** Quanto è accessibile e coerente il sistema delle fonti: quali norme lo reggono, quanto sono lunghe le catene di rinvii, quanti rinvii puntano a norme non più in vigore. E quanto ci si può fidare di dati ufficiali completati da un modello.

**Limiti per stare in una settimana.** Profondità massima 2, al massimo 200 atti, solo atti statali (regionali ed europei restano nodi foglia). Cache su disco per ogni risposta di Normattiva e del modello, e almeno un secondo tra due richieste: il server di Normattiva ogni tanto chiude la connessione, quindi servono anche nuovi tentativi. Il modello si usa solo sui commi selezionati dagli indizi, non sull’intero testo.

**Come si realizza.**

- **Server:** nessuno. Il grafo si calcola una volta sul portatile; la pagina online è statica e legge il JSON già calcolato (GitHub Pages, gratis).
- **Dati:** nessuno scraping di pagine HTML. Il testo XML si scarica con la funzione di esportazione di Normattiva, provata: serve conservare il cookie di sessione e riprovare quando il server chiude la connessione. 200 leggi, con un secondo di pausa, sono una decina di minuti.
- **Modello linguistico:** poco e facoltativo nella sostanza, perché i rinvii sono già marcati. Sulla l. 241/1990, 8 commi su 215 hanno indizi di rinvio senza un rinvio marcato vicino: su 200 leggi sono qualche centinaio di domande brevi. In locale (ollama, modello da 7–8 miliardi di parametri) meno di un’ora, gratis; con un servizio a pagamento pochi centesimi.
- **Parte difficile:** la visualizzazione con lo zoom a livelli. Scritta da zero costa mezza settimana; con l’estensione [cytoscape-expand-collapse](https://github.com/iVis-at-Bilkent/cytoscape.js-expand-collapse), che apre e chiude i nodi contenuti e fonde gli archi quando si chiude, circa un giorno. Il resto (lettura dell’XML, regole sulle formule, analisi con networkx) è codice semplice.
- **Dove sta lo sforzo:** non nel numero delle leggi (il codice è lo stesso per 50 o 500; il tetto di 200 serve a non caricare il server di Normattiva), ma nel numero delle analisi, ognuna con la sua spiegazione giuridica, e nella verifica a mano. Obbligatorie quattro analisi: centralità, rinvii a norme abrogate, età dei rinvii, rinvii mancati; facoltative componenti, cicli, composizione degli atti.
- **Non verificato:** quanto sbaglia un modello piccolo nel classificare deroghe e rinvii. È proprio quello che la verifica a mano misura.

**Estensioni facoltative.** Il grafo vigente a una data scelta, con un cursore; confronto con [Linkoln](https://ebooks.iospress.nl/volumearticle/51783) sugli stessi testi; rinvii a direttive e regolamenti europei risolti nel loro ELI; rinvii interni allo stesso atto («di cui al comma 1»).

## Progetto 2. Applicare in automatico le modifiche alle leggi

**Filone:** eLegislation. Completa il grafo delle leggi: il grafo riconosce i commi che modificano altre norme, questo progetto li esegue.

**Obiettivo.** Dato un comma che modifica un'altra norma (una «novella») e la versione dell'articolo modificato prima della modifica, produrre in automatico la versione dopo la modifica. Oggi questo lavoro lo fa a mano la redazione di Normattiva per costruire i testi vigenti.

**Dati.** Normattiva: il testo dell'atto che modifica, la versione dell'articolo modificato alla data precedente e quella alla data di entrata in vigore della modifica. Licenza CC BY 4.0. Il testo in Akoma Ntoso vigente a una data si scarica da normattiva.it come nel progetto 1.

**Cosa fa lo strumento**

1. Seleziona un insieme di modifiche reali, per esempio tutte quelle contenute in una legge recente che ne contiene molte.
2. Riconosce il tipo di modifica: sostituzione di parole, soppressione, inserimento di parole, di commi o di articoli («-bis», «-ter»), sostituzione integrale.
3. Individua il punto da modificare: articolo, comma, lettera, ed eventualmente le parole tra virgolette.
4. Applica la modifica al testo precedente e produce il testo nuovo.
5. Confronta il risultato con la versione pubblicata da Normattiva e mostra le differenze a livello di parola.
6. Classifica ogni caso: applicata e identica, applicata con differenze, non applicabile, con il motivo.

Le formule di modifica sono ripetitive e si trattano con regole. Un modello linguistico può aiutare sui casi che le regole non coprono, ma ogni sua risposta va confrontata con Normattiva come tutte le altre.

**Verifica a mano.** È già incorporata nel confronto con Normattiva, che è un controllo oggettivo. In più, lo studente esamina a mano tutti i casi con differenze (o almeno 30) e decide chi ha ragione: il programma, Normattiva, o nessuno dei due perché la modifica è ambigua.

**Domanda giuridica.** Il testo vigente di Normattiva è ricostruito dalla redazione, ma fa fede solo la Gazzetta Ufficiale. Quando il programma e Normattiva non coincidono, chi sbaglia? E quante modifiche sono scritte in modo che nessun programma, e forse nessun lettore, possa applicarle senza interpretarle? Il risultato è una misura concreta della qualità della redazione delle leggi.

**Limiti per stare in una settimana.** Solo atti statali; da 50 a 150 modifiche; si escludono le modifiche a tabelle e allegati; cache su disco e almeno un secondo tra due richieste a Normattiva.

**Come si realizza.**

- **Server:** nessuno. Il programma gira sul portatile; online va una pagina statica con i casi e le differenze trovate.
- **Dati:** gli stessi del progetto 1, nessuno scraping. Per ogni modifica servono due scaricamenti dell’atto modificato (prima e dopo) e uno dell’atto che modifica: per 100 modifiche, qualche centinaio di richieste, pochi minuti.
- **Modello linguistico:** non serve. Le formule di modifica sono fisse e si trattano con regole; il modello si può provare sui casi che le regole non coprono, ma non è richiesto.
- **Parte difficile:** riconoscere le formule («al comma 1, le parole «…» sono sostituite dalle seguenti: «…»», «è aggiunto, in fine, il seguente periodo», «dopo l’articolo 5 è inserito il seguente: «5-bis…»») e trovare il punto esatto da modificare. È il cuore del progetto: codice di media difficoltà, fatto di molte regole piccole. Provato su un caso vero (l. 190/2012 sull’art. 2 della l. 241/1990): poche righe bastano per la formula più semplice e il risultato è identico a Normattiva.
- **Due trappole da dire subito agli studenti.** La data in cui confrontare: di regola la modifica entra in vigore il quindicesimo giorno dopo la pubblicazione, ma molti atti fissano un’altra data. E se nello stesso giorno più atti modificano lo stesso articolo, il testo di Normattiva le contiene tutte: quel confronto non è valido e il caso va segnato come tale.
- **Dove sta lo sforzo:** nella varietà delle formule, non nel numero delle modifiche. Una volta scritte le regole, 50 o 300 modifiche costano lo stesso; il numero conta solo per i casi con differenze da guardare a mano, che restano almeno 30. Conviene prendere tutte le modifiche di una legge recente e dichiarare «non applicabili» le formule che lo studente non ha coperto: anche quella è una misura.

**Estensioni facoltative.** Produrre il testo a fronte (prima e dopo) in Akoma Ntoso, con le modifiche marcate come prevede lo standard; statistiche sulle formule di modifica più problematiche per tipo di atto.

## Progetto 3. Le opere pubbliche dei comuni, dai dati aperti

**Filone:** eGovernment (dati aperti e trasparenza), con visualizzazione.

**Obiettivo.** Per i comuni del FVG, ricostruire la storia di ogni sua opera pubblica (decisa, finanziata, messa a gara, aggiudicata) collegando banche dati diverse, e mostrarla in modo che un cittadino la capisca.

**Dati**

- **OpenCUP.** Il CUP (Codice Unico di Progetto) è il codice che identifica ogni investimento pubblico e lega fra loro le banche dati. Dal febbraio 2024 il portale [OpenCUP](https://www.opencup.gov.it/portale/web/opencup/opendata) ha interfacce pubbliche e scaricamento completo dei dati.
- **ANAC.** Le gare collegate al CUP, nei [dati aperti dei contratti pubblici](https://dati.anticorruzione.it/opendata/ocds_it).
- **OpenCoesione**, per le opere finanziate con fondi di coesione.

**Cosa fa lo strumento**

1. Parte dagli estratti OpenCUP e ANAC del FVG già nel repository materiali (cartella dati-opere) e collega ogni opera alle sue gare tramite il CUP, poi alle fasi della gara tramite il CIG.
2. Ricostruisce per ogni opera una linea del tempo con le fasi e gli importi.
3. Rileva dove i dati mancano o non tornano: opere senza gara, importi incoerenti, fasi ferme da anni, codici che non si collegano.
4. Mostra una mappa dei comuni con le loro opere e, per ognuna, la sua linea del tempo. Le lacune dei dati sono visibili, non nascoste.

**Verifica a mano.** Dieci opere controllate fuori dai dati: delibere, sito del comune, albo pretorio e, dove possibile, una visita al cantiere con fotografie, come nel monitoraggio civico. Il confronto dice quanto i dati aperti raccontano la realtà.

**Domanda giuridica.** Gli atti che finanziano o autorizzano un investimento pubblico sono nulli senza il CUP (art. 11, l. 3/2003): il codice ha un peso giuridico, non solo tecnico. L'art. 38 del d.lgs. 33/2013 impone la pubblicità delle opere pubbliche. Con i dati pubblicati, un cittadino riesce davvero a seguire un'opera dalla decisione alla fine?

**Limiti per stare in una settimana.** Solo lavori pubblici; i pagamenti si lasciano fuori. Lo strumento funziona per qualunque comune dell’estratto: una volta collegati i dati, uno o dieci comuni costano lo stesso. Quello che non scala è la verifica a mano, che resta su dieci opere.

**Come si realizza.**

- **Server:** nessuno. I dati si preparano una volta sul portatile e la pagina online è statica: legge un file JSON per comune.
- **Dati:** nessuno scraping. Gli estratti OpenCUP e CUP-CIG del FVG sono già nel repository. Importi, date, aggiudicatari e fasi (avvio, avanzamento, collaudo, fine) stanno negli altri dataset ANAC, tutti collegati dal CIG: lo studente li scarica a mano dal browser, perché il portale ANAC rifiuta i programmi. Il file delle aggiudicazioni pesa 760 MB compressi: si filtra leggendolo a pezzi (pandas a blocchi o DuckDB), pochi minuti.
- **Modello linguistico:** non serve. Si può usare, facoltativo, per raggruppare le descrizioni delle opere in categorie leggibili.
- **Parte difficile:** capire quali dataset ANAC servono e come si collegano (CUP, poi CIG, poi le fasi), e gestire i casi storti: un CUP con decine di gare, gare senza aggiudicazione, date incoerenti. È il cuore del progetto, non un ostacolo. Codice di media difficoltà: unioni di tabelle e regole sui buchi.
- **Mappa:** le opere non hanno coordinate e l’indirizzo è spesso generico (a Udine, per le opere dal 2021, 162 casi su 347). La mappa è quindi per comune, con i confini ISTAT; la posizione della singola opera è un’estensione.
- **Dove sta lo sforzo:** nel collegare i dati e nella verifica a mano sulle dieci opere, che si fa fuori dai dati (delibere, albo pretorio, cantiere). Il numero dei comuni non conta.

**Estensioni facoltative.** Esportazione delle opere candidate nel formato usato dal modulo 4 di Civic Points, così le opere vere diventano le proposte da votare.

## Progetto 4. Una norma regionale scritta come codice

**Filone:** eLegislation ed eGovernment.

**Obiettivo.** Tradurre in codice eseguibile un beneficio pubblico reale, così che un cittadino possa sapere se ne ha diritto e quanto riceve, e usare la traduzione per trovare i punti in cui il testo della norma è ambiguo. È il filone delle «regole come codice» (Rules as Code).

**Dati.** Il testo vigente di un beneficio regionale del FVG o di un regolamento comunale con tariffe per fasce ISEE (per esempio la mensa scolastica), con le eventuali circolari applicative. Lo strumento è [OpenFisca](https://openfisca.org/en/): un motore in Python, con licenza AGPL, usato in produzione in Francia, Spagna e Regno Unito.

**Cosa fa lo strumento**

1. Rappresenta in OpenFisca le condizioni di accesso e il calcolo dell'importo, ogni regola collegata all'articolo e al comma da cui viene.
2. Contiene una serie di test: i casi d'esempio della norma o delle circolari, più casi limite costruiti dallo studente (soglie esatte, nuclei familiari insoliti, date di confine).
3. Espone un modulo web minimo: il cittadino inserisce la sua situazione e vede l'esito, con l'indicazione delle norme applicate.

**Verifica a mano.** Ogni volta che il codice costringe a una scelta che il testo non fa, lo studente la registra: dove il testo è ambiguo, come l'ha risolto, quali altre letture erano possibili. Almeno dieci casi di prova vanno controllati a mano sul testo, senza usare il programma.

**Domanda giuridica.** Se un ente pubblica un calcolatore e il calcolatore sbaglia, quale vale, il testo o il codice? Il cittadino può contestare l'esito? Il risultato principale non è il calcolatore ma l'elenco delle ambiguità: un ritorno utile a chi scrive le norme.

**Limiti per stare in una settimana.** Un solo beneficio; la versione vigente oggi, senza le versioni storiche.

**Come si realizza.**

- **Server:** uno piccolo, perché il calcolo è in Python e il cittadino lo usa dal modulo web. Basta un hosting gratuito per piccole app Python: PythonAnywhere offre gratis una web app, 512 MB di disco e un tempo di calcolo limitato, sufficiente per un modulo che fa un conto alla volta. In alternativa le regole si riscrivono in JavaScript e la pagina resta statica, ma si perde il legame diretto con il codice OpenFisca.
- **Dati:** nessuno scraping. Il testo del regolamento e delle delibere sugli importi si legge sui siti della Regione; per la Dote famiglia, DPReg 075/Pres. 2022 e la delibera annuale sugli importi.
- **Modello linguistico:** non serve.
- **Parte difficile:** non il codice, che è breve (OpenFisca si installa con pip; le condizioni della Dote famiglia sono poche: Carta famiglia, ISEE fino a 35.000 euro, importo per figlio con le maggiorazioni), ma le scelte che il testo non fa e che il codice obbliga a fare. Imparare OpenFisca costa circa un giorno.
- **Dove sta lo sforzo:** nei casi di prova e nell’elenco delle ambiguità, che sono il risultato vero. Un solo beneficio è giusto: aggiungerne un secondo raddoppia le ambiguità da documentare, non il codice.
- **Non verificato:** che OpenFisca giri sul piano gratuito di PythonAnywhere. Installato occupa 85 MB, quindi il disco basta; non l’ho provato là. Se non gira, la strada è la pagina statica con le regole in JavaScript.

**Incompatibilità.** Si sovrappone al modulo 5 di Civic Points (il regolamento comunale scritto anche come codice). Nello stesso anno conviene assegnarne uno solo.

## Civic Points: quadro comune

Civic Points è un sistema per incoraggiare la partecipazione civica, descritto in P. Coppola, *Civic Points* (iCities 2019). I cittadini ricevono punti per attività di valore civico svolte nel loro territorio (camminate organizzate dal comune, conferenze, mostre, volontariato). Gli enti stabiliscono il valore civico delle attività e possono concedere a soggetti terzi, come le associazioni patrocinate, la possibilità di assegnare punti. A fine anno i punti si trasformano in una somma del bilancio comunale, che i cittadini destinano con un bilancio partecipativo in cui il voto è pesato dai punti raccolti. Il premio non è privato ma collettivo: è potere di decidere per la comunità.

Il sistema è diviso in cinque moduli, ognuno un progetto da una settimana. Ogni modulo funziona da solo con dati simulati e, a fine corso, i moduli si possono montare insieme.

| Modulo | Filone | Cosa produce |
| --- | --- | --- |
| 1. Accesso con identità digitale | eGovernment | identificazione del cittadino e registrazione delle presenze |
| 2. Il patrocinio digitale | eGovernment | procedimento di concessione del patrocinio e dei punti |
| 3. Dati aperti della partecipazione | eGovernment | statistiche aggregate pubblicate come dati aperti |
| 4. Bilancio partecipativo pesato | eParticipation | votazione e conteggio con i punti come pesi |
| 5. Il regolamento comunale come codice | eLegislation | regolamento in articoli e regole eseguibili lette dagli altri moduli |

**Formato comune dei dati.** Prima dell'assegnazione il docente fissa il formato con cui i moduli si scambiano i dati, con un piccolo insieme di dati simulati realistici (eventi piccoli e grandi, cittadini molto e poco attivi, associazioni con e senza patrocinio). Le entità minime sono:

- **Cittadino:** identificativo pseudonimo, comune di residenza, fascia d'età.
- **Organizzatore:** ente o associazione, con l'atto che lo autorizza ad assegnare punti.
- **Attività:** organizzatore, categoria (ambiente, cultura, salute…), data, luogo, punti previsti.
- **Presenza:** cittadino, attività, momento della registrazione.
- **Movimento di punti:** chi assegna, a chi, quanti, per quale attività o atto.
- **Votazione:** opere candidate con il loro costo, somma disponibile, voti espressi.

**Una correzione rispetto al paper.** Il bilancio di previsione si approva prima che si sappia quanti punti saranno raccolti. Non può quindi esserci un tasso di cambio fisso tra punti ed euro: serve una somma fissata prima nel bilancio, da distribuire in proporzione ai punti.

**Cosa resta fuori.** Classifiche, badge e proposta personalizzata delle attività. Si scrivono in poco tempo, ma in una settimana non si può verificare se fanno bene o male alla motivazione, che è la questione vera.

## Civic Points, modulo 1. Accesso con identità digitale e registrazione delle presenze

**Filone:** eGovernment.

**Obiettivo.** Garantire che ogni cittadino abbia un solo account e sia residente, perché il suo voto nel bilancio partecipativo conta. E registrare la sua presenza alle attività senza raccogliere più dati del necessario.

**Dati.** L'ambiente di prova pubblico di SPID, o la sua versione locale spid-saml-check (identità di test, nessun dato reale). L'ambiente di prova della CIE è riservato ai servizi federati e non si può usare. Le attività e gli organizzatori vengono dal formato comune.

**Cosa fa lo strumento**

1. Accesso con SPID nell'ambiente di prova, con la scelta di quali attributi chiedere al fornitore d'identità.
2. Dopo il primo accesso, il cittadino è rappresentato da uno pseudonimo; il legame tra pseudonimo e identità è custodito separatamente.
3. L'organizzatore mostra un QR code che cambia dopo ogni registrazione (come nel paper). Il cittadino lo legge da un'applicazione web sul telefono, senza installare nulla, e la presenza viene registrata.
4. Un'analisi scritta degli imbrogli possibili (QR fotografato e mandato a chi è a casa, telefono di un'altra persona, registrazioni in serie), con le contromisure scelte e quelle scartate.

**Verifica a mano.** Lo studente prova davvero ogni imbroglio dell'analisi sul proprio prototipo e registra quali riescono.

**Domanda giuridica.** Il paper sceglie la fiducia invece del controllo. Quanto controllo è legittimo, e quanto serve? Per esempio, la posizione del telefono serve davvero o è un dato raccolto in più del necessario (minimizzazione, art. 5 GDPR)? Identificare la persona una volta sola e poi usare uno pseudonimo, o identificarla sempre? Cosa può vedere il comune?

**Limiti per stare in una settimana.** Solo ambienti di prova; nessuna app nativa; check-out escluso.

**Come si realizza.**

- **Server:** sì, ed è il modulo che ne ha più bisogno. L’accesso SPID e il QR che cambia a ogni registrazione richiedono un programma che gira su un server con HTTPS e un piccolo database (basta SQLite). In sviluppo, sul portatile, l’ambiente di prova spid-saml-check gira con Docker.
- **Dati:** nessuno scraping; identità di prova e attività simulate nel formato comune.
- **Modello linguistico:** non serve.
- **Parte difficile:** l’integrazione con SPID. Il protocollo (SAML) è pignolo: metadati, certificati, firme, e i messaggi di errore aiutano poco. Esistono librerie italiane (per esempio spid-django), ma è il punto più rischioso di tutto il catalogo. Il QR che cambia e la registrazione della presenza sono invece codice semplice.
- **Dove sta lo sforzo:** due giorni pieni per SPID, il resto per le presenze e l’analisi degli imbrogli.
- **Non verificato:** un accesso completo, dall’inizio alla fine, nell’ambiente di prova SPID, e che il server pubblico di prova accetti un servizio pubblicato su un hosting gratuito. Va provato prima di assegnare il modulo; se dopo due giorni l’accesso non funziona, lo studente lo dimostra solo in locale con spid-saml-check.

## Civic Points, modulo 2. Il patrocinio digitale

**Filone:** eGovernment.

**Obiettivo.** Digitalizzare dall'inizio alla fine il procedimento con cui un'associazione chiede il patrocinio del comune per un'attività e ottiene un pacchetto di punti da assegnare ai partecipanti.

**Dati.** Il regolamento comunale sul patrocinio di un comune reale (molti comuni lo pubblicano), usato come base delle regole. Le domande sono simulate nel formato comune.

**Cosa fa lo strumento**

1. L'associazione presenta la domanda online con i dati richiesti dal regolamento.
2. L'ufficio la esamina: completezza, requisiti, termini. Il sistema tiene traccia di responsabile del procedimento, scadenze e richieste di integrazione.
3. Il provvedimento concede o nega il patrocinio e il pacchetto di punti, con motivazione.
4. Concessioni e punti vengono pubblicati.
5. Il registro dei punti è a sola aggiunta: nessuno, nemmeno l'ente, può cambiare un movimento già scritto senza lasciare traccia. Il cittadino può controllare i propri punti e da dove vengono.

**Verifica a mano.** Lo studente confronta ogni passo del flusso con il regolamento reale da cui è partito e con la l. 241/1990, e segnala ogni punto in cui il sistema impone una regola che il regolamento non prevede, o ne trascura una.

**Domanda giuridica.** Che atto amministrativo è la concessione di punti a un'associazione? Chi è il responsabile del procedimento, quali termini valgono, cosa va pubblicato in amministrazione trasparente? Un'associazione esclusa come può contestare il diniego?

**Limiti per stare in una settimana.** Un solo tipo di domanda; nessuna firma digitale reale; pagamenti e marche da bollo esclusi.

**Come si realizza.**

- **Server:** sì, piccolo: un’applicazione web con utenti di due tipi (associazione e ufficio) e un database. Basta un hosting gratuito per piccole app Python, con SQLite.
- **Dati:** nessuno scraping. Il regolamento sul patrocinio del Comune di Udine (domanda almeno 30 giorni prima, decisione entro 30 giorni, 45 se decide la Giunta, sospensione per le integrazioni) è un buon modello.
- **Modello linguistico:** non serve.
- **Parte difficile:** i termini del procedimento (scadenze, sospensioni, integrazioni) scritti come stati e regole, e il registro dei punti a sola aggiunta: ogni movimento contiene l’impronta (hash) del precedente, così una modifica si vede. Codice di media difficoltà, di tipo molto comune.
- **Dove sta lo sforzo:** nel confronto passo per passo con il regolamento e con la l. 241/1990, che è il risultato vero.

## Civic Points, modulo 3. Dati aperti della partecipazione

**Filone:** eGovernment (dati aperti).

**Obiettivo.** Il paper prevede che l'ente possa estrarre statistiche e individuare gruppi di cittadini attivi. Il modulo rovescia la prospettiva: invece di dare all'ente i dati sui singoli, il comune pubblica come dati aperti statistiche aggregate sulla partecipazione, che chiunque può consultare, senza che nessuna persona sia riconoscibile.

**Dati.** Presenze e movimenti di punti simulati nel formato comune, con una distribuzione realistica (quartieri piccoli e grandi, categorie frequentate da pochissime persone).

**Cosa fa lo strumento**

1. Calcola statistiche aggregate: partecipazione per quartiere, per categoria di attività, per fascia d'età, per mese.
2. Applica soglie minime: un gruppo troppo piccolo non viene pubblicato o viene accorpato.
3. Prova ad attaccare i propri dati: incrociando due tabelle pubblicate, si riesce a risalire a una persona? Se sì, corregge le soglie.
4. Pubblica i dati in formato aperto con i metadati secondo il profilo nazionale DCAT-AP\_IT, e una pagina che li visualizza.

**Verifica a mano.** Lo studente sceglie cinque persone simulate con comportamenti insoliti e prova a ritrovarle nei dati pubblicati, documentando i tentativi.

**Domanda giuridica.** La partecipazione ad alcune attività (un incontro di una comunità religiosa, un'iniziativa di un partito) può rivelare convinzioni religiose o opinioni politiche, cioè dati particolari dell'art. 9 GDPR. Cosa può vedere chiunque, e cosa può vedere l'ente? Il modulo comprende una valutazione d'impatto sulla protezione dei dati (DPIA, art. 35 GDPR) del sistema.

**Limiti per stare in una settimana.** Solo statistiche predefinite, niente interrogazioni libere; privacy differenziale facoltativa.

**Come si realizza.**

- **Server:** nessuno. Le statistiche si calcolano sul portatile e si pubblicano come file con una pagina statica.
- **Dati:** simulati nel formato comune, nel repository.
- **Modello linguistico:** non serve.
- **Parte difficile:** l’attacco ai propri dati, cioè incrociare due tabelle pubblicate per risalire a una persona, e scegliere le soglie che lo impediscono. I conteggi sono codice facile (pandas); i metadati DCAT-AP\_IT sono un file da compilare seguendo il profilo nazionale.
- **Dove sta lo sforzo:** nell’attacco e nella valutazione d’impatto (DPIA), non nel codice.

## Civic Points, modulo 4. Bilancio partecipativo pesato

**Filone:** eParticipation. È il modulo più vicino al nucleo del paper.

**Obiettivo.** Costruire la votazione finale di Civic Points, in cui i cittadini distribuiscono una somma fra opere candidate e il voto è pesato dai punti raccolti, e misurare come le regole di conteggio e i pesi cambiano chi vince.

**Dati**

- [Pabulib](http://pabulib.org), una raccolta pubblica di oltre 2000 votazioni reali di bilancio partecipativo, soprattutto polacche: in Polonia la legge obbliga le grandi città a spendere almeno lo 0,5% del bilancio annuale con il bilancio partecipativo.
- Le opere candidate possono venire dal progetto 3 (opere pubbliche) o dal programma triennale dei lavori pubblici di un comune vero.

**Cosa fa lo strumento**

1. Un'applicazione web di voto: il cittadino vede le opere con il loro costo e sceglie quelle che vuole finanziare.
2. Due regole di conteggio scritte dallo studente:
   - **le più votate finché ci sono soldi**, la regola più usata;
   - **il metodo delle quote uguali**: ogni votante riceve la stessa parte della somma e si finanziano le opere che riescono a raccogliere abbastanza quote da chi le ha votate. Così anche le minoranze ottengono qualcosa. Il metodo è stato usato davvero ad Aarau (Svizzera) e a Wieliczka e Świecie (Polonia).
3. Entrambe le regole con e senza pesi: con i pesi, la quota di ogni votante è proporzionale ai suoi punti.
4. Applica le regole alle votazioni vere di Pabulib, con pesi simulati secondo distribuzioni diverse (pochi molto attivi e molti poco attivi, oppure tutti simili), e misura quanto cambiano i vincitori e chi ci guadagna.

**Verifica a mano.** Le regole scritte dallo studente vanno confrontate con l'implementazione di riferimento (la libreria Python pabutools) su almeno dieci votazioni. Su una votazione piccola lo studente rifà il conteggio a mano, passo per passo.

**Domanda giuridica.** Pesare i voti con i punti crea cittadini che contano più di altri. Chi lavora a turni, assiste un familiare o ha una disabilità va a meno eventi e quindi pesa meno. Come si concilia con il principio di uguaglianza? Il voto non è vincolante per la giunta: chi decide davvero? Lo studente deve proporre e motivare una mitigazione, per esempio un tetto ai punti o attività che si possono svolgere da casa.

**Limiti per stare in una settimana.** Solo voto per approvazione (sì o no a ogni opera); nessuna autenticazione reale, che è il modulo 1.

**Come si realizza.**

- **Server:** solo se si vogliono raccogliere voti veri; per l’esame basta una pagina di voto statica in modalità dimostrativa, con i voti simulati e i conteggi già calcolati.
- **Dati:** nessuno scraping. I file di Pabulib si scaricano dal loro archivio su GitHub (oltre 2000 votazioni, file di testo semplici).
- **Modello linguistico:** non serve.
- **Parte difficile:** scrivere a mano il metodo delle quote uguali, con e senza pesi. È un algoritmo di poche decine di righe ma sottile, e il controllo con pabutools dice subito se è giusto. Provato: pabutools si installa, ma con la versione più recente di PuLP non parte; funziona con `pip install "pulp<3"`. Su Wieliczka 2023 riproduce esattamente i 30 progetti vincitori ufficiali, a patto di usare la variante dichiarata nel file (budget di ogni votante aumentato finché il risultato sta nel budget); fermandosi al primo risultato che esaurisce il budget se ne ottengono 31. Il calcolo dura circa tre minuti.
- **Dove sta lo sforzo:** nel metodo delle quote uguali e nell’analisi di come i pesi cambiano i vincitori. Il numero di votazioni analizzate non conta: il codice gira su tutte allo stesso modo.

## Civic Points, modulo 5. Il regolamento comunale scritto anche come codice

**Filone:** eLegislation.

**Obiettivo.** Civic Points non può esistere senza un regolamento comunale che fissi chi assegna punti, quanti, con quali tetti, come si ripartisce la somma del bilancio e come si vota. Il modulo scrive quel regolamento due volte: in articoli e commi, come lo approverebbe il consiglio comunale, e come regole eseguibili che gli altri moduli leggono.

**Dati.** Regolamenti comunali reali su materie vicine (patrocinio, bilancio partecipativo, consulte) come modello di scrittura, e lo statuto del comune scelto. Per la forma eseguibile si può usare [Catala](https://github.com/CatalaLang/catala) (il linguaggio di Inria per scrivere leggi in forma eseguibile), OpenFisca, oppure un formato dichiarativo semplice (YAML o JSON con uno schema).

**Cosa fa lo strumento**

1. Il testo del regolamento, con ogni regola numerata per articolo e comma.
2. La versione eseguibile, in cui ogni regola rimanda al comma da cui viene.
3. Un verificatore che controlla la coerenza tra le due: ogni comma con un contenuto prescrittivo ha la sua regola, ogni regola ha il suo comma.
4. Una serie di casi di prova eseguiti sulle regole: per esempio un cittadino che supera il tetto di punti, un'associazione che assegna più punti di quelli concessi.

La versione eseguibile diventa il formato comune delle regole: gli altri moduli leggono da lì tetti, valori e scadenze invece di scriverli nel proprio codice.

**Verifica a mano.** Un compagno di corso legge solo il testo in articoli e prevede l'esito di dieci casi di prova; lo studente confronta le sue previsioni con l'esito del codice e analizza ogni differenza.

**Domanda giuridica.** Quando testo e codice dicono cose diverse, quale vale? Il codice può essere allegato al regolamento e approvato dal consiglio insieme al testo? Chi risponde di un errore del codice che il testo non contiene?

**Limiti per stare in una settimana.** Un solo regolamento, di al massimo 15 articoli.

**Come si realizza.**

- **Server:** nessuno. Testo, regole e verificatore stanno nel repository; online basta una pagina statica che mostra il regolamento con ogni comma accanto alla sua regola.
- **Dati:** regolamenti comunali reali come modello di scrittura; nessuno scraping.
- **Modello linguistico:** può aiutare a scrivere la prima stesura del testo in articoli, che lo studente poi corregge; non serve nel programma.
- **Strumento:** un formato semplice (YAML con uno schema) è la scelta realistica in una settimana. Catala non si installa con pip né con npm (serve opam, il gestore dei pacchetti OCaml): sconsigliato. OpenFisca va bene se lo studente lo conosce già.
- **Parte difficile:** scrivere bene il regolamento, cioè il lavoro giuridico. Il verificatore di coerenza tra commi e regole è codice facile.
- **Dove sta lo sforzo:** nel testo e nei casi di prova; quindici articoli sono un limite giusto, perché è il testo che costa.

**Incompatibilità.** Si sovrappone al progetto 4 (una norma regionale come codice). Nello stesso anno conviene assegnarne uno solo.

## Civic Points per i giovani: variante

**Filone:** eParticipation ed eGovernment.

**Obiettivo.** Specializzare Civic Points per avvicinare i giovani alla democrazia: punti per attività scolastiche, volontariato ed eventi del comune, e alla fine un bilancio partecipativo riservato agli under 25, con una somma del bilancio comunale destinata ai giovani.

**Come si usa.** Non è un sesto modulo: è una versione dei moduli 1, 3 e 4 in cui gli utenti sono ragazzi. Lo studente che prende uno di quei moduli può scegliere la variante giovani, con queste differenze.

- **Modulo 1.** Molti utenti non hanno SPID o sono minorenni. Come si identificano? Tramite la scuola, la CIE, un genitore?
- **Modulo 3.** I dati riguardano minori e passano dalla scuola: soglie più alte, meno dettagli pubblicati.
- **Modulo 4.** I pesi confrontano ragazzi con tempo libero molto diverso: chi fa sport agonistico o lavora d'estate partecipa meno. La mitigazione proposta deve tenerne conto.

**Dati.** Gli stessi del modulo scelto. Per il modulo 4, le votazioni di Pabulib che riguardano progetti per giovani o scuole, se presenti, oppure votazioni simulate.

**Domanda giuridica.** Utenti minorenni: in Italia, per i servizi della società dell'informazione, sotto i 14 anni serve il consenso dei genitori (art. 2-quinquies del Codice privacy). Che ruolo ha la scuola nel trattamento dei dati? Un voto pesato fra ragazzi, in un'età in cui si impara cosa vuol dire votare, insegna la democrazia o il contrario?

**Come si realizza.** Come il modulo scelto. Per il modulo 4 in Pabulib ci sono votazioni vere riservate ai giovani o alle scuole (Chicago 47th Ward Youth, Long Beach Youth Power, Central Falls High School, Białystok 2027 progetti scolastici), nessuna italiana. Per il modulo 1 la variante aggiunge una domanda senza soluzione tecnica pronta (come si identifica un minorenne senza SPID): la risposta può restare progettuale, senza implementarla.

## Progetto 5. I diritti di partecipazione nel tuo comune

**Filone:** eParticipation ed eLegislation.

**Obiettivo.** I cittadini, e in particolare i giovani, hanno già strumenti di partecipazione, ma non lo sanno: sono scritti negli statuti comunali, che quasi nessuno legge. Il progetto estrae quegli strumenti dagli statuti, li rende consultabili e aiuta a usarli.

**Dati.** Il TUEL (art. 6, comma 5) impone ai comuni di inviare lo statuto al Ministero dell'Interno, che lo inserisce nella raccolta ufficiale; gli statuti sono pubblicati in PDF sul sito del [Dipartimento per gli affari interni e territoriali](https://dait.interno.gov.it). Molti statuti hanno un titolo sulla partecipazione: istanze, petizioni, proposte di iniziativa popolare, referendum consultivi, consulte, spesso il Consiglio comunale dei ragazzi.

**Cosa fa lo strumento**

1. Scarica gli statuti di un gruppo di comuni (per esempio una provincia) e ne isola il titolo sulla partecipazione.
2. Con un modello linguistico estrae per ogni strumento le regole in un formato fisso: chi può usarlo, da che età, quante firme servono, entro quanti giorni il comune deve rispondere, a quale organo si rivolge. Ogni valore estratto rimanda all'articolo e al comma da cui viene.
3. Un'applicazione web: indicato il proprio comune, si vede cosa si può fare e come.
4. Una procedura guidata che aiuta a scrivere una petizione o una proposta ammissibile secondo lo statuto di quel comune e calcola la scadenza entro cui il comune deve rispondere.
5. Una mappa di come cambiano i diritti di partecipazione da comune a comune.

**Verifica a mano.** Lo studente legge per intero dieci statuti, estrae a mano gli stessi valori e li confronta con quelli del modello: questo misura quanto ci si può fidare dell'estrazione.

**Domanda giuridica.** L'art. 8 del TUEL rimette agli statuti la disciplina della partecipazione: lo stesso diritto vale in modo diverso a seconda del comune in cui si abita. Quanto sono diverse queste differenze, e sono giustificate? Da che età si può firmare una petizione comunale? Per usare l'applicazione, sotto i 14 anni serve il consenso dei genitori (art. 2-quinquies del Codice privacy).

**Limiti per stare in una settimana.** Da 30 a 50 comuni; solo il titolo sulla partecipazione; i regolamenti attuativi si escludono.

**Copertura dei dati.** Molti statuti dei comuni friulani sono nella raccolta del Ministero, ma spesso nella versione caricata nel 2003-2004. Per ogni comune va controllato che lo statuto sia quello vigente (sito del comune, BUR, sito Autonomie locali della Regione). Se non lo è, si usa la versione vigente oppure lo si dichiara come limite.

**Estensioni facoltative.** Confronto tra quanto prevede lo statuto e quanto il comune pubblica davvero (per esempio, se il consiglio dei ragazzi esiste).

**Come si realizza.**

- **Server:** nessuno. L’estrazione si fa sul portatile; la pagina online è statica e legge un file JSON per comune.
- **Dati:** niente scraping di pagine: i PDF degli statuti hanno un indirizzo regolare sul sito del Dipartimento per gli affari interni (statuto-comune-ud-nome.pdf), quindi basta l’elenco dei comuni. Il testo si estrae dal PDF con pdftotext; in qualche statuto i titoli escono storpiati e il titolo sulla partecipazione va cercato per parole chiave, non per numero.
- **Modello linguistico:** serve, per trasformare il titolo sulla partecipazione (di solito poche pagine) in valori fissi. In locale un modello da 7–8 miliardi di parametri impiega, a stima (non l’ho misurato), uno o due minuti a statuto: per i comuni di una provincia qualche ora, da lasciar girare. Con un servizio a pagamento pochi euro in tutto, e risultati di solito migliori. L’affidabilità la misura la verifica a mano.
- **Parte difficile:** non il codice, ma sapere se lo statuto scaricato è quello vigente. Molti testi della raccolta sono del 2003–2004 e vanno confrontati con il sito del comune o della Regione, uno per uno. È questo il lavoro che cresce con il numero dei comuni.
- **Dove sta lo sforzo:** nel controllo della versione e nella verifica a mano. Il programma gira su 30 o su 130 comuni allo stesso modo; conviene controllare la versione vigente solo per i dieci comuni della verifica a mano, e per gli altri dichiarare la data del testo usato.
- **Procedura guidata per la petizione:** sconsigliata. Gli statuti rimandano quasi sempre a un regolamento per la procedura e i termini, e quei regolamenti, per i comuni che ho provato, non sono online.

## Progetto 6. Quanto pesa il mio voto

**Filone:** eLegislation (la legge elettorale come codice), con uno scopo di partecipazione: avvicinare i giovani al voto.

**Obiettivo.** Uno strumento interattivo che fa vedere a un giovane, su risultati elettorali veri, cosa fa il suo voto: quanti voti sono mancati per cambiare un seggio, cosa succede alla ripartizione se la partecipazione cambia, quanto pesano le soglie di sbarramento.

**Dati.** I risultati elettorali ufficiali nei dati aperti del Ministero dell'Interno (Eligendo e Archivio storico delle elezioni), i testi delle leggi elettorali su Normattiva, le popolazioni per età dell'ISTAT.

**Cosa fa lo strumento**

1. Scrive come codice la formula di ripartizione dei seggi di una legge elettorale, ogni passo collegato all'articolo da cui viene.
2. La applica ai voti ufficiali e verifica di ottenere esattamente i seggi assegnati davvero.
3. Una pagina interattiva: si spostano voti tra liste o si aggiungono votanti e si vede come cambiano i seggi; si misura quanti voti sarebbero bastati per cambiare un seggio in ogni circoscrizione.
4. Uno scenario sulla partecipazione giovanile: se i giovani di un territorio votassero quanto la media, quanti voti in più ci sarebbero? Come votano lo sceglie l'utente: lo strumento non lo indovina.

**Verifica a mano.** Il riparto viene rifatto a mano su una circoscrizione piccola, passo per passo, e confrontato con il codice e con i seggi ufficiali.

**Domanda giuridica.** Come la legge elettorale traduce i voti in seggi, e cosa questo significa per l'uguaglianza del voto (art. 48 Cost.) e per la rappresentanza. Quando il codice e la proclamazione ufficiale non coincidono, dove sta l'errore?

**Limiti per stare in una settimana.** Si parte da un'elezione con una formula trattabile, per esempio le europee 2024 (riparto nazionale con soglia del 4%, poi distribuzione fra le circoscrizioni). Le politiche, con collegi uninominali e parte proporzionale, sono un'estensione.

**Come si realizza.**

- **Server:** nessuno. I calcoli sono pochi e veloci e si fanno direttamente nella pagina, in JavaScript: pagina statica.
- **Dati:** nessuno scraping. I file per comune di Eligendo si scaricano; le popolazioni per età da ISTAT. Attenzione: i file per comune non contengono i voti degli italiani residenti negli altri paesi UE, e senza quelli i seggi non tornano. Le cifre nazionali vanno prese dal verbale dell’Ufficio elettorale nazionale.
- **Modello linguistico:** non serve.
- **Parte difficile:** la distribuzione dei seggi fra le circoscrizioni, dopo il riparto nazionale. Il riparto nazionale l’ho rifatto: con le cifre ufficiali dà esattamente i 76 seggi. La distribuzione fra le circoscrizioni invece non l’ho provata, ed è il passo con le regole più intricate: il programma deve arrivare agli eletti per circoscrizione e confrontarli con i proclamati.
- **Lo scenario sui giovani:** l’affluenza per età non è pubblicata per comune; lo scenario si costruisce con ipotesi dichiarate (per esempio i giovani che votano quanto la media), non con dati.
- **Dove sta lo sforzo:** nel riparto scritto come codice e verificato sui seggi veri. La pagina interattiva è codice semplice.

**Attenzione.** Avvicina i giovani al voto, non alle istituzioni locali: è il progetto più lontano dalla partecipazione in senso stretto. Lo strumento deve restare neutrale: nessun suggerimento su chi votare.

## Partecipazione studentesca all'università: quadro comune

Gli studenti hanno strumenti di partecipazione diretta e rappresentativa: rappresentanti negli organi di ateneo, di dipartimento e di corso di studio, commissione paritetica docenti-studenti, consiglio degli studenti, elezioni, questionari sulla didattica. Spesso studenti e istituzione li vivono come un adempimento. Questa famiglia di moduli prova ad attaccare le cause dell'adempimento.

**Le tre cause su cui lavorano i moduli**

1. **Il lavoro dei rappresentanti è invisibile.** I verbali escono tardi e non collegano le decisioni a quello che i rappresentanti hanno detto o votato.
2. **Gli studenti scoprono le decisioni dopo.** Gli ordini del giorno degli organi non arrivano agli studenti prima delle sedute: una consultazione preventiva oggi è impossibile.
3. **Il cerchio non si chiude.** I questionari sulla didattica sono lo strumento di partecipazione più usato e il meno percepito: si compilano perché sono obbligatori per iscriversi agli esami, e non si vede mai cosa ne è venuto fuori.

| Modulo | Filone | Causa su cui lavora |
| --- | --- | --- |
| 1. Mappa degli strumenti di partecipazione | eLegislation | tutte: si sa cosa esiste e chi decide cosa |
| 2. L'agenda del rappresentante | eParticipation | 1 e 2 |
| 3. Segnalazioni che non si perdono | eGovernment | 3 |
| 4. Quanto pesa il tuo voto alle elezioni studentesche | eParticipation | 1 |

**Caso di studio e dati.** L'Università di Udine, con Statuto, regolamenti, ordini del giorno ed esiti delle sedute pubblicati. Ogni modulo deve funzionare anche se i rappresentanti non lo adottano: con dati pubblici dell'ateneo e, dove servono, attività simulate. Se i rappresentanti di un dipartimento accettano di provarlo, è un'aggiunta, non un requisito.

**Formato comune.** Come per Civic Points, i moduli usano il formato descritto nella [sezione Formato comune dei dati](#my8cm8twyh8.52864): organi, rappresentanti, sedute, punti all'ordine del giorno con esito, posizioni dei rappresentanti, consultazioni, questionari, azioni, elezioni. I dati simulati in quel formato, e i dati veri delle elezioni 2025, sono nel repository materiali del corso.

## Partecipazione studentesca, modulo 1. Mappa degli strumenti di partecipazione

**Filone:** eLegislation.

**Obiettivo.** Estrarre dalle norme dell'ateneo tutti gli strumenti di partecipazione degli studenti e renderli comprensibili: quali organi hanno rappresentanti degli studenti, chi elegge chi, quanti seggi, per quanto tempo, con quali poteri, quali diritti di iniziativa, con quanto anticipo vanno convocate le sedute e inviati i documenti.

**Dati.** Statuto dell'Università di Udine, regolamento generale, regolamento elettorale, regolamenti degli organi e del consiglio degli studenti, regolamenti di dipartimento. Per il confronto, gli stessi documenti di altri due o tre atenei. È la stessa tecnica del progetto 5, applicata all'università.

**Cosa fa lo strumento**

1. Estrae dai documenti, con un modello linguistico, le regole in un formato fisso, ognuna collegata all'articolo da cui viene.
2. Costruisce un diagramma navigabile dell'ateneo: organi, rappresentanti, chi elegge chi, chi decide su cosa.
3. Per uno studente di un corso di studio, mostra i suoi rappresentanti a ogni livello e cosa può fare lui direttamente.
4. Confronta Udine con gli altri atenei: numero di rappresentanti in proporzione agli studenti, poteri, termini.

**Verifica a mano.** Lo studente estrae a mano le regole dallo Statuto di Udine e da un regolamento, e le confronta con quelle del modello.

**Domanda giuridica.** Autonomia universitaria (art. 33 Cost.) e rappresentanza: quanto contano davvero gli studenti negli organi che decidono, e quanto cambia da un ateneo all'altro? I termini di convocazione permettono ai rappresentanti di consultare chi rappresentano?

**Limiti per stare in una settimana.** Solo organi di ateneo e di un dipartimento; il confronto con al massimo tre atenei.

**Come si realizza.**

- **Server:** nessuno. Estrazione sul portatile, pagina statica con il diagramma.
- **Dati:** nessuno scraping; Statuto e regolamenti sono PDF con testo estraibile. Trappola: sul sito ci sono due Statuti, quello in vigore dal 2026 (tre studenti in Senato) e quello precedente (quattro); va usato il primo.
- **Modello linguistico:** serve, come nel progetto 5, per portare gli articoli in un formato fisso. I documenti sono pochi: in locale è sufficiente, con un servizio a pagamento costa centesimi.
- **Parte difficile:** le regole sparse fra Statuto, regolamento generale, regolamento elettorale e regolamenti degli organi, che rimandano l’uno all’altro. Il diagramma navigabile è codice semplice (per esempio Cytoscape.js o Mermaid).
- **Dove sta lo sforzo:** nella lettura dei regolamenti e nella verifica a mano. Il confronto con altri atenei costa soprattutto trovare i loro documenti.

## Partecipazione studentesca, modulo 2. L'agenda del rappresentante

**Filone:** eParticipation.

**Obiettivo.** Far sapere agli studenti, prima di ogni seduta, che cosa decideranno gli organi di ateneo su di loro, raccogliere il loro parere e mostrare dopo come ha votato il rappresentante e com'è finita.

**Dati.** Veri: gli ordini del giorno del Senato accademico con l'esito delle delibere, pubblicati in Amministrazione trasparente, e il calendario delle sedute. Simulati, nel repository materiali (cartella dati-simulati/studenti): pareri degli studenti, posizioni e motivazioni dei rappresentanti.

**Cosa fa lo strumento**

- Scarica gli ordini del giorno, ne estrae i punti e segnala quelli che riguardano gli studenti (didattica, tasse, servizi, regolamenti).
- Prima della seduta mostra i punti in arrivo; gli studenti danno un parere breve: favorevole, contrario, commento.
- Il rappresentante registra la sua posizione e la motivazione. Dopo la seduta lo strumento mette affiancati parere degli studenti, posizione del rappresentante ed esito ufficiale.
- Per ogni rappresentante, la pagina del mandato: quante consultazioni ha aperto, quante volte ha votato come chiedevano gli studenti.

**Verifica a mano.** Lo studente classifica a mano i punti di tre sedute vere (riguardano gli studenti o no) e confronta la sua classificazione con quella dello strumento.

**Domanda giuridica.** In una consultazione uno studente può criticare un corso o un docente, cioè chi poi lo valuta all'esame. Anonimato per proteggerlo, o identificazione per evitare abusi e voti doppi? Cosa può vedere il dipartimento? Lo studente deve proporre e motivare una soluzione. In più: il rappresentante è vincolato dal parere degli studenti? (Di regola no, per il divieto di mandato imperativo, ma va argomentato per gli organi universitari.)

**Limiti per stare in una settimana.** Solo il Senato accademico; pareri a scelta singola, senza dibattito.

**Come si realizza.**

- **Server:** piccolo, se gli studenti danno pareri veri; per l’esame basta la versione con i pareri simulati, e allora la pagina può essere statica.
- **Dati:** uno scraping leggero: i link ai PDF degli ordini del giorno stanno in una pagina del sito dell’ateneo, e il programma li raccoglie da lì. I PDF ci sono dal 2014 a luglio 2026 e hanno testo estraibile; quelli del 2026 raggruppano già i punti per area («Didattica», «Studenti»), con l’esito accanto a ogni punto.
- **Modello linguistico:** facoltativo. I titoli delle aree fanno già quasi tutta la classificazione; il modello serve per i punti dubbi e per un riassunto breve di ogni punto.
- **Parte difficile:** estrarre punti ed esiti dai PDF di anni diversi, che non hanno tutti la stessa forma. Il resto (pareri, posizioni, pagina del mandato) è codice semplice.
- **Dove sta lo sforzo:** nell’estrazione dai PDF e nella risposta alla domanda giuridica sull’anonimato.

## Partecipazione studentesca, modulo 3. Segnalazioni che non si perdono

**Filone:** eParticipation.

**Obiettivo.** Dare agli studenti di un corso di studio un posto dove segnalare un problema, sostenerlo e seguirlo fino a una risposta, così che le segnalazioni non finiscano in un questionario di cui nessuno vede l'esito.

**Dati.** Simulati, nel repository materiali: corsi, studenti, rappresentanti, segnalazioni e risposte. Come esempio di problemi veri si possono usare i report pubblici sull'opinione degli studenti di un corso.

**Cosa fa lo strumento**

- Lo studente apre una segnalazione (aule, orari, carico di studio, materiale didattico) o sostiene con un voto una segnalazione già aperta.
- Il rappresentante porta in consiglio di corso le segnalazioni più sostenute e ne registra l'esito.
- Ogni segnalazione ha uno stato visibile a tutti: aperta, portata in consiglio, risolta, respinta con motivazione.
- Il corso vede un riepilogo: quante segnalazioni, in quanto tempo arriva una risposta, quante restano senza risposta.

**Verifica a mano.** Lo studente segue a mano dieci segnalazioni simulate dall'apertura alla chiusura e controlla che stati, tempi e riepiloghi dello strumento siano giusti.

**Domanda giuridica.** Segnalare un problema di un corso può voler dire criticare un docente: segnalazioni anonime o firmate? Che cosa può vedere il docente interessato? Che obblighi ha l'ateneo di rispondere agli studenti e di rendere conto di quello che fa con i loro giudizi? I questionari obbligatori per iscriversi agli esami sono partecipazione o adempimento?

**Limiti per stare in una settimana.** Un solo corso di studio; niente notifiche via email.

**Come si realizza.**

- **Server:** piccolo, perché le segnalazioni e i sostegni vanno salvati: un hosting gratuito per piccole app Python con SQLite.
- **Dati:** simulati, nel repository (60 segnalazioni con stati e date).
- **Modello linguistico:** non serve.
- **Parte difficile:** nessuna dal lato tecnico: è un’applicazione web di tipo comune (utenti, stati, voti, riepiloghi). La difficoltà è nelle scelte su anonimato e visibilità.
- **Dove sta lo sforzo:** nelle regole di visibilità e nella domanda giuridica. È il modulo tecnicamente più semplice della famiglia.

## Partecipazione studentesca, modulo 4. Quanto pesa il tuo voto alle elezioni studentesche

**Filone:** eParticipation.

**Obiettivo.** Far vedere agli studenti, sui risultati veri, quanto poco serve per cambiare un rappresentante quando vota meno di uno studente su cinque.

**Dati.** Veri: risultati e affluenza delle elezioni studentesche 2025 dell'Università di Udine (PDF pubblici; per il Senato accademico 2742 schede su 14.534 aventi diritto) e il regolamento elettorale di ateneo, che stabilisce come i voti diventano seggi. I risultati degli organi di ateneo in tabella sono già nel repository materiali (dati-simulati/studenti/elezioni.json). Gli stessi PDF del 2025 contengono anche i risultati dei consigli di dipartimento e di corso di studio, un PDF a parte dà l’affluenza organo per organo (per esempio 43,56% nel consiglio di Ingegneria elettronica, 31,09% in quello di Ingegneria gestionale), e il decreto di nomina elenca tutti gli eletti. Le regole per dipartimenti e corsi di studio sono nel regolamento generale (artt. 10 e 11) e nel regolamento elettorale.

**Cosa fa lo strumento**

- Scrive come codice la regola del regolamento elettorale che trasforma i voti in seggi (metodo dei quozienti, cioè d'Hondt, art. 34; nessuna soglia di sbarramento), ogni passo collegato all'articolo da cui viene, e verifica di ottenere gli eletti ufficiali.
- Per ogni organo calcola quanti voti in più sarebbero bastati a una lista per prendere un seggio in più.
- Una pagina interattiva: lo studente sposta voti tra le liste o aggiunge votanti e vede come cambiano i seggi.
- Uno scenario sull'affluenza: se avesse votato il 30% o il 50% degli aventi diritto, quanti voti servirebbero per un seggio?

**Verifica a mano.** Lo studente rifà a mano il riparto di un organo applicando il regolamento elettorale e lo confronta con il codice e con gli eletti ufficiali.

**Domanda giuridica.** Il regolamento elettorale chiede che voti almeno un terzo degli aventi diritto, ma esclude da questa regola proprio le elezioni degli studenti (art. 2, c. 1). È giusto? Con un'affluenza sotto il 20% la rappresentanza è legittima, e che cosa succederebbe se il quorum valesse anche per gli studenti? Il voto è uguale per tutti gli studenti, o pesa diversamente da un organo all'altro?

**Limiti per stare in una settimana.** Le elezioni 2025, tutti gli organi: ateneo, dipartimenti, corsi di studio.

**Come si realizza.**

- **Server:** nessuno: pagina statica, i calcoli si fanno nel browser.
- **Dati:** già nel repository (voti, eletti ufficiali, fonti), nessuno scraping.
- **Modello linguistico:** non serve; solo l’estensione facoltativa (assistente sui programmi) lo usa, in locale o con un servizio a pagamento.
- **Parte difficile:** Estrarre dai PDF i risultati di tutti gli organi (decine di tabelle, liste e preferenze) e applicare a ciascuno la sua regola. Il metodo d’Hondt è poche righe e l’ho già verificato: riproduce gli eletti 2025 di Senato, Consiglio di amministrazione e ARDiS. Per dipartimenti e corsi di studio va controllato, organo per organo, che il codice ritrovi gli eletti del decreto di nomina.
- **Dove sta lo sforzo:** Nell’estrazione dai PDF, nella verifica sugli eletti di ogni organo e nella domanda giuridica sul quorum. Con i soli organi di ateneo il modulo sarebbe sotto la settimana; con tutti gli organi e l’affluenza per organo ci sta, e mostra dove un voto pesa di più (un consiglio di corso di studio con poche decine di votanti contro il Senato).

**Estensione facoltativa.** Se le liste hanno pubblicato i programmi: un assistente che risponde alle domande degli studenti solo citando i programmi, con il passo esatto, e che dice «il programma non ne parla» quando è così. In questo caso si aggiunge la domanda giuridica sull'art. 50 del regolamento europeo sull'IA e sulla parità di trattamento tra le liste. Lo strumento non deve consigliare per chi votare.

## Formato comune dei dati

I moduli di una famiglia si scambiano i dati con file JSON, uno per entità, tutti in UTF-8. Le date seguono il formato ISO 8601 (`2027-03-15T18:30:00+01:00`). Gli identificativi sono stringhe con un prefisso (`cit-0042`, `att-0137`). Le persone sono sempre indicate con uno pseudonimo, mai con nome e cognome. Un modulo può aggiungere campi propri, ma non può togliere o rinominare quelli elencati qui.

### Civic Points

| File | Campi | Note |
| --- | --- | --- |
| `comune.json` | `id`, `nome`, `codice_istat`, `popolazione`, `quartieri` (lista di `id`, `nome`) | Un solo comune. |
| `cittadini.json` | `id`, `quartiere_id`, `fascia_eta` (`14-17`, `18-24`, `25-34`, `35-49`, `50-64`, `65+`), `residente` (sì/no), `iscritto_il` | Nessun dato anagrafico: il legame con l'identità sta solo nel modulo 1. |
| `organizzatori.json` | `id`, `tipo` (`ente` o `associazione`), `nome`, `atto` (numero e data del patrocinio, oppure vuoto), `pacchetto_punti` | Il modulo 2 crea gli atti; gli altri moduli li leggono. |
| `attivita.json` | `id`, `organizzatore_id`, `titolo`, `categoria`, `inizio`, `durata_minuti`, `quartiere_id`, `punti`, `da_remoto` (sì/no) | Categorie: `ambiente`, `cultura`, `salute`, `sociale`, `sport`, `partecipazione`, `religione`, `politica`. |
| `presenze.json` | `id`, `cittadino_id`, `attivita_id`, `registrata_il`, `metodo` (`qr` o `manuale`) | Scritte dal modulo 1. |
| `movimenti.json` | `n` (progressivo), `quando`, `da`, `a`, `punti`, `causale` (`presenza`, `pacchetto`, `correzione`), `riferimento`, `hash_precedente` | Registro a sola aggiunta del modulo 2: ogni riga contiene l'impronta della precedente, così una modifica si vede. |
| `regole.json` | `versione`, `valide_dal`, `tetto_punti_annui`, `punti_max_attivita`, `somma_bilancio_euro`, `eta_minima_voto`, `regola_conteggio`, `fonti` (per ogni regola, articolo e comma) | Prodotto dal modulo 5; finché non c'è, lo fornisce il docente. |
| `votazione.json` | `anno`, `somma_euro`, `opere` (`id`, `titolo`, `costo_euro`, `quartiere_id`, `cup`), `schede` (`cittadino_id`, `opere_scelte`, `peso`) | Il modulo 4 la converte da e verso il formato di Pabulib. |

**Dati simulati per Civic Points.** Un comune di circa 10.000 abitanti con 6 quartieri. 800 cittadini iscritti, di cui 40 minorenni e 30 non residenti. 25 organizzatori: 3 uffici del comune, 18 associazioni con patrocinio, 4 senza. 300 attività in un anno. Circa 6.000 presenze, distribuite come nella realtà: il 60% dei cittadini partecipa una o due volte, il 10% più di 20 volte. Le categorie `religione` e `politica` hanno pochissime attività e pochi partecipanti, per mettere alla prova le soglie del modulo 3. Il file contiene apposta alcuni casi difettosi: una presenza registrata due volte, una presenza dopo la fine dell'attività, un'associazione che supera il suo pacchetto di punti, un cittadino oltre il tetto annuo.

### Partecipazione studentesca

| File | Campi | Note |
| --- | --- | --- |
| `organi.json` | `id`, `nome`, `livello` (`ateneo`, `dipartimento`, `corso`), `posti_studenti`, `mandato_anni`, `giorni_convocazione`, `giorni_invio_documenti`, `fonti` | Prodotto dal modulo 1 dai regolamenti veri. |
| `rappresentanti.json` | `id`, `organo_id`, `lista`, `dal`, `al` | Pseudonimi nei dati simulati. |
| `sedute.json` | `id`, `organo_id`, `data`, `convocata_il`, `documenti_inviati_il` | Le due date non sono pubbliche: vere solo se fornite, altrimenti simulate. |
| `punti.json` | `id`, `seduta_id`, `numero`, `titolo`, `tema`, `esito` (`approvata`, `non approvata`, `rinviata`, `comunicazione`) | Ricavabili dagli ordini del giorno con esito pubblicati da Uniud. |
| `posizioni.json` | `punto_id`, `rappresentante_id`, `intervento` (sì/no), `voto` (`favorevole`, `contrario`, `astenuto`, `assente`) | Simulate, salvo collaborazione dei rappresentanti. |
| `consultazioni.json` | `id`, `punto_id`, `aperta_il`, `chiusa_il`, `domanda`, `risultati` (per ogni opzione, numero di risposte) | Solo totali, nessuna risposta individuale: è la scelta di partenza, il modulo 2 può proporne un'altra motivandola. |
| `questionari.json` | `corso_id`, `anno`, `domanda`, `media`, `risposte` | Dai report pubblici per corso. |
| `azioni.json` | `id`, `corso_id`, `anno`, `problema`, `azione`, `documento`, `pagina` | Estratte dal modulo 3. |
| `elezioni.json` | `anno`, `organo_id`, `aventi_diritto`, `votanti`, `liste` (`nome`, `voti`, `seggi`) | Dai PDF dei risultati Uniud. |
| segnalazioni.json | id, corso\_id, categoria, testo, aperta\_il, sostegni, stato (aperta, portata in consiglio, risolta, respinta), portata\_in\_consiglio\_il, chiusa\_il, risposta | Modulo 3. Simulate: 60 segnalazioni di un corso, con pochi casi molto sostenuti e molti poco. |

**Dati simulati per la partecipazione studentesca.** Due organi di ateneo e un consiglio di dipartimento per due anni accademici, circa 40 sedute e 400 punti all'ordine del giorno. Le date di invio dei documenti sono distribuite in modo che circa un terzo delle sedute non rispetti i termini, per dare al modulo 2 qualcosa da misurare. Ordini del giorno ed esiti, dove possibile, si prendono da quelli veri; date, posizioni e consultazioni sono simulate.

## Cose da verificare prima di assegnare i progetti

- [x] Termini d'uso e licenza dei dati di Normattiva, e limiti allo scaricamento in blocco (progetti 1 e 2).
- [x] Che le versioni storiche degli articoli siano scaricabili dalle interfacce di Normattiva con la data di vigenza (progetto 2).
- [x] Copertura degli statuti dei comuni del FVG nella raccolta del Ministero dell'Interno (progetto 5).
- [x] Che l'interfaccia di ParteciPa restituisca date e numero di adesioni delle proposte dei processi conclusi (ex progetto 4, tolto).
- [x] Disponibilità degli ambienti di prova SPID e CIE per un uso da parte degli studenti (Civic Points, modulo 1).
- [x] Quali ordini del giorno, verbali e delibere degli organi dell'Università di Udine sono pubblicati, e con quale ritardo (studenti, modulo 2).
- [x] Quali risultati dei questionari e documenti di qualità sono pubblici (studenti, modulo 3).
- [x] Dati su affluenza e risultati delle elezioni studentesche degli ultimi turni (studenti, modulo 4).
- [x] Formato comune dei dati per Civic Points e per la partecipazione studentesca, con i dati simulati.

### Esito delle verifiche (13 dicembre 2026)

Il 13 dicembre ho ripetuto le verifiche scaricando dati veri dove il mio ambiente ci arrivava. La colonna «Esito» dice ogni volta se ho provato i dati o se ho solo letto pagine e documentazione.

| Voce | Esito | Conseguenza per i progetti |
| --- | --- | --- |
| Licenza Normattiva | CC BY 4.0 dal 1° gennaio 2026, secondo il [Forum Italia](https://forum.italia.it/t/i-dati-di-normattiva-sono-open-dal-1-gennaio-2026/48642) e uno [studio legale](https://www.studioagostinikasapoglu.com/it/insights/italian-legal-data-ecosystem-artificial-intelligence/). Confermato sulla [pagina ufficiale](https://dati.normattiva.it/Dati-disponibili): dal 1° gennaio 2026 CC BY 4.0 per gli atti in versione originaria, vigente a qualsiasi data e multivigente. Le [note legali](https://dati.normattiva.it/note-legali) aggiungono che i testi non sono ufficiali, che in caso di discordanza prevale la Gazzetta Ufficiale e che chi li riproduce deve citare la fonte e il carattere non autentico. Il [manuale delle API](https://dati.normattiva.it/assets/come_fare_per/API_Normattiva_OpenData.pdf) non fissa limiti di frequenza né registrazione; la ricerca degli atti aggiornati ha due tetti: 12 mesi di intervallo e 7000 atti. | Progetti 1 e 2 fattibili; citare la fonte come chiede la licenza. |
| Versioni storiche (progetto 2) | Sì, documentato: l'endpoint del dettaglio per URN accetta `@originale` o `!vig=aaaa-mm-gg` per il testo vigente a una data. Provato il 13 dicembre: l'interfaccia risponde (elenco dei formati di esportazione) e il portale restituisce l'art. 2 della l. 241/1990 vigente al 1° gennaio 2005, con le date di vigenza (dal 2-9-1990 al 7-3-2005). La chiamata di dettaglio per URN vuole una richiesta POST, che dal mio ambiente non ho potuto fare. | Progetto 2 fattibile; resta da provare la chiamata POST, pochi minuti per chi ha un terminale. |
| Statuti FVG (progetto 5) | Molti statuti dei comuni friulani sono nella raccolta del Ministero, ma spesso in versioni vecchie (molti caricati nel 2003-2004). Le modifiche successive passano dal BUR e dal sito Autonomie locali della Regione. Provato: scaricati cinque statuti della provincia di Udine (Buja, Codroipo, Colloredo di Monte Albano, Pradamano, Udine); sono PDF con testo estraibile e tutti hanno articoli sulle petizioni, ma in uno i titoli escono come caratteri illeggibili. Lo statuto di Udine nella raccolta è del 2001, mentre la Regione pubblica modifiche del 2021. | Progetto 5 fattibile, ma va verificato per ogni comune che lo statuto sia quello vigente. Meglio dichiararlo come limite. |
| ParteciPa (ex progetto 4, tolto) | L'interfaccia espone per ogni proposta `publishedAt`, `voteCount`, `endorsementsCount`, `state`, `answer` ([documentazione](https://partecipa.gov.it/api/docs/object/proposal/)). Non c'è la data dei singoli voti: solo i totali finali. Provato con interrogazioni vere il 13 dicembre: quasi tutti i processi sono questionari o commenti, le proposte votate sono pochissime. Il massimo di voti su una proposta è 1820 nel Premio competenze digitali (un concorso), 61 nella Strategia nazionale per le competenze digitali, 60 nel Piano nazionale per la famiglia; negli altri processi 0 o 1. | Su ParteciPa i dati non bastano: il progetto è stato tolto dal catalogo il 13 dicembre. |
| SPID e CIE (Civic Points, modulo 1) | SPID sì: [ambiente demo pubblico](https://demo.spid.gov.it) con utenti di prova, oppure [spid-saml-check](https://github.com/italia/spid-saml-check) in locale con Docker. CIE no: l'ambiente di pre-produzione è riservato ai servizi federati tramite il portale del Ministero. | Modulo 1 solo con SPID. |
| Organi Uniud (studenti, modulo 2) | In Amministrazione trasparente Uniud pubblica gli ordini del giorno con l'esito delle delibere del Senato accademico (per esempio [12 dicembre 2023](https://www.uniud.it/it/ateneo-uniud/ateneo-uniud/amministrazione-trasparente/provvedimenti/organi-di-indirizzo-politico/senato-accademico-2023-ii-semestre/05_12-dicembre-2023.pdf)). Non ho trovato verbali completi, date di convocazione né date di invio dei documenti. | Con i dati pubblici si ricostruisce solo «punto all'ordine del giorno, poi esito». La misura del rispetto dei termini e le posizioni dei rappresentanti richiedono dati interni o la collaborazione dei rappresentanti. |
| Questionari Uniud (studenti, modulo 3) | Pubblici: la relazione annuale del [Nucleo di valutazione](https://nuva.uniud.it/documenti) con la sezione sull'opinione degli studenti, e i report per corso nella pagina «Qualità della formazione» di ogni corso. Non ho trovato online le relazioni delle commissioni paritetiche né i riesami. | Modulo 3 fattibile in parte con dati pubblici; per paritetiche e riesami serve sapere se l'ateneo li può dare agli studenti. |
| Elezioni studentesche (studenti, modulo 4) | Pubblici, in PDF: [risultati 2025](https://www.uniud.it/it/ateneo-uniud/elezioni-uniud/uniud-elezioni-studentesche/documenti-elezioni-studentesche-2025/risultati-elezioni.pdf) e [affluenza per organo](https://www.uniud.it/it/ateneo-uniud/elezioni-uniud/uniud-elezioni-studentesche/documenti-elezioni-studentesche-2025/turnout_15-05-2025_14-06-18.pdf). Per il Senato accademico 2742 schede su 14534 aventi diritto, circa il 19%. | Modulo 4 fattibile; i dati vanno estratti dai PDF. |
| Formato comune dei dati | Scritto nella sezione «Formato comune dei dati», con le regole per i dati simulati. | File generati e pubblicati nel repository materiali, cartella dati-simulati. |
| OpenCUP e ANAC (progetto 3) | OpenCUP: dati completi scaricabili in zip (progetti 1,7 GB, anche divisi per area, per esempio Nord-Est), CSV con separatore «\|», licenza CC BY, aggiornati al 1° dicembre 2026. Le interfacce (API) richiedono credenziali (client id e secret). ANAC: il dataset «cup» collega gare (CIG) e CUP, in CSV e JSON, aggiornato il 3 dicembre 2026, licenza CC BY-SA 4.0. Ho visto le pagine e l'elenco dei file, ma non li ho scaricati: il mio ambiente non raggiunge ANAC e il file dei progetti è troppo grande. | Progetto 3 fattibile scaricando i file, senza API. La licenza CC BY-SA obbliga a ridistribuire con la stessa licenza i dati derivati da ANAC. OpenCUP non dice a che punto è un'opera: le fasi vengono dai dati ANAC. |
| Risultati elettorali e popolazione (progetto 6) | Scaricati e usati: i risultati delle europee 2024 per comune (Eligendo, CSV) e il file dei fuori sede. Rifacendo il riparto nazionale (quoziente intero e resti più alti, soglia del 4%) ottengo FdI 25, PD 20, FI 9 (contando la SVP collegata), contro i 24, 21 e 9 ufficiali. Mancano i voti degli italiani negli altri paesi UE: con le percentuali nazionali ufficiali i seggi tornano esattamente (vedi la seconda verifica). ISTAT: popolazione per età singola fino al singolo comune, anni 2019-2026, scaricabile. Non esiste un dato ufficiale sull'affluenza per età. | Progetto 6 fattibile, e far tornare i seggi ufficiali è già un problema vero, buono per la verifica a mano. Lo scenario sui giovani deve dichiarare un'ipotesi sull'affluenza per età. |
| Norma per OpenFisca (progetto 4) | Candidato concreto: Carta famiglia e Dote famiglia del FVG (l.r. 22/2021, artt. 6 e 7; regolamento DPReg 22 giugno 2022, n. 075/Pres., modificato nel 2025), con i testi su Lexview. Soglia ISEE di 35.000 euro; gli importi sono fissati ogni anno con delibera di Giunta. | Progetto 4 fattibile; gli importi vanno presi dalla delibera dell'anno scelto. |
| Regolamento sul patrocinio (Civic Points, modulo 2) | Il Comune di Udine pubblica il regolamento per la concessione del patrocinio: decide il Sindaco, con il parere dell'assessore competente; il diniego va motivato. | Modulo 2 fattibile con un regolamento vero. |
| Pabulib (Civic Points, modulo 4) | Il sito oggi conta 2338 votazioni (non «oltre 650»), scaricabili una per una o tutte insieme, con tipi di voto diversi (approvazione, cumulativo, ordinale). La pagina non indica la licenza. | Numero corretto nella scheda. Prima di ridistribuire i file va trovata la licenza. |
| Norme Uniud (studenti, modulo 1) | Pubblici: Statuto in vigore dal 1° gennaio 2026, Regolamento generale di ateneo approvato dal Senato accademico il 21 aprile 2026, regolamento elettorale, regolamento del Senato accademico. Non ho cercato i regolamenti di dipartimento. | Modulo 1 fattibile; usare lo Statuto 2026, non quello del 2016. |

### Seconda verifica: i passi che deve fare lo studente (13 dicembre)

Per ogni progetto ho rifatto i primi passi che toccherebbero allo studente. Tra parentesi c'è come l'ho verificato.

**Progetto 1, grafo delle leggi.**

- I rinvii ci sono davvero come link con URN, fino al comma: nell'art. 24 della l. 241/1990 ci sono link a «art17-com2» della l. 400/1988 (aperto sul portale).
- Il rinvio interno «dal regolamento di cui al comma 6» non è un link: i rinvii mancanti esistono, come la scheda prevede.
- Le collezioni già pronte si scaricano senza registrazione (elenco letto dall'interfaccia): Codici 40 atti, Decreti legislativi 2940, DPR 47765, Testi unici 257. Non c'è una collezione delle leggi ordinarie, ma non serve. La ricerca avanzata di dati.normattiva.it trova un atto per numero e anno (provata con la l. 241/1990) e dà il suo indirizzo ELI su normattiva.it. Da lì il testo in Akoma Ntoso a una data qualsiasi si scarica con una normale richiesta (do/atto/caricaAKN con dataGU, codice redazionale e dataVigenza), basta conservare il cookie di sessione. Provato dal terminale: la l. 241/1990 vigente oggi ha 51 articoli, 215 commi e 112 rinvii già marcati con il loro URN fino al comma. Il server a volte chiude la connessione: servono nuovi tentativi e la cache su disco.

**Progetto 2, modifiche automatiche.**

- Il portale dà il testo vigente a una data e le date di inizio e fine vigenza di ogni articolo (provato).
- Provata fino in fondo una modifica vera: l'art. 1, c. 38, della l. 190/2012 aggiunge un periodo all'art. 2, c. 1, della l. 241/1990. Ho scaricato in Akoma Ntoso la l. 190/2012 e l'art. 2 vigente il 27 e il 29 novembre 2012; una regola di poche righe riconosce la formula («al comma 1 è aggiunto, in fine, il seguente periodo: «…»»), applica la modifica e ottiene un testo identico a quello di Normattiva, tolte le doppie parentesi con cui Normattiva marca il testo nuovo. Un dettaglio che gli studenti incontreranno: il punto finale sta fuori dalle virgolette. Il testo vigente contiene anche le note «AGGIORNAMENTO» con i link agli atti che modificano.

**Progetto 3, opere pubbliche.**

- Scaricato davvero il file OpenCUP del Nord-Est: 898 MB compressi, 12 GB di CSV in sei pezzi. Il server ha interrotto il primo scaricamento a 254 MB e non permette di riprendere: va riscaricato da capo.
- Estratte le opere del Comune di Udine (natura «lavori pubblici»): 1659 CUP, di cui 347 decisi dal 2021, per 217 milioni di euro.
- I campi utili ci sono (anno di decisione, stato attivo o chiuso, costo, finanziamento, comune, indirizzo), ma mancano le coordinate. In 162 casi su 347 l'indirizzo è «territorio comunale» o simile: la mappa può mostrare poco più di metà delle opere.
- ANAC: il file che collega CUP e gare pesa 202 MB compressi, il dataset sugli stati di avanzamento esiste, l'interfaccia non permette ricerche (solo file interi).
- OpenCoesione rifiuta gli accessi dall'estero e non l'ho potuto provare. Dall'Italia dovrebbe funzionare, con un limite di 12 richieste al minuto senza account.
- Conseguenza: in una settimana lo studente rischia di passare due giorni sui dati. Per questo l'estratto OpenCUP dei lavori pubblici di tutti i comuni del FVG è già nel repository materiali (cartella dati-opere: 56.077 CUP di 217 comuni, con lo script che lo produce). Nella stessa cartella c'è anche il collegamento con le gare: le coppie CIG-CUP di ANAC per quelle opere (102.806 coppie). Il 56% delle opere ha almeno una gara; per quelle decise nel 2026 solo il 27%, perché la gara non c'è ancora. Il file ANAC contiene solo i due codici: importi, date e aggiudicatari stanno in altri dataset ANAC, da collegare con il CIG. Attenzione: il portale ANAC rifiuta le richieste dei programmi («Request Rejected»), i file si scaricano a mano dal browser.

**Progetto 4, norma come codice.**

- OpenFisca si installa con pip (provato).
- La Dote famiglia FVG è un buon caso: requisiti nel regolamento (Carta famiglia valida, ISEE fino a 35.000 euro, figli minori), importi nella delibera dell'anno. Per il 2025: 500 euro per figlio minore, più 100 euro forfettari per figlio, più 100 euro se c'è una persona con disabilità (DGR 353/2025, citata in atti comunali). Per il 2026 la Regione ha riaperto le domande dal 1° marzo al 31 maggio 2026 e gli importi riportati sono gli stessi (500 euro per figlio più 100); il numero della delibera 2026 non l'ho trovato, lo studente lo prende dalla pagina della Regione.

**Progetto 5, statuti comunali.**

- Scaricati cinque statuti: testo estraibile, articoli su petizioni e referendum in tutti, il Consiglio comunale dei ragazzi solo a Codroipo.
- Problema serio: gli statuti spesso rinviano a un regolamento sulla partecipazione per firme, procedura e forme. Per esempio Pradamano (art. 67) fissa i 60 giorni per l'esame della petizione ma rinvia al regolamento per la procedura. Quei regolamenti non sono nella raccolta del Ministero e vanno cercati comune per comune. La procedura guidata per scrivere una petizione non si può fare dal solo statuto.

**Progetto 6, quanto pesa il mio voto.**

- Riparto rifatto: con le percentuali ufficiali nazionali (sito del Parlamento europeo) quoziente intero e resti più alti danno esattamente i seggi ufficiali (FdI 24, PD 21, M5S 8, FI 8 più 1 alla SVP collegata, Lega 8, AVS 6). Con i file per comune no (FdI 25, PD 20): mancano i voti degli italiani residenti negli altri paesi UE. Il resto di FdI e quello di PD distano pochissimo, ed è un ottimo esempio di quanto pesano pochi voti.
- Le percentuali dei file differiscono di poco da quelle ufficiali del Parlamento europeo (FdI 28,81% contro 28,75%, PD 24,09% contro 24,11%): mancano dei voti.
- Il riferimento giusto è il verbale dell'Ufficio elettorale nazionale, con le cifre elettorali nazionali. Da quel verbale risulta anche un passaggio non banale: un seggio in eccedenza al M5S in una circoscrizione e uno in difetto al PD. Restare al riparto nazionale tiene il progetto in una settimana.

**Civic Points, modulo 1.**

- L'ambiente demo SPID è attivo: si scarica il metadata dell'IdP e si registra quello del proprio Service Provider. Lo strumento spid-saml-check è mantenuto (ultimo aggiornamento agosto 2026).
- Non ho provato un accesso completo. Scrivere da zero un Service Provider SAML è lungo: va detto agli studenti di partire da una libreria esistente (spid-django, spid-express).

**Civic Points, modulo 2.**

- Il regolamento di Udine (modificato nel 2021) è pieno di regole utili: domanda almeno 30 giorni prima, decisione entro 30 giorni (45 se decide la Giunta), termini sospesi per le integrazioni, diniego motivato.
- Però dice che il patrocinio è simbolico e non oneroso. Un pacchetto di punti che poi pesa nel voto sul bilancio va oltre il regolamento: è una buona domanda giuridica, ma lo studente deve saperlo dall'inizio.

**Civic Points, modulo 4.**

- I file di Pabulib si scaricano anche da GitHub (repository pabulib/pabulib\_files, 2342 file), senza licenza dichiarata.
- pabutools 1.2.3 non parte con la versione attuale di PuLP (4.3.1): bisogna installare «pulp<3» (provato).
- Su Wieliczka 2023 (Zielony Milion) il metodo delle quote uguali di base sceglie 21 progetti, quelli ufficiali sono 30. Con il completamento per aumento di budget se ne ottengono 31, ancora con tre differenze. Il file dichiara la variante usata («equalshares/add1-comparison»). Risolto: con l'utilità pari al costo e il budget di ogni votante aumentato di 1 zloty alla volta finché il risultato sta nel budget (in pabutools: exhaustion\_by\_budget\_increase con budget\_step pari al numero dei votanti ed exhaustive\_stop=False) escono esattamente i 30 progetti ufficiali, per 995.079 zloty. Il calcolo dura circa tre minuti. Fermandosi al primo risultato che esaurisce il budget (l'impostazione predefinita) se ne ottengono 31, con tre differenze: l'errore che uno studente farebbe per primo, e un buon esercizio.

**Civic Points, modulo 5.**

- Catala non si installa con pip o npm: richiede l'ambiente OCaml (opam). In una settimana è meglio OpenFisca o un formato YAML con schema.

**Civic Points per i giovani.**

- In Pabulib ci sono poche votazioni di giovani (Chicago, Long Beach, una scuola di Central Falls, progetti scolastici di Białystok), nessuna italiana.

**Partecipazione studentesca.**

- Modulo 1: Statuto in vigore dal 1° gennaio 2026 letto: tre studenti in Senato (art. 11, c. 2, lett. g), due in Consiglio di amministrazione (art. 14, c. 2, lett. d), mandato biennale rinnovabile una volta (art. 60), Consiglio studentesco con pareri obbligatori su regolamenti e contribuzioni (art. 25), paritetiche da due a cinque studenti (art. 40). I numeri coincidono con gli eletti 2025. Attenzione: sul sito c'è anche lo Statuto in vigore fino al 2015 (quattro studenti in Senato), da non confondere.
- Modulo 2: gli ordini del giorno con esito del Senato accademico ci sono anche per il 2024, il 2025 e il 2026 (otto sedute fino al 28 luglio 2026; aggiornamento semestrale). Il PDF del 26 maggio 2026 ha testo estraibile, punti già raggruppati per area («Didattica», «Studenti») ed esito per ogni punto; fra i punti, gli esiti della rilevazione delle opinioni degli studenti e le tasse 2026/27. Sono pubblici anche i calendari 2026 delle sedute, con le scadenze per presentare le proposte di delibera agli uffici (non la data di invio ai componenti).
- Modulo 3 (riscritto come bacheca delle segnalazioni): non dipende più dai report; i dati simulati (60 segnalazioni) sono nel repository. Per chi vuole un esempio vero: i report per corso sull'opinione degli studenti sono PDF con grafici. Quelli che ho visto arrivano al 2019: non ho verificato gli anni recenti, né se i numeri si estraggono dal testo o solo dai grafici.
- Modulo 4 (riscritto): provato fino in fondo. Il regolamento elettorale (2021) usa il metodo dei quozienti senza soglie (art. 34, c. 2) e chiede un terzo di votanti tranne che per gli studenti (art. 2, c. 1). Applicato ai voti 2025, il metodo dà esattamente i seggi proclamati per Senato (NEXT 2, UDU 1), Consiglio di amministrazione (1 e 1) e comitato ARDiS (NEXT 2, UDU 1), e gli eletti sono i primi per preferenze di ogni lista. Per cambiare un seggio bastavano 271 voti spostati da NEXT a UDU nel Senato, 143 da UDU a NEXT nel Consiglio di amministrazione, 256 da NEXT a UDU in ARDiS. Voti, preferenze degli eletti e fonti sono nel repository (dati-simulati/studenti/elezioni.json).

**Cosa resta da controllare a te prima di assegnare.**

- Progetto 3: gli estratti OpenCUP e ANAC ci sono; resta da decidere se preparare anche importi e date delle gare o lasciarli allo studente.
- Progetto 5: se un gruppo di comuni pubblica i regolamenti sulla partecipazione; altrimenti togliere la procedura guidata.
- Progetto 1: niente, la strada del testo Akoma Ntoso su normattiva.it è provata.
- Partecipazione studentesca: niente di bloccante; gli ordini del giorno 2024-2026 ci sono.

## Fonti

- P. Coppola, *Civic Points*, iCities 2019: la descrizione completa del sistema, da usare come riferimento per i moduli. [PDF del paper](https://drive.google.com/file/d/1OxMlfanBqQj2noQcg7DoCpmZiY2Gq-Qk/view?usp=drivesdk).
  - P. Coppola, F. Costantini, G. Franco, [Participative Decision-Making and Gamification: The Case of «Civic Points»](https://jusletter-it.weblaw.ch/en/issues/2020/IRIS/1-13_participative_d_cb150d3c69.html), Jusletter IT, IRIS 2020: descrive il sistema solo in breve, ma è utile per le questioni giuridiche (GDPR, art. 22, DPIA) ([PDF sul repository Uniud](https://air.uniud.it/retrieve/e27ce0c7-99de-055e-e053-6605fe0a7873/1-13_Participative-Decision-Making-and-Gamification.pdf)).
- [Normattiva, interfacce open data](https://dati.normattiva.it/assets/come_fare_per/API_Normattiva_OpenData.pdf)
- [OpenCUP, dati aperti](https://www.opencup.gov.it/portale/web/opencup/opendata)
- [ANAC, dati aperti dei contratti pubblici](https://dati.anticorruzione.it/opendata/ocds_it)
- [ParteciPa, documentazione dell'interfaccia](https://partecipa.gov.it/api)
- [Sorting Methods for Online Deliberation, 2026](https://arxiv.org/abs/2602.23168)
- [Faliszewski et al., Participatory Budgeting: Data, Tools and Analysis, IJCAI 2023](https://www.ijcai.org/proceedings/2023/297) (Pabulib e pabutools)
- [Pabulib](http://pabulib.org)
- [OpenFisca](https://openfisca.org/en/)
- [Catala](https://github.com/CatalaLang/catala)
- [Ministero dell'Interno, raccolta degli statuti comunali](https://dait.interno.gov.it)
