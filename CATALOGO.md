# IDeS 2026-27 — Catalogo dei progetti

Informatica, Diritto e Società · Prof. Paolo Coppola · dicembre 2026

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
- Dove lo strumento usa un modello linguistico locale (per esempio con ollama) o calcoli troppo lunghi per un server, la versione online può mostrare risultati già calcolati. Il calcolo completo si fa vedere nel video e sul portatile all'esame.

**Come è organizzato il catalogo**

- Progetti autonomi: grafo delle leggi, modifiche normative automatiche, opere pubbliche, ordine delle proposte, norma regionale come codice, diritti di partecipazione nei comuni, peso del voto.
- Due famiglie di moduli: Civic Points (cinque moduli più una variante per i giovani) e Partecipazione studentesca all'università (quattro moduli). I moduli di una famiglia sono progetti separati, ma usano un formato dei dati comune fissato dal docente, così alla fine si possono montare insieme.
- I progetti incompatibili tra loro sono segnalati nella scheda.

## Quadro dei progetti

Il catalogo contiene 17 progetti da una settimana: 7 autonomi, 5 moduli di Civic Points (più una variante per i giovani) e 4 moduli sulla partecipazione studentesca.

| Progetto | Filone | Dati | Domanda giuridica |
| --- | --- | --- | --- |
| 1. Grafo delle leggi italiane | eLegislation | Normattiva | accessibilità e coerenza delle fonti; affidabilità dei dati ufficiali |
| 2. Modifiche alle leggi applicate in automatico | eLegislation | Normattiva | testo vigente e Gazzetta Ufficiale; qualità della redazione |
| 3. Opere pubbliche di un comune | eGovernment | OpenCUP, ANAC, OpenCoesione | CUP e nullità degli atti; pubblicità delle opere (art. 38 d.lgs. 33/2013) |
| 4. Ordine delle proposte | eParticipation | ParteciPa (Decidim) | imparzialità dell'interfaccia (art. 97 Cost.) |
| 5. Norma regionale come codice | eLegislation, eGovernment | testo di un beneficio, OpenFisca | testo o codice: quale vale |
| 6. Diritti di partecipazione nel comune | eParticipation, eLegislation | statuti comunali | autonomia statutaria (art. 8 TUEL); minori |
| 7. Quanto pesa il mio voto | eLegislation | risultati elettorali ufficiali | uguaglianza del voto (art. 48 Cost.) |
| Civic Points 1. Identità digitale e presenze | eGovernment | ambiente di prova SPID | minimizzazione dei dati; fiducia o controllo |
| Civic Points 2. Patrocinio digitale | eGovernment | regolamento comunale reale | procedimento amministrativo (l. 241/1990) |
| Civic Points 3. Dati aperti della partecipazione | eGovernment | dati simulati | dati particolari (art. 9 GDPR); DPIA |
| Civic Points 4. Bilancio partecipativo pesato | eParticipation | Pabulib | uguaglianza e voto pesato |
| Civic Points 5. Regolamento come codice | eLegislation | regolamenti comunali reali | testo o codice: quale vale |
| Civic Points per i giovani (variante) | eParticipation, eGovernment | come il modulo scelto | utenti minorenni; ruolo della scuola |
| Studenti 1. Mappa degli strumenti | eLegislation | Statuto e regolamenti di ateneo | autonomia universitaria (art. 33 Cost.) e rappresentanza |
| Studenti 2. Mandato tracciabile | eParticipation | verbali e delibere degli organi | anonimato o responsabilità; mandato imperativo |
| Studenti 3. Questionari | eGovernment | relazioni paritetiche, riesami | partecipazione o adempimento |
| Studenti 4. Elezioni studentesche | eParticipation | risultati e programmi | IA e informazione elettorale (art. 50 AI Act) |

**Incompatibilità.** Il progetto 5 e il modulo 5 di Civic Points si sovrappongono: nello stesso anno conviene assegnarne uno solo.

**Collegamenti.** Il progetto 3 può fornire le opere candidate al modulo 4 di Civic Points. Il progetto 2 esegue le modifiche che il progetto 1 riconosce. Il progetto 6 e il modulo 1 della partecipazione studentesca usano la stessa tecnica su norme diverse.

## Progetto 1. Il grafo delle leggi italiane

**Filone:** eLegislation. Le specifiche complete sono nel documento [Il grafo delle leggi italiane — specifiche del progetto](progetti/grafo-delle-leggi.md); qui c'è la sintesi.

**Obiettivo.** Costruire, analizzare e visualizzare la rete dei rinvii tra le leggi italiane, partendo da una norma scelta e scendendo fino al livello di articolo e comma. Il secondo scopo è capire quanto sono affidabili i dati ufficiali e quanto lo è un modello linguistico usato per completarli.

**Dati.** Le [interfacce open data di Normattiva](https://dati.normattiva.it/assets/come_fare_per/API_Normattiva_OpenData.pdf). Il testo restituito contiene già i rinvii come link a URN (il nome stabile di ogni atto, articolo e comma), prodotti dal parser usato da Normattiva. Licenza CC BY 4.0: va citata la fonte e il carattere non autentico dei testi.

**Cosa fa lo strumento**

1. Scarica il testo vigente dell'atto di partenza e lo divide in articoli e commi.
2. Crea gli archi leggendo i link già presenti.
3. Separa gli archi che non sono rinvii del legislatore: note di aggiornamento della redazione, testo tra virgolette inserito da una modifica, preamboli.
4. Classifica ogni comma: disposizione, modifica, abrogazione, definizione, deroga o rinvio. Le formule di modifica si riconoscono con espressioni regolari; i casi incerti li classifica un modello linguistico locale (ollama).
5. Con il modello locale cerca i rinvii che il parser non ha marcato, solo nei commi con indizi come «citata legge», «medesimo decreto».
6. Ripete sugli atti raggiunti e salva il grafo in JSON o GraphML, indicando per ogni arco chi l'ha trovato.
7. Calcola le analisi: componenti connesse su una collezione, cicli, centralità (PageRank, HITS), composizione degli atti, età dei rinvii, rinvii a norme abrogate.
8. Mostra il grafo in una pagina web con zoom a livelli: atto, poi articoli, poi commi.

**Verifica a mano.** Almeno 30 rinvii trovati dal modello e non dal parser, controllati sul testo per stimare quanti sono veri.

**Domanda giuridica.** Quanto è accessibile e coerente il sistema delle fonti: quali norme lo reggono, quanto sono lunghe le catene di rinvii, quanti rinvii puntano a norme non più in vigore. E quanto ci si può fidare di dati ufficiali completati da un modello.

**Limiti per stare in una settimana.** Profondità massima 2, al massimo 200 atti, solo atti statali (regionali ed europei restano nodi foglia), cache su disco, almeno un secondo tra due richieste a Normattiva.

**Estensioni facoltative.** Grafo a una data scelta; confronto con Linkoln; rinvii al diritto europeo con l'ELI; rinvii interni allo stesso atto.

## Progetto 2. Applicare in automatico le modifiche alle leggi

**Filone:** eLegislation. Completa il grafo delle leggi: il grafo riconosce i commi che modificano altre norme, questo progetto li esegue.

**Obiettivo.** Dato un comma che modifica un'altra norma (una «novella») e la versione dell'articolo modificato prima della modifica, produrre in automatico la versione dopo la modifica. Oggi questo lavoro lo fa a mano la redazione di Normattiva per costruire i testi vigenti.

**Dati.** Normattiva: il testo dell'atto che modifica, la versione dell'articolo modificato alla data precedente e quella alla data di entrata in vigore della modifica. Tutto dalle interfacce open data, con licenza CC BY 4.0. Il testo vigente a una data si chiede all'endpoint di dettaglio per URN, aggiungendo all'URN `!vig=aaaa-mm-gg`.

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

**Estensioni facoltative.** Produrre il testo a fronte (prima e dopo) in Akoma Ntoso, con le modifiche marcate come prevede lo standard; statistiche sulle formule di modifica più problematiche per tipo di atto.

## Progetto 3. Le opere pubbliche di un comune, dai dati aperti

**Filone:** eGovernment (dati aperti e trasparenza), con visualizzazione.

**Obiettivo.** Scelto un comune del FVG, ricostruire la storia di ogni sua opera pubblica (decisa, finanziata, messa a gara, aggiudicata) collegando banche dati diverse, e mostrarla in modo che un cittadino la capisca.

**Dati**

- **OpenCUP.** Il CUP (Codice Unico di Progetto) è il codice che identifica ogni investimento pubblico e lega fra loro le banche dati. Dal febbraio 2024 il portale [OpenCUP](https://www.opencup.gov.it/portale/web/opencup/opendata) ha interfacce pubbliche e scaricamento completo dei dati.
- **ANAC.** Le gare collegate al CUP, nei [dati aperti dei contratti pubblici](https://dati.anticorruzione.it/opendata/ocds_it).
- **OpenCoesione**, per le opere finanziate con fondi di coesione.

**Cosa fa lo strumento**

1. Scarica le opere del comune scelto e le collega alle gare tramite il CUP.
2. Ricostruisce per ogni opera una linea del tempo con le fasi e gli importi.
3. Rileva dove i dati mancano o non tornano: opere senza gara, importi incoerenti, fasi ferme da anni, codici che non si collegano.
4. Mostra una mappa delle opere e, per ognuna, la sua linea del tempo. Le lacune dei dati sono visibili, non nascoste.

**Verifica a mano.** Dieci opere controllate fuori dai dati: delibere, sito del comune, albo pretorio e, dove possibile, una visita al cantiere con fotografie, come nel monitoraggio civico. Il confronto dice quanto i dati aperti raccontano la realtà.

**Domanda giuridica.** Gli atti che finanziano o autorizzano un investimento pubblico sono nulli senza il CUP (art. 11, l. 3/2003): il codice ha un peso giuridico, non solo tecnico. L'art. 38 del d.lgs. 33/2013 impone la pubblicità delle opere pubbliche. Con i dati pubblicati, un cittadino riesce davvero a seguire un'opera dalla decisione alla fine?

**Limiti per stare in una settimana.** Un solo comune; solo lavori pubblici; ultimi cinque anni; i pagamenti si lasciano fuori.

**Estensioni facoltative.** Confronto fra due comuni di dimensioni simili. Esportazione delle opere candidate nel formato usato dal modulo 4 di Civic Points, così le opere vere diventano le proposte da votare.

## Progetto 4. L'ordine in cui si mostrano le proposte

**Filone:** eParticipation.

**Obiettivo.** Misurare se, su una piattaforma pubblica di partecipazione, il modo in cui le proposte sono ordinate cambia quali proposte ottengono adesioni. Uno [studio del febbraio 2026](https://arxiv.org/abs/2602.23168) mostra che l'ordinamento (casuale, per adesioni, per costo) incide sull'equità e sulla visibilità dei gruppi più deboli. Il progetto verifica l'effetto su dati italiani.

**Dati.** [ParteciPa](https://partecipa.gov.it), la piattaforma di partecipazione del governo, è costruita su Decidim ed espone un'[interfaccia di interrogazione documentata](https://partecipa.gov.it/api) (Decidim 0.28.6). Si scaricano processi partecipativi conclusi, con proposte, data di pubblicazione (`publishedAt`), voti (`voteCount`), adesioni (`endorsementsCount`) e risposta dell'ente (`state`, `answer`).

**Cosa fa lo strumento**

1. Scarica le proposte di alcuni processi conclusi, con date e adesioni.
2. Misura un effetto preciso: le proposte pubblicate presto raccolgono più adesioni, a parità di tema e di lunghezza? L'interfaccia dà solo il totale finale dei voti, non la data dei singoli voti: l'effetto si misura confrontando data di pubblicazione e totale finale, non la crescita nel tempo.
3. Simula, con un modello semplice di partecipanti che leggono solo le prime proposte della lista, cosa sarebbe successo con ordinamenti diversi: casuale, per adesioni, più recenti, a rotazione.
4. Confronta i risultati con indicatori di equità: quante proposte non vengono mai viste, quanto si concentrano le adesioni.

**Verifica a mano.** Lo studente apre sul sito almeno 20 proposte e verifica che i dati scaricati (date, adesioni, stato) coincidano con quanto mostrato. Controlla anche quale ordinamento predefinito mostra davvero la piattaforma a un visitatore.

**Domanda giuridica.** Per una pubblica amministrazione l'ordine predefinito delle proposte non è una scelta grafica: tocca l'imparzialità (art. 97 Cost.) e la parità di trattamento di chi partecipa. Chi decide l'ordinamento, con quale atto, e va dichiarato ai partecipanti?

**Limiti per stare in una settimana.** Da tre a cinque processi conclusi; nessuna analisi del testo delle proposte oltre a tema e lunghezza; il modello dei partecipanti va tenuto semplice e dichiarato.

**Estensioni facoltative.** Proposta di un ordinamento alternativo con la sua motivazione; applicazione delle stesse misure all'elenco delle attività o delle opere di Civic Points.

## Progetto 5. Una norma regionale scritta come codice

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

## Civic Points, modulo 4. Bilancio partecipativo pesato

**Filone:** eParticipation. È il modulo più vicino al nucleo del paper.

**Obiettivo.** Costruire la votazione finale di Civic Points, in cui i cittadini distribuiscono una somma fra opere candidate e il voto è pesato dai punti raccolti, e misurare come le regole di conteggio e i pesi cambiano chi vince.

**Dati**

- [Pabulib](http://pabulib.org), una raccolta pubblica di oltre 650 votazioni reali di bilancio partecipativo, soprattutto polacche: in Polonia la legge obbliga le grandi città a spendere almeno lo 0,5% del bilancio annuale con il bilancio partecipativo.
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

**Incompatibilità.** Si sovrappone al progetto 5 (una norma regionale come codice). Nello stesso anno conviene assegnarne uno solo.

## Civic Points per i giovani: variante

**Filone:** eParticipation ed eGovernment.

**Obiettivo.** Specializzare Civic Points per avvicinare i giovani alla democrazia: punti per attività scolastiche, volontariato ed eventi del comune, e alla fine un bilancio partecipativo riservato agli under 25, con una somma del bilancio comunale destinata ai giovani.

**Come si usa.** Non è un sesto modulo: è una versione dei moduli 1, 3 e 4 in cui gli utenti sono ragazzi. Lo studente che prende uno di quei moduli può scegliere la variante giovani, con queste differenze.

- **Modulo 1.** Molti utenti non hanno SPID o sono minorenni. Come si identificano? Tramite la scuola, la CIE, un genitore?
- **Modulo 3.** I dati riguardano minori e passano dalla scuola: soglie più alte, meno dettagli pubblicati.
- **Modulo 4.** I pesi confrontano ragazzi con tempo libero molto diverso: chi fa sport agonistico o lavora d'estate partecipa meno. La mitigazione proposta deve tenerne conto.

**Dati.** Gli stessi del modulo scelto. Per il modulo 4, le votazioni di Pabulib che riguardano progetti per giovani o scuole, se presenti, oppure votazioni simulate.

**Domanda giuridica.** Utenti minorenni: in Italia, per i servizi della società dell'informazione, sotto i 14 anni serve il consenso dei genitori (art. 2-quinquies del Codice privacy). Che ruolo ha la scuola nel trattamento dei dati? Un voto pesato fra ragazzi, in un'età in cui si impara cosa vuol dire votare, insegna la democrazia o il contrario?

## Progetto 6. I diritti di partecipazione nel tuo comune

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

## Progetto 7. Quanto pesa il mio voto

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

**Attenzione.** Avvicina i giovani al voto, non alle istituzioni locali: è il progetto più lontano dalla partecipazione in senso stretto. Lo strumento deve restare neutrale: nessun suggerimento su chi votare.

## Partecipazione studentesca all'università: quadro comune

Gli studenti hanno strumenti di partecipazione diretta e rappresentativa: rappresentanti negli organi di ateneo, di dipartimento e di corso di studio, commissione paritetica docenti-studenti, consiglio degli studenti, elezioni, questionari sulla didattica. Spesso studenti e istituzione li vivono come un adempimento. Questa famiglia di moduli non costruisce un sito informativo, che con l'IA si fa in un pomeriggio e diventerebbe a sua volta un adempimento: attacca le cause dell'adempimento.

**Le tre cause su cui lavorano i moduli**

1. **Il lavoro dei rappresentanti è invisibile.** I verbali escono tardi e non collegano le decisioni a quello che i rappresentanti hanno detto o votato.
2. **Gli studenti scoprono le decisioni dopo.** Gli ordini del giorno degli organi non arrivano agli studenti prima delle sedute: una consultazione preventiva oggi è impossibile.
3. **Il cerchio non si chiude.** I questionari sulla didattica sono lo strumento di partecipazione più usato e il meno percepito: si compilano perché sono obbligatori per iscriversi agli esami, e non si vede mai cosa ne è venuto fuori.

| Modulo | Filone | Causa su cui lavora |
| --- | --- | --- |
| 1. Mappa degli strumenti di partecipazione | eLegislation | tutte: si sa cosa esiste e chi decide cosa |
| 2. Il mandato tracciabile e la consultazione preventiva | eParticipation | 1 e 2 |
| 3. Chiudere il cerchio dei questionari | eGovernment | 3 |
| 4. Le elezioni studentesche | eParticipation | 1 |

**Caso di studio e dati.** L'Università di Udine, con Statuto, regolamenti, verbali e delibere pubblicati. Ogni modulo deve funzionare anche se i rappresentanti non lo adottano: con dati pubblici dell'ateneo e, dove servono, attività simulate. Se i rappresentanti di un dipartimento accettano di provarlo, è un'aggiunta, non un requisito.

**Formato comune.** Come per Civic Points, il docente fissa prima il formato comune: organo, seduta, punto all'ordine del giorno, documento, rappresentante, posizione, delibera, esito.

## Partecipazione studentesca, modulo 1. Mappa degli strumenti di partecipazione

**Filone:** eLegislation.

**Obiettivo.** Estrarre dalle norme dell'ateneo tutti gli strumenti di partecipazione degli studenti e renderli comprensibili: quali organi hanno rappresentanti degli studenti, chi elegge chi, quanti seggi, per quanto tempo, con quali poteri, quali diritti di iniziativa, con quanto anticipo vanno convocate le sedute e inviati i documenti.

**Dati.** Statuto dell'Università di Udine, regolamento generale, regolamento elettorale, regolamenti degli organi e del consiglio degli studenti, regolamenti di dipartimento. Per il confronto, gli stessi documenti di altri due o tre atenei. È la stessa tecnica del progetto 6, applicata all'università.

**Cosa fa lo strumento**

1. Estrae dai documenti, con un modello linguistico, le regole in un formato fisso, ognuna collegata all'articolo da cui viene.
2. Costruisce un diagramma navigabile dell'ateneo: organi, rappresentanti, chi elegge chi, chi decide su cosa.
3. Per uno studente di un corso di studio, mostra i suoi rappresentanti a ogni livello e cosa può fare lui direttamente.
4. Confronta Udine con gli altri atenei: numero di rappresentanti in proporzione agli studenti, poteri, termini.

**Verifica a mano.** Lo studente estrae a mano le regole dallo Statuto di Udine e da un regolamento, e le confronta con quelle del modello.

**Domanda giuridica.** Autonomia universitaria (art. 33 Cost.) e rappresentanza: quanto contano davvero gli studenti negli organi che decidono, e quanto cambia da un ateneo all'altro? I termini di convocazione permettono ai rappresentanti di consultare chi rappresentano?

**Limiti per stare in una settimana.** Solo organi di ateneo e di un dipartimento; il confronto con al massimo tre atenei.

## Partecipazione studentesca, modulo 2. Il mandato tracciabile e la consultazione preventiva

**Filone:** eParticipation.

**Obiettivo.** Rendere visibile il percorso di ogni decisione che riguarda gli studenti: ordine del giorno, consultazione degli studenti prima della seduta, posizione del rappresentante, verbale, esito. E misurare se le regole attuali permettono davvero di consultare gli studenti in tempo.

**Dati.** Gli ordini del giorno con l'esito delle delibere, che l'ateneo pubblica in Amministrazione trasparente (Senato accademico e Consiglio di amministrazione). Verbali completi, date di convocazione e date di invio dei documenti non sono pubblici. Le attività dei rappresentanti e le risposte alle consultazioni sono simulate, salvo che i rappresentanti accettino di provare lo strumento.

**Cosa fa lo strumento**

1. Raccoglie ordini del giorno e verbali e li collega per seduta e per punto.
2. Il rappresentante inserisce le sue attività: interventi, voti, documenti ricevuti.
3. Per ogni punto in discussione il rappresentante può aprire una consultazione breve tra gli studenti che rappresenta, prima della seduta.
4. Per ogni decisione mostra il percorso completo, dalla convocazione all'esito.
5. Se rappresentanti o uffici forniscono le date, che non sono pubbliche, misura il rispetto dei termini: con le date di convocazione, di invio dei documenti e delle sedute, calcola in quante sedute i rappresentanti hanno ricevuto il materiale entro i termini previsti dai regolamenti, e quanti giorni restavano per consultare gli studenti.

**Verifica a mano.** Lo studente ricostruisce a mano, dai documenti pubblicati, il percorso completo di cinque decisioni e lo confronta con quanto mostra lo strumento.

**Domanda giuridica.** In una consultazione uno studente può criticare un corso o un docente, cioè chi poi lo valuta all'esame. Anonimato per proteggerlo, o identificazione per evitare abusi e voti doppi? Cosa può vedere il dipartimento? È un conflitto tra protezione dei dati, tutela della parte più debole e responsabilità, e lo studente deve proporre e motivare una soluzione. In più: il rappresentante è vincolato dall'esito della consultazione? (Di regola no: divieto di mandato imperativo, ma va argomentato per gli organi universitari.)

**Limiti per stare in una settimana.** Un solo dipartimento e i due organi di ateneo; consultazioni a scelta singola o multipla, senza dibattito.

**Copertura dei dati.** Con i dati pubblici si ricostruisce il percorso «punto all'ordine del giorno, poi esito». Interventi, voti e date di invio dei documenti vanno chiesti ai rappresentanti oppure simulati.

## Partecipazione studentesca, modulo 3. Chiudere il cerchio dei questionari

**Filone:** eGovernment.

**Obiettivo.** Far vedere agli studenti cosa è successo grazie alle loro risposte ai questionari sulla didattica: quali problemi sono emersi, cosa ne ha detto la commissione paritetica, quali azioni hanno deciso i corsi di studio, e se i risultati sono cambiati negli anni dopo.

**Dati.** Pubblici: la relazione annuale del Nucleo di valutazione, con la sezione sull'opinione degli studenti, e i report per corso nella pagina «Qualità della formazione» di ogni corso. Relazioni delle commissioni paritetiche, schede di monitoraggio annuale e rapporti di riesame non risultano pubblicati online: vanno chiesti all'ateneo. Sono documenti previsti dal sistema di assicurazione della qualità (AVA) dell'ANVUR.

**Cosa fa lo strumento**

1. Raccoglie per un corso di studio i documenti di almeno tre anni.
2. Con un modello linguistico estrae da relazioni e riesami i problemi segnalati e le azioni decise, ciascuno collegato al documento e alla pagina da cui viene.
3. Collega ogni azione ai risultati dei questionari degli anni successivi sugli stessi aspetti.
4. Una pagina per gli studenti: «hai segnalato questo, è stato deciso questo, ecco cosa è cambiato», con i casi in cui non è cambiato nulla.

**Verifica a mano.** Lo studente legge per intero una relazione della commissione paritetica e un riesame, estrae a mano problemi e azioni, e li confronta con quelli del modello.

**Domanda giuridica.** I questionari sono obbligatori per iscriversi agli esami: è partecipazione o adempimento? Che obblighi ha l'ateneo di rispondere agli studenti e di rendere conto di cosa fa con i loro giudizi? Dove passa il confine tra trasparenza dei risultati e protezione dei dati dei docenti valutati?

**Limiti per stare in una settimana.** Un solo corso di studio, tre anni; solo i documenti pubblici.

**Copertura dei dati.** Se paritetiche e riesami non possono essere dati agli studenti, il modulo collega i report pubblici dei questionari con la relazione del Nucleo, e simula le azioni dei corsi.

## Partecipazione studentesca, modulo 4. Le elezioni studentesche

**Filone:** eParticipation.

**Obiettivo.** Capire chi vota alle elezioni studentesche e chi no, e dare agli studenti uno strumento per scegliere sapendo cosa propongono le liste e cosa hanno fatto i rappresentanti uscenti.

**Dati.** Risultati e affluenza delle elezioni studentesche dell'Università di Udine degli ultimi turni, per organo e, dove disponibile, per corso o dipartimento; i programmi pubblicati dalle liste; il numero di iscritti per corso dai dati dell'ateneo o del Ministero. Risultati e affluenza sono pubblicati in PDF e vanno estratti.

**Cosa fa lo strumento**

1. Analizza l'affluenza per organo, dipartimento e turno elettorale, e la mette in relazione con il numero di iscritti e con quante liste si sono presentate.
2. Rende confrontabili i programmi delle liste: un assistente che risponde alle domande degli studenti solo citando i testi dei programmi, con il passo esatto da cui prende ogni risposta, e che dice «il programma non ne parla» quando è così.
3. Se il modulo 2 è assegnato, mostra accanto al programma le attività registrate dei rappresentanti uscenti della stessa lista.

**Verifica a mano.** Lo studente prepara 30 domande e controlla ogni risposta dell'assistente sul testo dei programmi: risposte corrette, risposte inventate, silenzi corretti, silenzi sbagliati.

**Domanda giuridica.** Un assistente che sintetizza programmi elettorali, anche per elezioni universitarie, deve dichiarare di essere un sistema di IA (art. 50 del regolamento europeo sull'IA). Chi risponde se attribuisce a una lista una posizione che non ha? Come garantire parità di trattamento tra liste con programmi lunghi e liste con programmi brevi?

**Limiti per stare in una settimana.** Gli ultimi due o tre turni; solo i programmi pubblicati.

**Attenzione.** Lo strumento non deve consigliare per chi votare.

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

**Dati simulati per la partecipazione studentesca.** Due organi di ateneo e un consiglio di dipartimento per due anni accademici, circa 40 sedute e 400 punti all'ordine del giorno. Le date di invio dei documenti sono distribuite in modo che circa un terzo delle sedute non rispetti i termini, per dare al modulo 2 qualcosa da misurare. Ordini del giorno ed esiti, dove possibile, si prendono da quelli veri; date, posizioni e consultazioni sono simulate.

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
