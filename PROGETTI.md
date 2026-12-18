# IDeS 2026-27 — Tracce di progetto

Informatica, Diritto e Società · Prof. Paolo Coppola

Ogni progetto parte dalla stessa domanda: che cosa può fare l'informatica per migliorare questo settore? I settori sono tre: eLegislation (come si producono e si capiscono le norme), eGovernment (come si gestiscono la cosa pubblica e i servizi pubblici), eDemocracy (come si migliorano la democrazia e la partecipazione).

I progetti possibili sono 15, numerati. Ognuno dice che cosa deve fare la webapp e da dove partire. Come farlo, e che cosa aggiungere, lo decide lo studente, che spiega le sue scelte. Un buon progetto non si limita a mostrare informazioni: rende più facile il comportamento che si vuole ottenere, per esempio partecipare, controllare, capire una norma.

## Regole comuni

- Il progetto vale circa una settimana di lavoro. Il codice si può scrivere con l'aiuto dell'IA, ma del risultato risponde lo studente.
- Si consegna una webapp che funziona online, con il codice nel proprio repository dell'organizzazione GitHub [ides-uniud-2627](https://github.com/ides-uniud-2627), creato dal modello [progetto-modello](https://github.com/ides-uniud-2627/progetto-modello). Per crearlo lo studente chiede prima al docente di essere aggiunto all'organizzazione, indicando il proprio nome utente GitHub.
- I dati sono veri e pubblici. Dove non possono esistere si usano dati simulati, e lo si dichiara.
- In una brevissima relazione che accompagna il progetto, lo studente spiega le scelte fatte e come funziona lo strumento, e risponde alla domanda principale: che cosa fa l'informatica per migliorare questo caso specifico? La relazione contiene anche il link al video e si carica su Teams, nell'attività aperta per ciascun appello.
- Se serve un modello linguistico, può essere in locale oppure online con una propria chiave, che non va mai messa nel repository.
- Prima dell'esame lo studente carica la relazione su Teams, con il link a un video breve che mostra la webapp in funzione. All'esame porta il portatile con lo strumento funzionante.

## eLegislation

**1. La rete dei rinvii tra le leggi.** Data una legge, la webapp costruisce e mostra la rete dei suoi rinvii ad altre norme (richiami, modifiche, abrogazioni), fino al livello di articolo e comma. Un cittadino deve poterla interrogare: quali norme sono legate, anche indirettamente, a quella che gli interessa; quanto sono lunghe le catene di rinvii; quali rinvii puntano a norme abrogate.
Punto di partenza: i testi di Normattiva, in cui i rinvii sono già marcati come collegamenti.

**2. Le modifiche alle leggi applicate in automatico.** Realizzare una webapp che prende i commi con cui una legge ne modifica un'altra («le parole … sono sostituite dalle seguenti …»), applica la modifica al testo precedente e confronta il risultato con il testo aggiornato pubblicato da Normattiva. Mostra le differenze e i casi che non si riescono ad applicare.
Punto di partenza: Normattiva dà il testo di ogni articolo vigente a una data qualsiasi, quindi prima e dopo ogni modifica.

**3. Una norma scritta come codice.** Un cittadino inserisce nella webapp la propria situazione e scopre se ha diritto a un beneficio pubblico e quanto riceve, con l'indicazione degli articoli applicati. Lo studente registra i punti in cui il testo della norma è ambiguo e come li ha risolti.
Punto di partenza: un beneficio regionale del FVG, per esempio la Dote famiglia, o una tariffa comunale per fasce ISEE; OpenFisca, uno strumento libero fatto per scrivere le norme come codice.

## eGovernment

**4. Le opere pubbliche di un comune.** Per i comuni del FVG, la webapp ricostruisce la storia di ogni opera pubblica (decisa, finanziata, messa a gara, aggiudicata) collegando banche dati diverse, e la mostra in modo che un cittadino la capisca. I punti in cui i dati mancano o non tornano devono restare visibili.
Punto di partenza: gli estratti OpenCUP e ANAC dei comuni del FVG, nella cartella [`dati-opere/`](dati-opere/).

I progetti 5, 6 e 7 realizzano ciascuno una parte di Civic Points (P. Coppola, *Civic Points*, iCities 2019): un comune dà punti ai cittadini che partecipano ad attività di valore civico, e a fine anno i punti pesano nel voto su come spendere una parte del bilancio. Il [paper](fonti/Coppola-Civic-Points-iCities2019.pdf) e i dati simulati ([`dati-simulati/`](dati-simulati/)) sono in questo repository. I tre progetti usano lo stesso formato dei dati, descritto in [`dati-simulati/README.md`](dati-simulati/README.md), così alla fine si possono mettere insieme.

**5. Civic Points: identità e presenze.** Il cittadino accede alla webapp con l'identità digitale, così da avere un solo account, e registra la propria presenza a un'attività, per esempio leggendo un codice QR con il telefono. Si raccolgono solo i dati necessari. Lo studente prova gli imbrogli possibili e dice quali riescono.
Punto di partenza: l'ambiente di prova di SPID.

**6. Civic Points: il patrocinio digitale.** Sviluppare una webapp che gestisce dall'inizio alla fine il procedimento con cui un'associazione chiede al comune il patrocinio e un pacchetto di punti da assegnare: domanda, esame dell'ufficio, termini, decisione motivata, pubblicazione. L'associazione vede in ogni momento a che punto è la sua domanda.
Punto di partenza: il regolamento sul patrocinio di un comune vero, per esempio Udine.

**7. Civic Points: i cittadini attivi.** Con questa webapp il comune individua i gruppi di cittadini attivi e li invita ad altre attività. Il cittadino vede perché è stato invitato e può rifiutare gli inviti. Che cosa l'ufficio può vedere dei singoli è una scelta da motivare.
Punto di partenza: le presenze e i punti simulati in [`dati-simulati/`](dati-simulati/).

## eDemocracy

**8. I diritti di partecipazione nei comuni.** Indicato un comune, la webapp fa vedere che cosa i cittadini possono fare per partecipare (petizioni, proposte, referendum consultivi, consiglio dei ragazzi) e a quali condizioni: chi può, da che età, con quante firme, entro quanto il comune deve rispondere. Ogni informazione rimanda all'articolo dello statuto da cui viene.
Punto di partenza: la raccolta degli statuti comunali del Ministero dell'Interno, in PDF. Molti testi sono vecchi: va controllato se sono ancora quelli in vigore.

**9. Il bilancio partecipativo.** Costruire una webapp che accompagna un bilancio partecipativo dalle proposte dei cittadini al voto e al conteggio. Deve mostrare come cambia chi vince al cambiare della regola con cui si contano i voti e, come in Civic Points, del peso dato a chi ha partecipato di più.
Punto di partenza: Pabulib, una raccolta pubblica di oltre 2000 votazioni reali; il paper Civic Points.

I progetti da 10 a 15 riguardano la partecipazione degli studenti all'università, discussa a lezione. L'ateneo organizza le elezioni dei rappresentanti, ma dopo il voto non offre strumenti per partecipare: pochi sanno quali organi esistono, chi sono i rappresentanti e di che cosa si decide. Nel 2025, per il Senato accademico di Udine, ha votato meno di uno studente su cinque. Questi progetti seguono lo spirito del civic hacking: costruire dal basso, senza aspettare l'istituzione, l'informazione e gli strumenti che rendono facile partecipare. Usarli resta una scelta di studenti e rappresentanti. Tutti usano lo stesso formato dei dati, descritto in [`dati-simulati/README.md`](dati-simulati/README.md), così alla fine si possono mettere insieme.

**10. Studenti: la mappa della rappresentanza.** La webapp mostra quali organi dell'ateneo hanno rappresentanti degli studenti, di che cosa si occupano, chi elegge chi e con quali poteri. Uno studente trova in un posto solo chi lo rappresenta a ogni livello e che cosa può fare direttamente. Dove le liste hanno pubblicato un programma, mostra anche che cosa avevano promesso gli eletti.
Punto di partenza: Statuto e regolamenti dell'ateneo.

**11. Studenti: l'agenda degli organi.** Un posto solo in cui gli studenti vedono quando si riuniscono gli organi e di che cosa si parlerà. La webapp prende da sola calendari e ordini del giorno dove l'ateneo li pubblica; dove arrivano solo per email, il rappresentante carica la convocazione o i suoi allegati e la webapp ne ricava date e punti. Sui punti che li riguardano gli studenti danno un parere; quando i pareri sono molti la webapp li raggruppa per posizioni simili. Dopo la seduta mette a confronto il parere degli studenti, la posizione del rappresentante e l'esito.
Punto di partenza: il calendario delle sedute e gli ordini del giorno del Senato accademico, che l'ateneo pubblica solo a cose fatte, con l'esito; convocazioni, pareri e posizioni simulati.

**12. Studenti: le segnalazioni.** Progettare una webapp in cui gli studenti di un corso di studio segnalano un problema, sostengono le segnalazioni degli altri e le seguono fino a una risposta. Il corso vede quante segnalazioni restano senza risposta e in quanto tempo la risposta arriva.
Punto di partenza: le segnalazioni simulate.

**13. Studenti: chi vota, e dove.** Gli studenti eleggono rappresentanti in circa 50 organi: ateneo, dipartimenti, corsi di studio, scuole di specializzazione. Per ognuno i documenti pubblici dicono quanti avevano diritto al voto, quanti hanno votato e con quanti voti si è stati eletti. Questi dati si ricavano una volta sola, prima, e si aggiornano a ogni elezione. La webapp mostra dove la partecipazione è alta e dove è quasi nulla. A ogni studente fa vedere i numeri degli organi che lo riguardano: in quanti hanno deciso anche per lui, e quanti voti sarebbero bastati per cambiare un eletto.
Punto di partenza: i risultati delle elezioni 2025, che l'ateneo pubblica in PDF, e il regolamento elettorale.

**14. Studenti: il canale tra rappresentanti e rappresentati.** Oggi questo canale è spesso una chat privata: la amministra una persona e non l'istituzione, non tutti gli studenti ci sono, nessuno controlla chi entra, e resta a chi l'ha creata anche quando non è più rappresentante. Realizzare una webapp che faccia lo stesso lavoro senza questi difetti: l'accesso è legato al ruolo e passa di mano quando cambia il rappresentante, ogni studente ha un'identità verificata, partecipare resta una scelta.
Punto di partenza: gli organi e i rappresentanti simulati in [`dati-simulati/`](dati-simulati/).

**15. Studenti: le procedure degli organi.** Una webapp per le segreterie, che gestisce in un posto solo le procedure degli organi: elezioni, convocazioni, ordini del giorno, decisioni. Alle segreterie fa risparmiare tempo; in cambio le informazioni escono già ordinate e pubbliche, senza lavoro in più.
Punto di partenza: i regolamenti degli organi, che fissano termini e passaggi; sedute e punti simulati in [`dati-simulati/`](dati-simulati/).
