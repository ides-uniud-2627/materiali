# Opere pubbliche dei comuni del FVG (estratto OpenCUP)

Estratto per la traccia «Le opere pubbliche di un comune» (vedi [`PROGETTI.md`](../PROGETTI.md)).

## Cosa contiene

`opencup_fvg_lavori_pubblici.csv.gz`: tutti i progetti di natura «lavori pubblici» localizzati in Friuli Venezia Giulia, presi dal file OpenCUP «Area Nord-Est» aggiornato al 1° dicembre 2026.

- 77.503 righe, 56.077 CUP distinti, 217 comuni.
- Un CUP può comparire su più righe (più localizzazioni o più fonti di copertura): per contare le opere, raggruppare per `CUP`.
- Separatore `;`, codifica UTF-8, compresso con gzip. Colonne: un sottoinsieme di quelle di OpenCUP (descrizione nel file dei metadati di OpenCUP).

## Limiti noti

- Non ci sono coordinate. In molti casi l'indirizzo è generico («territorio comunale»): a Udine, per le opere decise dal 2021, in 162 casi su 347.
- OpenCUP dice se un progetto è attivo o chiuso, non a che punto sono i lavori. Le fasi (gara, aggiudicazione, avanzamento) vanno prese dai dati ANAC collegati tramite il CUP.

## Fonte e licenza

Fonte: OpenCUP, Dipartimento per la programmazione e il coordinamento della politica economica, https://www.opencup.gov.it, licenza CC BY 4.0. L'estratto è distribuito con la stessa licenza, citando la fonte.

## Come è stato prodotto

`estrai_fvg.py` legge il CSV completo (12 GB, separatore `;`) dallo standard input e tiene le righe con regione Friuli Venezia Giulia e natura «LP». Esempio:

    unzip -p OpendataCsvNordEst.zip OpendataNordEst0.csv | python3 estrai_fvg.py

# Gare collegate alle opere (estratto ANAC)

`anac_cig_cup_fvg.csv.gz`: le coppie CIG-CUP del dataset ANAC «cup» (aggiornato al 3 dicembre 2026) i cui CUP sono nell'estratto OpenCUP qui sopra.

- 102.806 coppie; 31.501 CUP su 56.077 (56%) hanno almeno una gara. Un CUP ha in mediana 2 gare, al massimo 1078.
- La quota di opere con gara scende per le opere recenti (27% per quelle decise nel 2026: la gara non c'è ancora) ed è quasi nulla per i progetti chiusi d'ufficio.
- Il file contiene solo i due codici (colonne `CIG`, `CUP`). Importi, date e aggiudicatari delle gare stanno in altri dataset ANAC, da collegare tramite il CIG.

Come scaricare i file ANAC: il portale dati.anticorruzione.it rifiuta le richieste dei programmi (risponde «Request Rejected»); i file vanno scaricati a mano dal browser. Il CSV compresso pesa 84 MB, 202 MB una volta estratto, 7,3 milioni di righe.

Prodotto con `estrai_anac.py` (istruzioni nel file).

Fonte: ANAC, Autorità Nazionale Anticorruzione, portale dei dati aperti, dataset «cup», https://dati.anticorruzione.it/opendata/dataset/cup, licenza CC BY-SA 4.0. Questo estratto è un'opera derivata ed è distribuito con la stessa licenza CC BY-SA 4.0.
