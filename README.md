# Informatica, Diritto e Società 2026-27 — materiali per i progetti

Corso di Informatica, Diritto e Società, Università degli Studi di Udine · Prof. Paolo Coppola

Questo repository raccoglie quello che serve per i progetti d'esame. I progetti si sviluppano nei repository personali creati dal modello [progetto-modello](https://github.com/ides-uniud-2627/progetto-modello).

## Contenuto

| Percorso | Cosa contiene |
| --- | --- |
| [`PROGETTI.md`](PROGETTI.md) | I progetti d'esame: regole comuni, consegne, schede di tutti i progetti e dei moduli, formato comune dei dati. |
| [`fonti/Coppola-Civic-Points-iCities2019.pdf`](fonti/Coppola-Civic-Points-iCities2019.pdf) | Il paper che descrive Civic Points, riferimento per i moduli di quella famiglia. |
| [`dati-simulati/`](dati-simulati/) | I dati simulati per i moduli di Civic Points e della partecipazione studentesca, e lo script che li genera. |
| [`dati-opere/`](dati-opere/) | Gli estratti OpenCUP e ANAC delle opere pubbliche del FVG per il progetto 3, con gli script che li producono. |

## Dati simulati

I file seguono il formato descritto nella sezione «Formato comune dei dati» di PROGETTI.md.

- `dati-simulati/civic-points/`: comune, cittadini, organizzatori, attività, presenze, registro dei punti, regole, votazione.
- `dati-simulati/studenti/`: organi, rappresentanti, sedute, punti all'ordine del giorno, posizioni, consultazioni, questionari, azioni, segnalazioni (modulo 3), elezioni.

Tutti i dati sono simulati, tranne `studenti/elezioni.json`, che riporta i risultati veri delle elezioni studentesche Uniud 2025 (Senato accademico, Consiglio di amministrazione e comitato ARDiS), con la fonte indicata nel file.

I dati simulati contengono apposta alcuni casi difettosi, del tipo descritto in PROGETTI.md: uno strumento fatto bene li deve trovare.

Per rigenerarli (serve solo Python 3, nessuna libreria esterna):

```
cd dati-simulati
python3 genera_dati.py
```

Lo script usa un seme fisso: rieseguito, produce sempre gli stessi file. Con `--seme N` si ottiene una variante diversa.

## Licenze

- Testi dei progetti: CC BY 4.0.
- Script: MIT.
- Dati simulati: CC0, liberamente riutilizzabili.
- Estratti in `dati-opere/`: CC BY 4.0 (OpenCUP) e CC BY-SA 4.0 (ANAC), come le fonti.
- I dati dei progetti che usano fonti pubbliche (Normattiva, OpenCUP, ANAC, Pabulib e altre) seguono la licenza della fonte, che ogni progetto deve indicare nel proprio README.
