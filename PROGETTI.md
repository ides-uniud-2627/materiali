# IDeS 2026-27 — Tracce di progetto

Informatica, Diritto e Società · Prof. Paolo Coppola

Ogni progetto parte dalla stessa domanda: che cosa può fare l'informatica per migliorare questo settore? I settori sono tre: eLegislation (come si producono e si capiscono le norme), eGovernment (come si gestiscono la cosa pubblica e i servizi pubblici), eDemocracy (come si migliorano la democrazia e la partecipazione).

Ogni traccia descrive un problema e indica un punto di partenza. Che cosa costruire, e per chi, lo decide lo studente e lo motiva nella relazione.

## Regole comuni

- Il progetto vale circa una settimana di lavoro. Il codice si scrive con l'IA, ma del risultato risponde lo studente.
- Si consegna una webapp che funziona online, con il codice nel proprio repository dell'organizzazione GitHub [ides-uniud-2627](https://github.com/ides-uniud-2627), creato dal modello [progetto-modello](https://github.com/ides-uniud-2627/progetto-modello).
- I dati sono veri e pubblici. Dove non possono esistere si usano dati simulati, e lo si dichiara.
- Una relazione breve dice quale problema affronta lo strumento, che cosa fa, come lo studente ha controllato a mano che funzioni, quale questione giuridica solleva e quali limiti ha. Si aggiunge un diario dell'uso dell'IA.
- Se serve un modello linguistico, può essere in locale oppure online con una propria chiave, che non va mai messa nel repository.
- Prima dell'esame lo studente manda un video breve che mostra la webapp in funzione. All'esame porta il portatile con lo strumento funzionante.

## eLegislation

**I rinvii tra le leggi.** Ogni legge ne richiama, modifica o abroga altre. Per capire una disposizione bisogna inseguire i rinvii da un testo all'altro, e nessuno vede la rete intera.
Punto di partenza: i testi di Normattiva, in cui i rinvii sono già marcati come collegamenti, fino al singolo comma.

**Il testo vigente.** Le leggi si modificano con formule («le parole … sono sostituite dalle seguenti …»). Il testo aggiornato lo ricostruisce a mano la redazione di Normattiva, ma fa fede solo la Gazzetta Ufficiale.
Punto di partenza: Normattiva dà il testo di ogni articolo vigente a una data qualsiasi, quindi prima e dopo ogni modifica.

**La norma che si può eseguire.** Chi ha diritto a un beneficio pubblico, e quanto riceve, sta scritto in un testo che il cittadino deve interpretare da solo. Scriverlo come programma fa emergere anche i punti in cui il testo è ambiguo.
Punto di partenza: un beneficio regionale del FVG, per esempio la Dote famiglia, o una tariffa comunale per fasce ISEE; OpenFisca, uno strumento libero fatto per scrivere le norme come codice.

## eGovernment

**Le opere pubbliche di un comune.** Un'opera viene decisa, finanziata, messa a gara, realizzata. I dati su ogni passaggio sono pubblici, ma sparsi in banche dati diverse, e un cittadino non riesce a seguirla dall'inizio alla fine.
Punto di partenza: gli estratti OpenCUP e ANAC dei comuni del FVG, nella cartella [`dati-opere/`](dati-opere/).

**Civic Points.** Un comune dà punti ai cittadini che partecipano ad attività di valore civico; a fine anno i punti pesano nel voto su come spendere una parte del bilancio (P. Coppola, *Civic Points*, iCities 2019). Perché il sistema funzioni vanno risolti almeno tre problemi, ognuno un progetto a sé:

- sapere che ogni cittadino ha un solo account, e registrare le presenze senza raccogliere più dati del necessario;
- gestire dall'inizio alla fine il procedimento con cui un'associazione chiede al comune il patrocinio e i punti da assegnare;
- permettere al comune di trovare i cittadini attivi e invitarli ad altre attività, rispettando la protezione dei dati.

Punto di partenza: il [paper](fonti/Coppola-Civic-Points-iCities2019.pdf), l'ambiente di prova di SPID, il regolamento sul patrocinio di un comune vero, i dati simulati nella cartella [`dati-simulati/`](dati-simulati/).

## eDemocracy

**I diritti di partecipazione nei comuni.** Petizioni, proposte, referendum consultivi, consigli dei ragazzi: gli strumenti esistono, sono scritti negli statuti comunali, e quasi nessuno li conosce. Cambiano da un comune all'altro.
Punto di partenza: la raccolta degli statuti del Ministero dell'Interno, in PDF. Molti testi sono vecchi: va controllato se sono ancora quelli in vigore.

**Il bilancio partecipativo.** I cittadini propongono opere e votano come spendere una parte del bilancio comunale. Chi vince dipende dalla regola con cui si contano i voti e, in Civic Points, dal peso dato a chi ha partecipato di più.
Punto di partenza: Pabulib, una raccolta pubblica di oltre 2000 votazioni reali; il paper Civic Points.

**La partecipazione degli studenti all'università.** Rappresentanti, elezioni e questionari esistono, ma studenti e ateneo li vivono spesso come un adempimento: nel 2025, per il Senato accademico di Udine, ha votato meno di uno studente su cinque. Quattro problemi, ognuno un progetto a sé:

- capire chi rappresenta gli studenti, in quali organi e con quali poteri;
- sapere prima che cosa decideranno gli organi, dire la propria e vedere poi com'è finita;
- segnalare un problema di un corso e seguirlo fino a una risposta;
- vedere quanto pesa un voto quando votano in pochi.

Punto di partenza: Statuto, regolamenti, ordini del giorno del Senato accademico e risultati elettorali 2025 dell'Università di Udine, tutti pubblici; i dati simulati nella cartella [`dati-simulati/`](dati-simulati/).
