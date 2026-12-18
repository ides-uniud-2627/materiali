# IDeS 2026-27 — Progetti d'esame

Informatica, Diritto e Società · Prof. Paolo Coppola

## Regole comuni a tutti i progetti

Ogni progetto vale circa una settimana di lavoro (30–40 ore) di uno studente medio della laurea magistrale che scrive il codice con l'IA. La responsabilità del risultato finale è comunque solo dello studente. Ogni progetto è aperto a migliorie: lo studente può aggiungere funzionalità che la scheda non chiede, spiegando nella relazione perché.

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
## Elenco dei progetti

I progetti sono 16, ciascuno da una settimana: 6 autonomi e due famiglie di moduli, Civic Points (cinque moduli più una variante per i giovani) e Partecipazione studentesca all'università (quattro moduli). I moduli di una famiglia sono progetti separati, ma usano un formato comune dei dati, descritto alla fine, così si possono montare insieme.

| Progetto | Filone | Dati |
| --- | --- | --- |
| 1. Grafo delle leggi italiane | eLegislation | Normattiva |
| 2. Modifiche alle leggi applicate in automatico | eLegislation | Normattiva |
| 3. Opere pubbliche dei comuni | eGovernment | OpenCUP, ANAC, OpenCoesione |
| 4. Norma regionale come codice | eLegislation, eGovernment | testo di un beneficio, OpenFisca |
| 5. Diritti di partecipazione nel comune | eParticipation, eLegislation | statuti comunali |
| 6. Quanto pesa il mio voto | eLegislation | risultati elettorali ufficiali |
| Civic Points 1. Identità digitale e presenze | eGovernment | ambiente di prova SPID |
| Civic Points 2. Patrocinio digitale | eGovernment | regolamento comunale reale |
| Civic Points 3. Cittadini attivi | eGovernment, eParticipation | dati simulati |
| Civic Points 4. Bilancio partecipativo pesato | eParticipation | Pabulib |
| Civic Points 5. Regolamento come codice | eLegislation | regolamenti comunali reali |
| Civic Points per i giovani (variante) | eParticipation, eGovernment | come il modulo scelto |
| Studenti 1. Mappa degli strumenti | eLegislation | Statuto e regolamenti di ateneo |
| Studenti 2. Agenda del rappresentante | eParticipation | ordini del giorno ed esiti del Senato, dati simulati |
| Studenti 3. Segnalazioni | eParticipation | dati simulati |
| Studenti 4. Quanto pesa il tuo voto | eParticipation | risultati delle elezioni studentesche |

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
- **Dati:** nessuno scraping di pagine HTML. Il testo XML si scarica con la funzione di esportazione di Normattiva: serve conservare il cookie di sessione e riprovare quando il server chiude la connessione. 200 leggi, con un secondo di pausa, sono una decina di minuti.
- **Modello linguistico:** poco e facoltativo nella sostanza, perché i rinvii sono già marcati. Sulla l. 241/1990, 8 commi su 215 hanno indizi di rinvio senza un rinvio marcato vicino: su 200 leggi sono qualche centinaio di domande brevi. In locale (ollama, modello da 7–8 miliardi di parametri) meno di un’ora, gratis; con un servizio a pagamento pochi centesimi.
- **Parte difficile:** la visualizzazione con lo zoom a livelli. Scritta da zero costa mezza settimana; con l’estensione [cytoscape-expand-collapse](https://github.com/iVis-at-Bilkent/cytoscape.js-expand-collapse), che apre e chiude i nodi contenuti e fonde gli archi quando si chiude, circa un giorno. Il resto (lettura dell’XML, regole sulle formule, analisi con networkx) è codice semplice.
- **Dove concentrare il tempo:** non nel numero delle leggi (il codice è lo stesso per 50 o 500; il tetto di 200 serve a non caricare il server di Normattiva), ma nel numero delle analisi, ognuna con la sua spiegazione giuridica, e nella verifica a mano. Obbligatorie quattro analisi: centralità, rinvii a norme abrogate, età dei rinvii, rinvii mancati; facoltative componenti, cicli, composizione degli atti.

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
- **Parte difficile:** riconoscere le formule («al comma 1, le parole «…» sono sostituite dalle seguenti: «…»», «è aggiunto, in fine, il seguente periodo», «dopo l’articolo 5 è inserito il seguente: «5-bis…»») e trovare il punto esatto da modificare. È il cuore del progetto: codice di media difficoltà, fatto di molte regole piccole. Un caso per cominciare: l’art. 1, c. 38, della l. 190/2012, che aggiunge un periodo all’art. 2, c. 1, della l. 241/1990; per la formula più semplice bastano poche righe.
- **Due trappole.** La data in cui confrontare: di regola la modifica entra in vigore il quindicesimo giorno dopo la pubblicazione, ma molti atti fissano un’altra data. E se nello stesso giorno più atti modificano lo stesso articolo, il testo di Normattiva le contiene tutte: quel confronto non è valido e il caso va segnato come tale.
- **Dove concentrare il tempo:** nella varietà delle formule, non nel numero delle modifiche. Una volta scritte le regole, 50 o 300 modifiche costano lo stesso; il numero conta solo per i casi con differenze da guardare a mano, che restano almeno 30. Conviene prendere tutte le modifiche di una legge recente e dichiarare «non applicabili» le formule che lo studente non ha coperto: anche quella è una misura.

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
- **Dove concentrare il tempo:** nel collegare i dati e nella verifica a mano sulle dieci opere, che si fa fuori dai dati (delibere, albo pretorio, cantiere). Il numero dei comuni non conta.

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
- **Dove concentrare il tempo:** nei casi di prova e nell’elenco delle ambiguità, che sono il risultato vero. Un solo beneficio è giusto: aggiungerne un secondo raddoppia le ambiguità da documentare, non il codice.


## Civic Points: quadro comune

Civic Points è un sistema per incoraggiare la partecipazione civica, descritto in P. Coppola, *Civic Points* (iCities 2019). I cittadini ricevono punti per attività di valore civico svolte nel loro territorio (camminate organizzate dal comune, conferenze, mostre, volontariato). Gli enti stabiliscono il valore civico delle attività e possono concedere a soggetti terzi, come le associazioni patrocinate, la possibilità di assegnare punti. A fine anno i punti si trasformano in una somma del bilancio comunale, che i cittadini destinano con un bilancio partecipativo in cui il voto è pesato dai punti raccolti. Il premio non è privato ma collettivo: è potere di decidere per la comunità.

Il sistema è diviso in cinque moduli, ognuno un progetto da una settimana. Ogni modulo funziona da solo con dati simulati e, a fine corso, i moduli si possono montare insieme.

| Modulo | Filone | Cosa produce |
| --- | --- | --- |
| 1. Accesso con identità digitale | eGovernment | identificazione del cittadino e registrazione delle presenze |
| 2. Il patrocinio digitale | eGovernment | procedimento di concessione del patrocinio e dei punti |
| 3. Cittadini attivi | eGovernment, eParticipation | individuazione e invito dei cittadini attivi, statistiche aperte |
| 4. Bilancio partecipativo pesato | eParticipation | tutto il processo: proposte, valutazione tecnica, voto pesato dai punti, conteggio, realizzazione |
| 5. Il regolamento comunale come codice | eLegislation | regolamento in articoli e regole eseguibili lette dagli altri moduli |

**Formato comune dei dati.** I moduli si scambiano i dati nel formato descritto alla fine di questo documento; nel repository materiali c'è un insieme di dati simulati realistici (eventi piccoli e grandi, cittadini molto e poco attivi, associazioni con e senza patrocinio). Le entità minime sono:

- **Cittadino:** identificativo pseudonimo, comune di residenza, fascia d'età.
- **Organizzatore:** ente o associazione, con l'atto che lo autorizza ad assegnare punti.
- **Attività:** organizzatore, categoria (ambiente, cultura, salute…), data, luogo, punti previsti.
- **Presenza:** cittadino, attività, momento della registrazione.
- **Movimento di punti:** chi assegna, a chi, quanti, per quale attività o atto.
- **Votazione:** opere candidate con il loro costo, somma disponibile, voti espressi.

**Una differenza rispetto al paper.** Il bilancio di previsione si approva prima che si sappia quanti punti saranno raccolti. Non può quindi esserci un tasso di cambio fisso tra punti ed euro: serve una somma fissata prima nel bilancio, da distribuire in proporzione ai punti.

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
- **Dove concentrare il tempo:** due giorni pieni per SPID, il resto per le presenze e l’analisi degli imbrogli.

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
6. Ogni domanda ha il suo fascicolo informatico (art. 41 CAD): l'associazione lo consulta online e vede lo stato del procedimento, il responsabile con il suo recapito, i documenti, e da lì esercita i diritti di partecipazione della l. 241/1990 (art. 10). Il fascicolo può avere parti riservate all'ufficio.
7. Alla fine del procedimento l'associazione valuta il servizio: qualità, fruibilità, accessibilità, tempestività (art. 7, c. 3, CAD). Il comune pubblica i risultati e le statistiche di utilizzo.

**Verifica a mano.** Lo studente confronta ogni passo del flusso con il regolamento reale da cui è partito, con la l. 241/1990 e con gli artt. 7 e 41 del CAD, e segnala ogni punto in cui il sistema impone una regola che il regolamento non prevede, o ne trascura una.

**Domanda giuridica.** Che atto amministrativo è la concessione di punti a un'associazione? Chi è il responsabile del procedimento, quali termini valgono, cosa va pubblicato in amministrazione trasparente? Un'associazione esclusa come può contestare il diniego?

**Limiti per stare in una settimana.** Un solo tipo di domanda; nessuna firma digitale reale; pagamenti e marche da bollo esclusi.

**Come si realizza.**

- **Server:** sì, piccolo: un’applicazione web con utenti di due tipi (associazione e ufficio) e un database. Basta un hosting gratuito per piccole app Python, con SQLite.
- **Dati:** nessuno scraping. Il regolamento sul patrocinio del Comune di Udine (domanda almeno 30 giorni prima, decisione entro 30 giorni, 45 se decide la Giunta, sospensione per le integrazioni) è un buon modello.
- **Modello linguistico:** non serve.
- **Parte difficile:** i termini del procedimento (scadenze, sospensioni, integrazioni) scritti come stati e regole, e il registro dei punti a sola aggiunta: ogni movimento contiene l’impronta (hash) del precedente, così una modifica si vede. Codice di media difficoltà, di tipo molto comune.
- **Dove concentrare il tempo:** nel confronto passo per passo con il regolamento e con la l. 241/1990, che è il risultato vero.

## Civic Points, modulo 3. I cittadini attivi: trovarli e coinvolgerli

**Filone:** eGovernment ed eParticipation.

**Obiettivo.** Il comune vuole sapere chi sono i cittadini attivi per coinvolgerli in altre attività, come prevede il paper. Il modulo costruisce questo strumento: il comune individua i gruppi di cittadini attivi e li invita, rispettando la protezione dei dati.

**Dati.** Presenze e movimenti di punti simulati nel formato comune, con una distribuzione realistica (quartieri piccoli e grandi, categorie frequentate da pochissime persone).

**Cosa fa lo strumento**

1. Individua i cittadini attivi con criteri dichiarati: categoria delle attività frequentate, quartiere, fascia d'età, frequenza recente.
2. L’ufficio prepara un invito a una nuova attività e sceglie il gruppo a cui mandarlo. Lo strumento lo recapita ai cittadini del gruppo che hanno accettato di essere contattati. Che cosa vede l’ufficio dei singoli (nomi, recapiti, solo il numero dei destinatari) è una scelta che lo studente motiva.
3. Il cittadino vede perché è stato invitato, quali suoi dati sono stati usati, e può rifiutare gli inviti futuri, tutti o per categoria.
4. Il comune pubblica come dati aperti statistiche aggregate sulla partecipazione, con soglie minime perché nessuna persona sia riconoscibile.

**Verifica a mano.** Lo studente sceglie cinque cittadini simulati con comportamenti insoliti e controlla a mano se sono stati inclusi o esclusi a ragione dai gruppi, e che cosa l’ufficio ha potuto vedere di loro.

**Domanda giuridica.** Individuare i cittadini attivi è una profilazione (art. 4, n. 4, GDPR)? Su quale base giuridica: consenso o compito di interesse pubblico (art. 6)? Chi si è iscritto per raccogliere punti può essere contattato per altro (limitazione della finalità, art. 5)? La partecipazione ad alcune attività (un incontro di una comunità religiosa, un'iniziativa di un partito) rivela dati particolari (art. 9): possono servire a scegliere chi invitare? Il modulo comprende una valutazione d'impatto sulla protezione dei dati (DPIA, art. 35).

**Limiti per stare in una settimana.** Inviti solo dentro l’applicazione, niente email o SMS; criteri di selezione predefiniti.

**Estensione facoltativa.** Misurare l’effetto degli inviti, simulando le risposte: quanti invitati partecipano rispetto a chi non era stato invitato.

**Come si realizza.**

- **Server:** piccolo, perché inviti e preferenze dei cittadini vanno salvati: un hosting gratuito per piccole app Python con SQLite. Le statistiche aperte sono file statici.
- **Dati:** simulati nel formato comune, nel repository.
- **Modello linguistico:** non serve.
- **Parte difficile:** tradurre in permessi le scelte su cosa vede l’ufficio, e tenere fuori dai criteri le attività che rivelano dati particolari. La selezione dei gruppi e i conteggi sono codice facile (pandas).
- **Dove concentrare il tempo:** nelle regole di visibilità e nella DPIA, non nel codice.

## Civic Points, modulo 4. Bilancio partecipativo pesato

**Filone:** eParticipation. È il modulo più vicino al nucleo del paper.

**Obiettivo.** Costruire l’intero bilancio partecipativo di Civic Points, dalle proposte dei cittadini alla realizzazione delle opere, con il voto pesato dai punti raccolti; e misurare come le regole di conteggio e i pesi cambiano chi vince.

**Dati**

- Pabulib, una raccolta pubblica di oltre 2000 votazioni reali di bilancio partecipativo, soprattutto polacche: in Polonia la legge obbliga le grandi città a spendere almeno lo 0,5% del bilancio annuale con il bilancio partecipativo. Servono per provare le regole di conteggio su dati veri.
- Proposte, valutazioni, voti e stato delle opere simulati nel formato comune. Le opere possono venire anche dal progetto 3 (opere pubbliche) o dal programma triennale dei lavori pubblici di un comune vero.

**Cosa fa lo strumento.** Un'applicazione web che accompagna tutte le fasi, ognuna con le sue date e con lo stato visibile a tutti.

1. **Proposte.** I cittadini presentano proposte (descrizione, luogo, costo stimato) e le possono sostenere o commentare.
2. **Valutazione tecnica.** Gli uffici del comune esaminano ogni proposta (competenza del comune, fattibilità, costo) e la ammettono o la escludono con una motivazione pubblica; il proponente può rispondere.
3. **Voto.** I cittadini scelgono le proposte ammesse che vogliono finanziare; il voto è pesato dai punti.
4. **Conteggio.** Due regole scritte dallo studente: le più votate finché ci sono soldi, la regola più usata; e il metodo delle quote uguali, in cui ogni votante riceve la stessa parte della somma e si finanziano le opere che raccolgono abbastanza quote da chi le ha votate, così anche le minoranze ottengono qualcosa (usato davvero ad Aarau, in Svizzera, e a Wieliczka e Świecie, in Polonia). Entrambe con e senza pesi: con i pesi, la quota di ogni votante è proporzionale ai suoi punti.
5. **Realizzazione.** Per ogni opera vincitrice, lo stato di avanzamento fino alla fine dei lavori, che i cittadini possono seguire; se l’opera ha un CUP, si collega ai dati del progetto 3.
6. **Analisi.** Le regole di conteggio applicate alle votazioni vere di Pabulib, con pesi simulati secondo distribuzioni diverse (pochi molto attivi e molti poco attivi, oppure tutti simili): quanto cambiano i vincitori e chi ci guadagna.

**Verifica a mano.** Le regole di conteggio scritte dallo studente vanno confrontate con l'implementazione di riferimento (la libreria Python pabutools) su almeno dieci votazioni; su una votazione piccola lo studente rifà il conteggio a mano, passo per passo. Il flusso delle fasi va confrontato con il regolamento di un bilancio partecipativo comunale vero.

**Domanda giuridica.** Pesare i voti con i punti crea cittadini che contano più di altri: chi lavora a turni, assiste un familiare o ha una disabilità va a meno eventi e quindi pesa meno. Come si concilia con il principio di uguaglianza? L’esclusione di una proposta dopo la valutazione tecnica è un atto che va motivato e si può contestare? Il voto non è vincolante per la giunta: chi decide davvero, e che cosa deve fare il comune se non realizza un’opera vincitrice? Lo studente deve proporre e motivare una mitigazione per i pesi, per esempio un tetto ai punti o attività che si possono svolgere da casa.

**Limiti per stare in una settimana.** Solo voto per approvazione (sì o no a ogni proposta); nessuna autenticazione reale, che è il modulo 1; le fasi si simulano facendo avanzare le date, senza aspettare.

**Come si realizza.**

- **Server:** piccolo, perché proposte, valutazioni, voti e stato delle opere vanno salvati: un hosting gratuito per piccole app Python con SQLite.
- **Dati:** nessuno scraping. I file di Pabulib si scaricano dal loro archivio su GitHub (file di testo semplici); il resto è simulato.
- **Modello linguistico:** non serve. Può aiutare, facoltativo, a raggruppare le proposte simili.
- **Parte difficile:** scrivere a mano il metodo delle quote uguali, con e senza pesi. È un algoritmo di poche decine di righe ma sottile, e il controllo con pabutools dice subito se è giusto. pabutools non parte con la versione più recente di PuLP: si installa con `pip install "pulp<3"`. Per riprodurre i vincitori ufficiali di una votazione va usata la variante del metodo dichiarata nel file (riga `rule`). Le fasi sono un'applicazione web di tipo comune (stati, scadenze, permessi), codice semplice ma lungo.
- **Dove concentrare il tempo:** sul conteggio e sulla valutazione tecnica con le sue motivazioni. Con tutto il processo il modulo è pieno: l’analisi su Pabulib può limitarsi a poche votazioni.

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
- **Dove concentrare il tempo:** nel testo e nei casi di prova; quindici articoli sono un limite giusto, perché è il testo che costa.


## Civic Points per i giovani: variante

**Filone:** eParticipation ed eGovernment.

**Obiettivo.** Specializzare Civic Points per avvicinare i giovani alla democrazia: punti per attività scolastiche, volontariato ed eventi del comune, e alla fine un bilancio partecipativo riservato agli under 25, con una somma del bilancio comunale destinata ai giovani.

**Come si usa.** Non è un sesto modulo: è una versione dei moduli 1, 3 e 4 in cui gli utenti sono ragazzi. Lo studente che prende uno di quei moduli può scegliere la variante giovani, con queste differenze.

- **Modulo 1.** Molti utenti non hanno SPID o sono minorenni. Come si identificano? Tramite la scuola, la CIE, un genitore?
- **Modulo 3.** Si invitano minorenni e i dati passano dalla scuola: chi acconsente a essere contattato, il ragazzo o il genitore? Soglie più alte per le statistiche aperte.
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
- **Modello linguistico:** serve, per trasformare il titolo sulla partecipazione (di solito poche pagine) in valori fissi. In locale un modello da 7–8 miliardi di parametri impiega, a stima, uno o due minuti a statuto: per i comuni di una provincia qualche ora, da lasciar girare. Con un servizio a pagamento pochi euro in tutto, e risultati di solito migliori. L’affidabilità la misura la verifica a mano.
- **Parte difficile:** non il codice, ma sapere se lo statuto scaricato è quello vigente. Molti testi della raccolta sono del 2003–2004 e vanno confrontati con il sito del comune o della Regione, uno per uno. È questo il lavoro che cresce con il numero dei comuni.
- **Dove concentrare il tempo:** nel controllo della versione e nella verifica a mano. Il programma gira su 30 o su 130 comuni allo stesso modo; conviene controllare la versione vigente solo per i dieci comuni della verifica a mano, e per gli altri dichiarare la data del testo usato.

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
- **Parte difficile:** la distribuzione dei seggi fra le circoscrizioni, dopo il riparto nazionale. Con le cifre nazionali ufficiali il riparto nazionale deve dare esattamente i 76 seggi; la distribuzione fra le circoscrizioni è il passo con le regole più intricate, e il programma deve arrivare agli eletti per circoscrizione e confrontarli con i proclamati.
- **Lo scenario sui giovani:** l’affluenza per età non è pubblicata per comune; lo scenario si costruisce con ipotesi dichiarate (per esempio i giovani che votano quanto la media), non con dati.
- **Dove concentrare il tempo:** nel riparto scritto come codice e verificato sui seggi veri. La pagina interattiva è codice semplice.

**Neutralità.** Lo strumento deve restare neutrale: nessun suggerimento su chi votare.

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
- **Dove concentrare il tempo:** nella lettura dei regolamenti e nella verifica a mano. Il confronto con altri atenei costa soprattutto trovare i loro documenti.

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
- **Dove concentrare il tempo:** nell’estrazione dai PDF e nella risposta alla domanda giuridica sull’anonimato.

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
- **Dove concentrare il tempo:** nelle regole di visibilità e nella domanda giuridica. È il modulo tecnicamente più semplice della famiglia.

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
- **Parte difficile:** estrarre dai PDF i risultati di tutti gli organi (decine di tabelle, liste e preferenze) e applicare a ciascuno la sua regola. Il metodo d’Hondt è poche righe; per Senato, Consiglio di amministrazione e ARDiS deve riprodurre gli eletti 2025. Per dipartimenti e corsi di studio va controllato, organo per organo, che il codice ritrovi gli eletti del decreto di nomina.
- **Dove concentrare il tempo:** nell’estrazione dai PDF, nella verifica sugli eletti di ogni organo e nella domanda giuridica sul quorum. Il risultato mostra dove un voto pesa di più (un consiglio di corso di studio con poche decine di votanti contro il Senato).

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

