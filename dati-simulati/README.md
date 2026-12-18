# Formato dei dati simulati

I dati simulati sono file JSON, uno per entità, tutti in UTF-8. Le date seguono il formato ISO 8601 (`2027-03-15T18:30:00+01:00`). Gli identificativi sono stringhe con un prefisso (`cit-0042`, `att-0137`). Le persone sono sempre indicate con uno pseudonimo, mai con nome e cognome. Un progetto può aggiungere campi propri, ma non può togliere o rinominare quelli elencati qui: così progetti diversi sugli stessi dati restano compatibili.

## Civic Points

| File | Campi | Note |
| --- | --- | --- |
| `comune.json` | `id`, `nome`, `codice_istat`, `popolazione`, `quartieri` (lista di `id`, `nome`) | Un solo comune. |
| `cittadini.json` | `id`, `quartiere_id`, `fascia_eta` (`14-17`, `18-24`, `25-34`, `35-49`, `50-64`, `65+`), `residente` (sì/no), `iscritto_il` | Nessun dato anagrafico: il legame con l'identità resta fuori da questi file. |
| `organizzatori.json` | `id`, `tipo` (`ente` o `associazione`), `nome`, `atto` (numero e data del patrocinio, oppure vuoto), `pacchetto_punti` | Gli atti nascono dal procedimento di patrocinio. |
| `attivita.json` | `id`, `organizzatore_id`, `titolo`, `categoria`, `inizio`, `durata_minuti`, `quartiere_id`, `punti`, `da_remoto` (sì/no) | Categorie: `ambiente`, `cultura`, `salute`, `sociale`, `sport`, `partecipazione`, `religione`, `politica`. |
| `presenze.json` | `id`, `cittadino_id`, `attivita_id`, `registrata_il`, `metodo` (`qr` o `manuale`) | Una riga per ogni presenza registrata. |
| `movimenti.json` | `n` (progressivo), `quando`, `da`, `a`, `punti`, `causale` (`presenza`, `pacchetto`, `correzione`), `riferimento`, `hash_precedente` | Registro a sola aggiunta: ogni riga contiene l'impronta della precedente, così una modifica si vede. |
| `regole.json` | `versione`, `valide_dal`, `tetto_punti_annui`, `punti_max_attivita`, `somma_bilancio_euro`, `eta_minima_voto`, `regola_conteggio`, `fonti` (per ogni regola, articolo e comma) | Tetti, valori e scadenze del sistema. |
| `votazione.json` | `anno`, `somma_euro`, `opere` (`id`, `titolo`, `costo_euro`, `quartiere_id`, `cup`), `schede` (`cittadino_id`, `opere_scelte`, `peso`) | Si può convertire da e verso il formato di Pabulib. |

**Dati simulati per Civic Points.** Un comune di circa 10.000 abitanti con 6 quartieri. 800 cittadini iscritti, di cui 40 minorenni e 30 non residenti. 25 organizzatori: 3 uffici del comune, 18 associazioni con patrocinio, 4 senza. 300 attività in un anno. Circa 6.000 presenze, distribuite come nella realtà: il 60% dei cittadini partecipa una o due volte, il 10% più di 20 volte. Le categorie `religione` e `politica` hanno pochissime attività e pochi partecipanti, per mettere alla prova le soglie sotto cui una persona diventa riconoscibile. Il file contiene apposta alcuni casi difettosi: una presenza registrata due volte, una presenza dopo la fine dell'attività, un'associazione che supera il suo pacchetto di punti, un cittadino oltre il tetto annuo.

## Partecipazione studentesca

| File | Campi | Note |
| --- | --- | --- |
| `organi.json` | `id`, `nome`, `livello` (`ateneo`, `dipartimento`, `corso`), `posti_studenti`, `mandato_anni`, `giorni_convocazione`, `giorni_invio_documenti`, `fonti` | Valori simulati: quelli veri stanno in Statuto e regolamenti. |
| `rappresentanti.json` | `id`, `organo_id`, `lista`, `dal`, `al` | Pseudonimi nei dati simulati. |
| `sedute.json` | `id`, `organo_id`, `data`, `convocata_il`, `documenti_inviati_il` | Le due date non sono pubbliche: vere solo se fornite, altrimenti simulate. |
| `punti.json` | `id`, `seduta_id`, `numero`, `titolo`, `tema`, `esito` (`approvata`, `non approvata`, `rinviata`, `comunicazione`) | Ricavabili dagli ordini del giorno con esito pubblicati da Uniud. |
| `posizioni.json` | `punto_id`, `rappresentante_id`, `intervento` (sì/no), `voto` (`favorevole`, `contrario`, `astenuto`, `assente`) | Simulate, salvo collaborazione dei rappresentanti. |
| `consultazioni.json` | `id`, `punto_id`, `aperta_il`, `chiusa_il`, `domanda`, `risultati` (per ogni opzione, numero di risposte) | Solo totali, nessuna risposta individuale: è la scelta di partenza, un progetto può proporne un'altra motivandola. |
| `questionari.json` | `corso_id`, `anno`, `domanda`, `media`, `risposte` | Dai report pubblici per corso. |
| `azioni.json` | `id`, `corso_id`, `anno`, `problema`, `azione`, `documento`, `pagina` | Simulate. |
| `elezioni.json` | `anno`, `organo_id`, `aventi_diritto`, `votanti`, `liste` (`nome`, `voti`, `seggi`) | Dai PDF dei risultati Uniud. |
| `segnalazioni.json` | `id`, `corso_id`, `categoria`, `testo`, `aperta_il`, `sostegni`, `stato` (`aperta`, `portata in consiglio`, `risolta`, `respinta`), `portata_in_consiglio_il`, `chiusa_il`, `risposta` | Simulate: 60 segnalazioni di un corso, con pochi casi molto sostenuti e molti poco. |

**Dati simulati per la partecipazione studentesca.** Due organi di ateneo e un consiglio di dipartimento per due anni accademici, circa 40 sedute e 400 punti all'ordine del giorno. Le date di invio dei documenti sono distribuite in modo che circa un terzo delle sedute non rispetti i termini, per dare qualcosa da misurare. Ordini del giorno ed esiti, dove possibile, si prendono da quelli veri; date, posizioni e consultazioni sono simulate.

