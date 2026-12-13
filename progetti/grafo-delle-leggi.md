# Il grafo delle leggi italiane — specifiche del progetto

Corso di Informatica, Diritto e Società · Prof. Paolo Coppola · ottobre 2026

## Obiettivo

Il progetto costruisce, analizza e visualizza la rete dei rinvii tra le leggi italiane, a partire da una norma scelta e scendendo fino al livello di articolo e comma. Il lavoro previsto è di circa una settimana (30–40 ore), svolto con l'aiuto di strumenti di intelligenza artificiale.

Ogni legge rinvia ad altre leggi: le richiama, le modifica, le abroga, vi deroga. Seguendo questi rinvii si ottiene una rete in cui le norme sono i nodi e i rinvii sono gli archi. La rete dice cose che il singolo testo non dice: quali norme reggono il sistema, quanto è lungo il percorso per capire una disposizione, quanti rinvii puntano a norme non più in vigore.

Il progetto ha anche un secondo scopo: capire quanto sono affidabili i dati ufficiali e quanto lo è un modello linguistico usato per completarli.

## Fonti dei dati

La fonte è Normattiva, attraverso le sue [interfacce open data](https://dati.normattiva.it/assets/come_fare_per/API_Normattiva_OpenData.pdf). Non si scaricano le pagine del sito.

- **Identificativi.** Ogni atto ha un URN, un nome stabile che non dipende dall'indirizzo web, per esempio `urn:nir:stato:legge:1990-08-07;241`. L'URN può indicare anche articolo e comma (`~art2-com428`). Nel progetto l'URN è la chiave di ogni nodo. L'ELI (lo standard europeo per identificare gli atti) si aggiunge come attributo dove Normattiva lo fornisce.
- **Testo per articolo.** Una chiamata restituisce il testo di un atto, articolo per articolo, a partire dal suo URN, nella versione originale o vigente a una data.
- **Rinvii già marcati.** Il testo restituito contiene già i rinvii come link a URN, prodotti dal parser normativo usato da Normattiva. Il grafo si costruisce leggendo questi link: non si riscrive un riconoscitore di citazioni.
- **Collezioni.** Le interfacce permettono anche di esportare gruppi di atti in vari formati (tra cui Akoma Ntoso, il formato XML standard per i testi normativi, e JSON).

Come primo passo vanno verificati, su due o tre atti:

- [ ] la licenza dei dati (risulta CC BY 4.0 dal 1° gennaio 2026: confermarla sul portale e citare la fonte) e i limiti della ricerca degli atti aggiornati (al massimo 12 mesi di intervallo e 7000 atti);
- [ ] se l'export Akoma Ntoso marca già le modifiche e il testo tra virgolette che una modifica inserisce;
- [ ] come compaiono nel testo le note di aggiornamento aggiunte dalla redazione e i preamboli («Visto…», «Vista…»).

## Cosa deve fare lo strumento

Lo strumento è un programma Python che, dato l'URN di una norma, costruisce un grafo a tre livelli (atto, articolo, comma) e ne classifica nodi e archi.

1. **Acquisizione.** Scarica dalle interfacce di Normattiva il testo vigente dell'atto di partenza e lo divide in articoli e commi. Ogni comma è un nodo figlio del suo articolo, ogni articolo dell'atto.
2. **Estrazione degli archi.** Legge i link già presenti nel testo e crea un arco dal comma di partenza all'atto, articolo o comma indicato dall'URN.
3. **Pulizia.** Separa gli archi che non sono rinvii del legislatore:
   - i link dentro le note di aggiornamento redazionali, che citano gli atti modificanti;
   - i link dentro il testo tra virgolette di una modifica, che appartengono all'atto modificato e non a quello che modifica;
   - i link dei preamboli, marcati come tali e non scartati.
4. **Classificazione dei commi.** Assegna a ogni comma una delle categorie della tabella. Le formule di modifica sono fisse e si riconoscono con espressioni regolari.
5. **Modello linguistico locale.** Con un modello eseguito in locale tramite ollama, lo strumento:
   - classifica i commi che le regole lasciano incerti (tipicamente deroga, rinvio, applicazione);
   - cerca i rinvii che il parser di Normattiva non ha marcato. Il modello analizza solo i commi che contengono indizi senza link vicino: «citat», «medesim», «predett», «suddett» seguiti da «legge» o «decreto», oppure «n.» seguito da un numero. La risposta del modello è in JSON con un formato fissato.
6. **Espansione.** Ripete i passi 1–5 sugli atti raggiunti, in ampiezza, entro i limiti indicati più avanti.
7. **Salvataggio.** Salva il grafo in JSON o GraphML, con per ogni arco la sua origine: parser, regola o modello.

| Categoria del comma | Come si riconosce | Esempio di formula |
| --- | --- | --- |
| Disposizione | nessuna delle altre | — |
| Modifica | regole | «è sostituito dal seguente», «sono apportate le seguenti modificazioni» |
| Abrogazione | regole | «è abrogato», «sono abrogati» |
| Definizione | regole sulla rubrica dell'articolo | articolo «Definizioni» |
| Deroga o rinvio | modello linguistico | «in deroga a», «si applica anche a» |

Gli archi che partono da commi di modifica o abrogazione formano un secondo grafo, quello delle modifiche, tenuto separato dal grafo dei rinvii.

## Analisi sul grafo

Le analisi si fanno con una libreria come networkx, sul grafo dei rinvii e, dove indicato, sul grafo delle modifiche. Ogni risultato va accompagnato da una frase che dice cosa significa sul piano giuridico.

- **Componenti connesse.** Un grafo costruito seguendo i rinvii da un solo atto è per costruzione tutto connesso. Le componenti si calcolano quindi su una collezione di partenza (per esempio tutte le leggi di un anno), indicando quali atti restano isolati.
- **Cicli.** Nel testo originale un atto cita quasi solo atti precedenti, quindi il grafo dovrebbe avere pochissimi cicli: quelli trovati vanno elencati e spiegati. Il confronto con il testo vigente mostra quanti cicli nascono dalle modifiche e dalle note redazionali.
- **Centralità.** PageRank e numero di rinvii ricevuti, calcolati con e senza i preamboli. HITS distingue gli atti molto citati da quelli che citano molto (leggi di bilancio, decreti «milleproroghe»).
- **Composizione degli atti.** Per ogni atto, la quota di commi di disposizione e la quota di commi di modifica, confrontata per tipo di atto (legge, decreto-legge, decreto legislativo).
- **Età dei rinvii.** La differenza in anni tra atto citante e atto citato: quanto il sistema si regge su norme antiche.
- **Rinvii a norme abrogate.** Quanti archi puntano ad atti o articoli non più in vigore, e da quali atti partono.
- **Rinvii mancati.** Quanti rinvii ha trovato il modello che il parser di Normattiva non aveva marcato, con una verifica a mano di un campione di almeno 30 casi per stimare quanti sono veri.

## Visualizzazione

La visualizzazione è una pagina web in cui il livello di dettaglio cambia con lo zoom: da lontano ogni atto è un nodo, avvicinandosi un atto si apre nei suoi articoli e poi nei suoi commi.

- **Un solo principio per gli archi.** I dati restano al livello del comma. A ogni livello di zoom ogni estremo di un arco sale fino al primo contenitore visibile (articolo o atto), e l'arco si disegna tra quei due contenitori. Gli archi tra le stesse due leggi si fondono in uno solo, con spessore proporzionale al loro numero.
- **Disposizione.** Tra gli atti, una disposizione libera calcolata una volta e poi fissata: aprire un atto non deve spostare gli altri. Dentro un atto, articoli e commi nell'ordine del testo (in colonna o in cerchio), così la lunghezza di un rinvio interno corrisponde alla sua distanza nel testo.
- **Apertura.** Si aprono solo gli atti abbastanza grandi sullo schermo, oppure quello su cui si fa clic. Non si apre tutto insieme.
- **Colori.** Una categoria per ogni tipo di comma della tabella sopra, al massimo sei, scelte leggibili anche da chi non distingue rosso e verde. Gli atti e i commi abrogati in grigio.
- **Strumento consigliato.** [Cytoscape.js](https://js.cytoscape.org/), che gestisce nodi contenuti in altri nodi e la loro apertura e chiusura.

## Vincoli

I limiti servono a stare in una settimana di lavoro e a non sovraccaricare Normattiva.

- Profondità massima di espansione: 2 livelli dall'atto di partenza.
- Al massimo 200 atti nel grafo.
- Solo atti statali; i rinvii a leggi regionali e al diritto dell'Unione europea si registrano come nodi foglia, senza espanderli.
- Una cache su disco per ogni risposta di Normattiva e per ogni risposta del modello: rieseguire il programma non deve rifare le stesse chiamate.
- Una pausa di almeno un secondo tra due richieste a Normattiva.
- Un modello linguistico eseguibile su un portatile (indicativamente 7–8 miliardi di parametri), usato solo sui commi selezionati dagli indizi, non sull'intero testo.

## Cosa consegnare

- Il codice in un repository pubblico su GitHub, con le istruzioni per installarlo ed eseguirlo, la licenza del codice e l'indicazione della licenza dei dati.
- Il grafo prodotto a partire da un atto scelto, nei formati JSON o GraphML.
- La pagina di visualizzazione, come webapp che gira online. Il modello locale non gira su un server: la versione online può mostrare il grafo già calcolato.
- Una relazione breve (al massimo 6 pagine) con i risultati delle analisi, i dati della verifica a mano sui rinvii trovati dal modello, una risposta argomentata alla domanda giuridica (quanto è accessibile e coerente il sistema delle fonti, e quanto ci si può fidare di dati ufficiali completati da un modello) e i limiti dello strumento.
- Un diario dell'uso dell'IA: cosa è stato chiesto, cosa è stato accettato, cosa è stato corretto o rifiutato.
- Prima dell'esame, un video breve che spiega la webapp e la mostra in funzione sui dati veri, compreso il calcolo con il modello locale. Il docente non esegue il codice; saper spiegare un'applicazione in pochi minuti fa parte della valutazione.
- All'esame, il proprio portatile con lo strumento installato e funzionante.

## Estensioni facoltative

- **Tempo.** Un cursore che mostra il grafo vigente a una data scelta, usando le versioni storiche degli atti.
- **Confronto con Linkoln.** Far girare [Linkoln](https://ebooks.iospress.nl/volumearticle/51783) sugli stessi testi senza link e confrontare i rinvii trovati con quelli di Normattiva e del modello.
- **Diritto europeo.** Risolvere i rinvii a direttive e regolamenti nel loro identificativo ELI europeo.
- **Rinvii interni.** Collegare i rinvii tra articoli dello stesso atto («di cui all'articolo 17-bis», «di cui al comma 1»), che Normattiva non marca.
