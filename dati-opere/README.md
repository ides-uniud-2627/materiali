# Opere pubbliche dei comuni del FVG (estratto OpenCUP)

Estratto per il progetto 3 del catalogo («Le opere pubbliche di un comune, dai dati aperti»).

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
